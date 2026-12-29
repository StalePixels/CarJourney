"""More drawing tools for the pictures with people: delivered, collected, petrol."""
import numpy as np

from pencil import curve


def form(c, base, shape, *marks):
    """Paints a shape flat, then paints marks that cannot leave the shape.

    A mark is (colour, points) for a filled area, or (colour, points, "line").
    Returns the region of the shape.
    """
    keep = c.clip
    area = c.region(shape)
    if keep is not None:
        area = area & keep
    c.paint(area, base)
    c.within(area)
    for m in marks:
        if len(m) == 3:
            c.line(m[0], *m[1])
        else:
            c.fill(m[0], m[1])
    c.within(keep)
    return area


def limb(*joints, steps=6):
    """The outline of a limb. A joint is (x, y, width)."""
    mid = curve(*[(x, y) for x, y, _ in joints], steps=steps)
    wide = curve(*[(i, w) for i, (_, _, w) in enumerate(joints)], steps=steps)
    left, right = [], []
    for i, (x, y) in enumerate(mid):
        x0, y0 = mid[max(i - 1, 0)]
        x1, y1 = mid[min(i + 1, len(mid) - 1)]
        n = float(np.hypot(x1 - x0, y1 - y0)) or 1.0
        nx, ny = -(y1 - y0) / n, (x1 - x0) / n
        r = wide[i][1] / 2
        left.append((x + nx * r, y + ny * r))
        right.append((x - nx * r, y - ny * r))
    return left + right[::-1]


def cells(c, x, y, rows, key):
    """Sets pixels one by one from a drawn map. A space leaves the pixel."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != " ":
                c.dot(x + i, y + j, key[ch])
