"""More drawing tools for late_deliver.py, late_collect.py and no_room.py."""
import numpy as np

from pencil import curve


def soft(*pts, steps=6):
    """A closed smooth outline through the points."""
    return curve(*pts, steps=steps, closed=True)


def edge(*runs):
    """A closed outline of smooth runs that meet in hard corners."""
    out = []
    for run in runs:
        out += curve(*run, steps=6) if len(run) > 2 else list(run)
    return out


def crease(*pts):
    """A stroke that swells and thins, for a fold: points are (x, y, width)."""
    mid = curve(*[(x, y) for x, y, _ in pts], steps=6)
    wide = curve(*[(i, w) for i, (_, _, w) in enumerate(pts)], steps=6)
    left, right = [], []
    for i, (x, y) in enumerate(mid):
        x0, y0 = mid[max(i - 1, 0)]
        x1, y1 = mid[min(i + 1, len(mid) - 1)]
        n = max(np.hypot(x1 - x0, y1 - y0), 1e-6)
        h = max(wide[i][1], 0) / 2
        left.append((x - (y1 - y0) / n * h, y + (x1 - x0) / n * h))
        right.append((x + (y1 - y0) / n * h, y - (x1 - x0) / n * h))
    return left + right[::-1]


def pixels(c, x, y, rows, key):
    """Places single pixels from rows of letters; key gives the colours."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in key:
                c.dot(x + i, y + j, key[ch])


def shaded(c, outline, base, *shapes):
    """Fills an outline, then lays (colour, polygon) shapes inside it."""
    area = c.region(outline)
    c.paint(area, base)
    keep = c.clip
    c.within(area if keep is None else area & keep)
    for col, poly in shapes:
        c.fill(col, poly)
    c.within(keep)
    return area
