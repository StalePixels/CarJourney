"""More drawing tools for the pictures of places: traffic, closed and totals.

They all put flat palette colours on whole pixels through a pencil Canvas.
"""


class Face:
    """A flat rectangle seen in perspective, given by its four corners.

    at(u, v) is the point u of the way along and v of the way down, both 0 to 1.
    The corners go round: top left, top right, bottom right, bottom left.
    """

    def __init__(self, a, b, c, d):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = a, b, c, d
        dx1, dx2, sx = x1 - x2, x3 - x2, x0 - x1 + x2 - x3
        dy1, dy2, sy = y1 - y2, y3 - y2, y0 - y1 + y2 - y3
        q = dx1 * dy2 - dx2 * dy1
        g = (sx * dy2 - dx2 * sy) / q
        h = (dx1 * sy - sx * dy1) / q
        self.m = (x1 - x0 + g * x1, x3 - x0 + h * x3, x0,
                  y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h)

    def at(self, u, v):
        a, b, c, d, e, f, g, h = self.m
        w = g * u + h * v + 1
        return ((a * u + b * v + c) / w, (d * u + e * v + f) / w)

    def box(self, u0, v0, u1, v1):
        """The corners of a panel on the face."""
        return [self.at(u0, v0), self.at(u1, v0), self.at(u1, v1), self.at(u0, v1)]

    def pts(self, *uv):
        return [self.at(u, v) for u, v in uv]


def rows(c, col, *strokes):
    """Flat horizontal strokes: (y, x0, x1), both ends included."""
    for y, x0, x1 in strokes:
        for x in range(int(x0), int(x1) + 1):
            c.dot(x, y, col)


def stamp(c, x, y, key, *lines):
    """Puts down pixels typed as rows of letters. key gives each its colour.

    A letter that is not in key, such as a full stop, leaves the canvas alone.
    """
    for j, line in enumerate(lines):
        for i, ch in enumerate(line):
            if ch in key:
                c.dot(x + i, y + j, key[ch])
