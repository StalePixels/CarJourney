"""Extra drawing tools for the three endings: year.py, rich.py and jail.py."""
import numpy as np

from pencil import curve


def path(*pts, steps=6, closed=True):
    """A smooth outline with corners: a point (x, y, 0) is a hard corner."""
    n = len(pts)
    corners = [i for i, p in enumerate(pts) if len(p) == 3]
    flat = [(p[0], p[1]) for p in pts]
    if not corners:
        return curve(*flat, steps=steps, closed=closed)
    if closed:
        k = corners[0]
        flat = flat[k:] + flat[:k] + [flat[k]]
        corners = [i - k for i in corners] + [n]
    else:
        corners = sorted({0, n - 1, *corners})
    out = []
    for a, b in zip(corners, corners[1:]):
        out += curve(*flat[a:b + 1], steps=steps)[:-1]
    if not closed:
        out.append(flat[-1])
    return out


def form(c, col, outline, *marks):
    """Paints an outline, then each mark (colour, points) only inside it."""
    old = c.clip
    area = c.region(outline)
    if old is not None:
        area = area & old
    c.paint(area, col)
    c.within(area)
    for shade, pts in marks:
        c.fill(shade, pts)
    c.within(old)
    return area


def stroke(c, col, *pts, w=1):
    """A smooth line of one colour through the points."""
    c.line(col, *path(*pts, closed=False), w=w)


def rows(c, x, y, key, *lines):
    """Pixels set by hand, one string for each row. A space is left alone."""
    for j, text in enumerate(lines):
        for i, ch in enumerate(text):
            if ch != " ":
                c.dot(x + i, y + j, key[ch])


def lone(c):
    """The pixels with no neighbour of their own colour, for the clean-up."""
    p = np.pad(c.px.astype(int), 1, constant_values=-1)
    same = np.zeros(c.px.shape, bool)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx or dy:
                same |= p[1 + dy:p.shape[0] - 1 + dy,
                          1 + dx:p.shape[1] - 1 + dx] == c.px
    return ~same


def settle(c, keep=()):
    """Gives each lone pixel the commonest colour next to it.

    keep holds rectangles (x0, y0, x1, y1) of pixels that stay, such as eyes
    and sparks.
    """
    todo = lone(c)
    for x0, y0, x1, y1 in keep:
        todo[y0:y1, x0:x1] = False
    old = c.px.copy()
    for y, x in zip(*np.nonzero(todo)):
        near = [old[j, i] for j, i in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x))
                if 0 <= j < c.h and 0 <= i < c.w]
        c.px[y, x] = max(near, key=near.count)
