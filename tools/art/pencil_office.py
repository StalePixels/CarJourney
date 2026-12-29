"""More drawing tools, for the vehicles, the contracts and the account.

A ruler turns places measured on one flat face of a thing (a car's side, a
page, a desk) into places in the picture, from the four corners of that face.
"""
import numpy as np

from pencil import Canvas

CLEAR = 255                # the index left out of a sprite
CLEAR_COLOUR = (7, 0, 7)


def ruler(box, *corners):
    """at(u, v) for the face with the given corners in the picture.

    box is (u0, v0, u1, v1). The corners are those of (u0, v0), (u1, v0),
    (u1, v1) and (u0, v1), so lines on the face keep their perspective.
    """
    u0, v0, u1, v1 = box
    rows, right = [], []
    for (u, v), (x, y) in zip(((u0, v0), (u1, v0), (u1, v1), (u0, v1)), corners):
        rows.append([u, v, 1, 0, 0, 0, -u * x, -v * x])
        rows.append([0, 0, 0, u, v, 1, -u * y, -v * y])
        right += [x, y]
    a, b, c, d, e, f, g, h = np.linalg.solve(np.array(rows, float), np.array(right, float))

    def at(u, v):
        k = g * u + h * v + 1
        return ((a * u + b * v + c) / k, (d * u + e * v + f) / k)

    return at


def on(at, *pts):
    """A list of places measured on a face, as places in the picture."""
    return [at(u, v) for u, v in pts]


def ring(at, u, v, r, start=0, end=360, steps=32, squash=1.0):
    """Points round a circle that lies on a face."""
    out = []
    for i in range(steps + 1):
        a = np.radians(start + (end - start) * i / steps)
        out.append(at(u + r * np.cos(a), v + r * squash * np.sin(a)))
    return out


def streaks(c, col, rows):
    """Flat horizontal strokes: (y, x0, x1), both ends included."""
    for y, x0, x1 in rows:
        c.line(col, (x0, y), (x1, y))


def stroke(c, col, rows):
    """A shape given row by row: (y, x0, x1), or (y0, y1, x0, x1)."""
    for r in rows:
        y0, y1, x0, x1 = r if len(r) == 4 else (r[0], r[0], r[1], r[2])
        for y in range(y0, y1 + 1):
            c.line(col, (x0, y), (x1, y))


def stamp(c, x, y, key, *rows):
    """Pixels typed in as text. key gives the colour of each letter."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in key:
                c.dot(x + i, y + j, key[ch])


def cut(c, x, y, w, h, palette):
    """A piece of a picture as a canvas of its own, with the same palette."""
    out = Canvas(palette, w, h)
    out.px[:] = c.px[y:y + h, x:x + w]
    return out


def clear(c):
    """Fills a canvas with the index that the machine leaves out of a sprite."""
    c.levels[CLEAR] = CLEAR_COLOUR
    c.px[:] = CLEAR
