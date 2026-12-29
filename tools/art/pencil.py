"""Drawing tools for the scene pictures: a small indexed canvas.

Every tool puts flat palette colours on whole pixels. A colour is a name from
the picture's own palette. Coordinates are in pixels, and pixel (x, y) covers
the square from (x, y) to (x + 1, y + 1).
"""
import numpy as np
from PIL import Image

KEY_INDEX = 227         # the hardware's transparent index
KEY_COLOUR = (7, 0, 3)  # the hardware's transparent colour


def level(n):
    """The 8-bit value of a 3-bit channel level."""
    return round(n * 255 / 7)


def curve(*pts, steps=8, closed=False):
    """Points along a smooth curve that passes through every given point."""
    p = [tuple(map(float, q)) for q in pts]
    n = len(p)
    out = []
    for i in range(n if closed else n - 1):
        if closed:
            a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        else:
            a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, n - 1)]
        for k in range(steps):
            t = k / steps
            out.append(tuple(
                0.5 * (2 * b[j] + (c[j] - a[j]) * t
                       + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                       + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3)
                for j in (0, 1)))
    if not closed:
        out.append(p[-1])
    return out


def oval(cx, cy, rx, ry, lean=0.0, start=0, end=360, steps=40):
    """Points round an ellipse. lean moves the top sideways, in pixels."""
    out = []
    for i in range(steps + 1):
        a = np.radians(start + (end - start) * i / steps)
        y = -np.sin(a) * ry
        out.append((cx + np.cos(a) * rx - lean * y / ry, cy + y))
    return out


def toward(p, vp, x):
    """The point at column x on the line from p to the vanishing point vp."""
    return (x, p[1] + (vp[1] - p[1]) * (x - p[0]) / (vp[0] - p[0]))


class Canvas:
    def __init__(self, palette, w=256, h=192):
        self.index = {}
        self.levels = {}
        for i, (name, rgb) in enumerate(palette.items()):
            if rgb == KEY_COLOUR:
                raise ValueError(name + " is the transparent colour")
            self.index[name] = i + (i >= KEY_INDEX)
            self.levels[self.index[name]] = rgb
        if max(self.levels) > 255 or len(self.levels) > 255:
            raise ValueError("too many colours")
        self.w, self.h = w, h
        self.px = np.zeros((h, w), np.uint8)
        self.clip = None

    # ---- regions -------------------------------------------------------
    def region(self, *polys):
        """The pixels with their centres inside any of the polygons."""
        out = np.zeros((self.h, self.w), bool)
        for pts in polys:
            m = np.zeros_like(out)
            n = len(pts)
            for y in range(self.h):
                yc = y + 0.5
                xs = []
                for i in range(n):
                    (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
                    if (y0 <= yc) != (y1 <= yc):
                        xs.append(x0 + (yc - y0) * (x1 - x0) / (y1 - y0))
                xs.sort()
                for a, b in zip(xs[::2], xs[1::2]):
                    lo = max(0, int(np.ceil(a - 0.5)))
                    hi = min(self.w, int(np.ceil(b - 0.5)))
                    if hi > lo:
                        m[y, lo:hi] = True
            out |= m
        return out

    def within(self, area):
        """Limits every later mark to area (a region), until within(None)."""
        self.clip = area

    # ---- marks ---------------------------------------------------------
    def dot(self, x, y, col):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            if self.clip is None or self.clip[y, x]:
                self.px[y, x] = self.index[col]

    def dots(self, col, *pts):
        for x, y in pts:
            self.dot(x, y, col)

    def paint(self, area, col):
        if self.clip is not None:
            area = area & self.clip
        self.px[area] = self.index[col]

    def fill(self, col, *polys):
        self.paint(self.region(*polys), col)

    def line(self, col, *pts, w=1):
        """A joined line with no doubled corner pixels. w is its height."""
        cells = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            x0, y0, x1, y1 = (int(np.floor(v)) for v in (x0, y0, x1, y1))
            n = max(abs(x1 - x0), abs(y1 - y0))
            for i in range(n + 1):
                t = i / n if n else 0
                c = (int(np.floor(x0 + (x1 - x0) * t + 0.5)),
                     int(np.floor(y0 + (y1 - y0) * t + 0.5)))
                if not cells or cells[-1] != c:
                    cells.append(c)
        i = 1
        while i < len(cells) - 1:
            a, b, c = cells[i - 1], cells[i], cells[i + 1]
            if (abs(a[0] - c[0]) == 1 and abs(a[1] - c[1]) == 1
                    and (b[0] == a[0] or b[1] == a[1])):
                del cells[i]
            else:
                i += 1
        for x, y in cells:
            for k in range(w):
                self.dot(x, y + k, col)

    # ---- files ---------------------------------------------------------
    def image(self):
        im = Image.fromarray(self.px, "P")
        flat = []
        for i in range(256):
            flat += [level(n) for n in self.levels.get(i, (0, 0, 0))]
        im.putpalette(flat)
        return im

    def save(self, path, preview=None, times=4):
        im = self.image()
        im.save(path, optimize=True)
        if preview:
            im.resize((self.w * times, self.h * times), Image.NEAREST).save(preview)
        return im


def check(path):
    """Checks a saved picture against the limits of the machine."""
    im = Image.open(path)
    used = sorted(set(im.getdata()))
    pal = im.getpalette()
    legal = {level(n) for n in range(8)}
    colours = [tuple((pal + [0] * 768)[i * 3:i * 3 + 3]) for i in used]
    faults = []
    if im.mode != "P":
        faults.append("not an 8-bit palette picture")
    if KEY_INDEX in used:
        faults.append("uses index %d" % KEY_INDEX)
    if len(used) > 255:
        faults.append("too many colours")
    for i, c in zip(used, colours):
        if not set(c) <= legal:
            faults.append("index %d is %s" % (i, c))
        if c == tuple(level(n) for n in KEY_COLOUR):
            faults.append("index %d is the transparent colour" % i)
    return im.size, len(set(colours)), faults
