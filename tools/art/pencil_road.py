"""Extra drawing tools for the road pictures: crash, title, breakdown, police."""
import numpy as np

from pencil import curve


def tilted(cx, cy, rx, ry, angle, start=0, end=360, steps=48):
    """Points round an ellipse turned by angle degrees; its top goes left."""
    s, c = np.sin(np.radians(angle)), np.cos(np.radians(angle))
    out = []
    for i in range(steps + 1):
        a = np.radians(start + (end - start) * i / steps)
        x, y = np.cos(a) * rx, -np.sin(a) * ry
        out.append((cx + x * c + y * s, cy - x * s + y * c))
    return out


def ribbon(*pts, steps=6):
    """The outline of a stroke: (x, y, width) at each point of its middle line."""
    mid = curve(*[(x, y) for x, y, _ in pts], steps=steps)
    wide = curve(*[(i, w) for i, (_, _, w) in enumerate(pts)], steps=steps)
    left, right = [], []
    for i, (x, y) in enumerate(mid):
        x0, y0 = mid[max(i - 1, 0)]
        x1, y1 = mid[min(i + 1, len(mid) - 1)]
        dx, dy = x1 - x0, y1 - y0
        n = max((dx * dx + dy * dy) ** .5, .001)
        w = max(wide[i][1], 0) / 2
        left.append((x - dy / n * w, y + dx / n * w))
        right.append((x + dy / n * w, y - dx / n * w))
    return left + right[::-1]


def glaze(c, area, table):
    """Lays a thin film over area: each colour under it changes as table says."""
    if c.clip is not None:
        area = area & c.clip
    old = c.px.copy()
    for under, over in table.items():
        c.px[area & (old == c.index[under])] = c.index[over]


def face(a, b, c, d):
    """Places on a flat panel seen at an angle, from its corners.

    a and b are the ends of its foot, c the corner above b, d the one above a.
    The result is a function: (0, 0) is a, (1, 0) is b, (1, 1) is c.
    """
    src = [(0, 0), (1, 0), (1, 1), (0, 1)]
    rows, rhs = [], []
    for (s, t), (x, y) in zip(src, (a, b, c, d)):
        rows.append([s, t, 1, 0, 0, 0, -s * x, -t * x])
        rows.append([0, 0, 0, s, t, 1, -s * y, -t * y])
        rhs += [x, y]
    m = np.linalg.solve(np.array(rows, float), np.array(rhs, float))

    def at(s, t):
        w = m[6] * s + m[7] * t + 1
        return ((m[0] * s + m[1] * t + m[2]) / w, (m[3] * s + m[4] * t + m[5]) / w)
    return at
