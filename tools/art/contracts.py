"""Draws the clipboard with the list of contracts.

The program writes on the steel clip at the top and in the six rows of the
page. Round them are the edges of the clip, the hardboard, the sheets under
the top one and a pencil at the right.

Run it from any folder. It writes art/contracts/screen.png and a x4 preview.
"""
from pathlib import Path

from pencil import Canvas, check
from pencil_office import stamp, stroke

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "contracts" / "screen.png"
PREVIEW = TOP / "build" / "art" / "contracts-x4.png"

PALETTE = {
    "ink": (0, 0, 1),
    # Paper: the two rows, the rule between them, and the sheets in shadow.
    "p1": (7, 7, 6), "p2": (6, 7, 6), "p3": (5, 5, 4), "p4": (4, 3, 3),
    "p5": (3, 2, 3),
    # The clip: black enamel, and chrome where the enamel ends.
    "k1": (1, 1, 1), "k2": (1, 1, 2), "k3": (2, 2, 3), "d3": (3, 3, 4),
    "d4": (4, 4, 5), "d5": (5, 5, 6), "w": (7, 7, 7),
    # Hardboard.
    "o1": (1, 0, 0), "o2": (2, 1, 0), "o3": (3, 2, 1), "o4": (4, 3, 1),
    "o5": (6, 4, 2),
    # The pencil: yellow paint, cedar, brass, and pink rubber.
    "y2": (5, 3, 0), "y3": (7, 5, 0), "y4": (7, 7, 2), "c1": (7, 5, 3),
    "e1": (5, 2, 2), "e2": (7, 4, 4),
    # For the program: the marks and figures that it writes.
    "red": (5, 0, 0), "green": (0, 3, 1), "blue": (0, 1, 4), "amber": (7, 5, 1),
}

ROWS = 6


def hardboard(c):
    c.fill("o3", [(0, 0), (256, 0), (256, 192), (0, 192)])
    c.line("o5", (0, 0), (0, 191))
    c.line("o4", (1, 0), (1, 191))
    # Pressed fibres, and dents along the worn edge.
    for y, n in ((31, 9), (47, 5), (66, 12), (88, 6), (104, 10), (127, 5), (143, 13), (170, 8)):
        c.line("o2", (1, y), (1, y + n))
    for y, n in ((37, 1), (79, 2), (118, 1), (152, 3)):
        c.line("o3", (0, y), (0, y + n))
        c.dot(0, y + n + 1, "w" if n > 1 else "o5")
    c.line("o1", (255, 24), (255, 191))


def page(c):
    # The sheets under the top one, each a little out of line.
    c.line("p4", (2, 22), (2, 191))
    c.line("p3", (3, 22), (3, 191))
    for y0, y1, col in ((58, 79, "p5"), (108, 135, "p5"), (150, 163, "p3"), (24, 35, "p3")):
        c.line(col, (2, y0), (2, y1))
    for n in range(ROWS):
        y = 24 + n * 28
        c.fill("p1" if n % 2 == 0 else "p2", [(4, y), (251, y), (251, y + 27), (4, y + 27)])
        c.line("p3", (4, y + 27), (250, y + 27))
        # Tractor paper: a sprocket hole beside each row.
        c.dot(3, y + 13, "ink")
        c.dot(2, y + 13, "ink")
    c.line("p4", (2, 191), (250, 191))


def clip(c):
    """A bar of black enamel over the whole width, rolled at top and foot."""
    c.fill("k2", [(0, 0), (256, 0), (256, 22), (0, 22)])
    c.line("k3", (0, 0), (255, 0))
    c.line("d4", (3, 0), (252, 0))
    # The lamp in the roll of the steel.
    for x0, x1, col in ((40, 118, "d5"), (52, 101, "w"), (170, 189, "d5"), (212, 221, "d5")):
        c.line(col, (x0, 0), (x1, 0))
    c.line("k1", (1, 1), (254, 1))
    c.line("d3", (0, 1), (0, 21))
    c.line("k3", (1, 2), (1, 21))
    c.line("k1", (253, 2), (253, 21))
    c.line("ink", (254, 1), (254, 21))
    c.line("ink", (255, 0), (255, 21))
    # The jaw bites the page: chrome, then its shadow on the paper.
    c.line("d5", (0, 22), (252, 22))
    c.line("d3", (253, 22), (255, 22))
    for x0, x1 in ((30, 84), (150, 173), (196, 203)):
        c.line("w", (x0, 22), (x1, 22))
    c.line("p5", (4, 23), (250, 23))
    c.line("ink", (0, 23), (3, 23))
    c.line("ink", (251, 23), (255, 23))


def pencil(c):
    """Seen from above, in the gap beside the page, with its point down."""
    c.line("o2", (251, 24), (251, 191))
    c.fill("o1", [(252, 50), (256, 50), (256, 168), (252, 168)])
    # Rubber, ferrule, three faces of paint, cut cedar, lead.
    stroke(c, "e2", [(44, 251, 253), (45, 49, 251, 252)])
    stroke(c, "e1", [(45, 49, 253, 254)])
    for y, a, b, d in ((50, "w", "d5", "d3"), (51, "d5", "d4", "k3"), (52, "w", "d5", "d3"),
                       (53, "d5", "d4", "k3"), (54, "w", "d5", "d3")):
        c.dots(a, (251, y))
        c.dots(b, (252, y), (253, y))
        c.dots(d, (254, y))
    stroke(c, "y4", [(55, 143, 251, 251)])
    stroke(c, "y3", [(55, 144, 252, 253)])
    stroke(c, "y2", [(55, 143, 254, 254)])
    for y0, y1 in ((63, 69), (96, 111), (131, 134)):
        c.line("y3", (251, y0), (251, y1))
    c.line("ink", (253, 74), (253, 92))
    stamp(c, 251, 144, {"c": "c1", "o": "o4", "p": "p1", "y": "y3", "Y": "y2", "k": "ink", "K": "k3"},
          "pycY",
          "pcco",
          "pcco",
          "pcco",
          ".pco",
          ".pco",
          ".pc.",
          ".Kk.",
          ".Kk.",
          "..k.")


def draw():
    c = Canvas(PALETTE)
    hardboard(c)
    page(c)
    clip(c)
    pencil(c)
    return c


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, PREVIEW)
    print(*check(OUT))
