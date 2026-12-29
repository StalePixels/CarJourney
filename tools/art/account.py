"""Draws the desk of the firm with its bill, its book and its money.

The desk is seen from above, on a winter evening. The lamp stands outside the
picture at the top right corner, so light comes from there: the upper and
right edges of things are lit, and shadows fall down and to the left. The
bill, the book and the leather mat are flat where the program writes and lays
the money. Coins, sacks and gold bars are seen from the front and a little
from above, and stack upwards.

Run it from any folder. It writes art/account/*.png and a x4 preview.
"""
from pathlib import Path

from pencil import Canvas, check, curve, oval
from pencil_office import CLEAR, CLEAR_COLOUR, clear, cut, stamp

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "account"
PREVIEW = TOP / "build" / "art" / "account-x4.png"

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0), "n1": (1, 0, 1), "n2": (1, 1, 2),
    # The oak of the desk, from shadow to lamp light.
    "o1": (1, 0, 0), "o2": (2, 1, 0), "o3": (3, 1, 0), "o4": (4, 2, 1),
    "o5": (5, 3, 1), "o6": (6, 4, 2), "o7": (7, 5, 3),
    # Paper.
    "p1": (7, 7, 6), "p2": (7, 6, 4), "p3": (6, 5, 4), "p4": (4, 3, 3),
    "p5": (3, 2, 2), "rule": (5, 6, 6), "margin": (6, 3, 3),
    # Steel and china.
    "d1": (1, 1, 1), "d2": (2, 2, 3), "d3": (3, 3, 4), "d4": (4, 4, 5),
    "d5": (5, 5, 6), "d6": (6, 6, 7), "w": (7, 7, 7),
    # Brass and gold.
    "l1": (2, 1, 1), "l2": (4, 2, 0), "l3": (5, 3, 0), "l4": (6, 4, 0),
    "l5": (7, 5, 1), "l6": (7, 6, 2), "l7": (7, 7, 4),
    # Green leather, and red.
    "g1": (0, 1, 0), "g2": (0, 2, 1), "g3": (0, 3, 1), "g4": (1, 4, 2),
    "g5": (2, 5, 3),
    "r1": (2, 0, 0), "r2": (3, 0, 1), "r3": (4, 0, 1), "r4": (5, 1, 1),
    "r5": (6, 2, 2),
    # Sackcloth.
    "s1": (2, 1, 1), "s2": (3, 2, 1), "s3": (4, 3, 2), "s4": (5, 4, 2),
    "s5": (6, 5, 3), "s6": (7, 6, 5),
    # Tea, and the blue of the pen and the mug's band.
    "t1": (3, 1, 1), "t2": (5, 2, 1), "t3": (6, 3, 1),
    "b1": (0, 0, 2), "b2": (0, 1, 3), "b3": (0, 2, 5), "b4": (2, 4, 6),
    "b5": (5, 6, 7),
}

MAT = (4, 16, 152, 104)


# ---- the desk ------------------------------------------------------------

def desk(c):
    """Broad boards from left to right; the lamp lights the right side."""
    c.fill("o3", [(0, 12), (256, 12), (256, 192), (0, 192)])
    # Light falls in a wide pool from the top right corner.
    c.fill("o4", curve((96, 10), (112, 60), (140, 110), (160, 150), (200, 182), (258, 196)) +
           [(258, 10)])
    c.fill("o5", curve((150, 10), (156, 60), (170, 110), (196, 146), (258, 164)) + [(258, 10)])
    # Joints of the boards, with a lit lower lip.
    for y in (13, 122, 157, 188):
        c.line("o1", (0, y), (255, y))
        c.line("o4", (0, y + 1), (110, y + 1))
        c.line("o5", (111, y + 1), (166, y + 1))
        c.line("o6", (167, y + 1), (255, y + 1))
    grain(c)


def grain(c):
    # Long figures in the wood, darker than the board that they are in.
    for pts, col in (
            (((150, 138), (170, 137), (190, 139), (214, 137), (256, 139)), "o4"),
            (((150, 142), (166, 141), (188, 144), (220, 142), (256, 144)), "o4"),
            (((150, 148), (174, 146), (196, 149), (224, 147), (256, 149)), "o4"),
            (((152, 153), (180, 152), (210, 154), (256, 152)), "o4"),
            (((150, 162), (176, 164), (200, 162), (228, 165), (256, 163)), "o3"),
            (((150, 168), (170, 167), (196, 170), (226, 168), (256, 170)), "o3"),
            (((150, 175), (184, 177), (214, 174), (256, 176)), "o3"),
            (((150, 182), (172, 181), (204, 183), (256, 182)), "o3"),
            (((0, 190), (60, 191), (120, 190), (150, 191)), "o2")):
        c.line(col, *curve(*pts))
    # A knot.
    c.fill("o3", oval(243, 157.5, 6, 3))
    c.fill("o2", oval(243, 157.5, 3.4, 1.6))
    c.line("o4", *oval(243, 157.5, 9, 4.6))


def strip(c):
    """The dark band at the top, and its brass edge."""
    c.fill("n1", [(0, 0), (256, 0), (256, 12), (0, 12)])
    c.line("l3", (0, 12), (160, 12))
    c.line("l5", (161, 12), (255, 12))
    c.line("o1", (0, 13), (255, 13))


# ---- the mat -------------------------------------------------------------

LEATHERS = {
    "mat_credit": ("g1", "g2", "g3", "g4", "g5"),
    "mat_debt": ("r1", "r2", "r3", "r4", "r5"),
}


def mat(c, name):
    """Tooled leather: a rolled edge, stitches, and a gold line with corners."""
    e, d, m, b, h = LEATHERS[name]
    x, y, w, h_ = MAT
    x1, y1 = x + w - 1, y + h_ - 1
    c.fill(m, [(x, y), (x + w, y), (x + w, y + h_), (x, y + h_)])
    # The corner away from the lamp.
    c.fill(d, curve((x, y + 40), (x + 26, y + 66), (x + 62, y + 90), (x + 104, y + h_)) + [(x, y + h_)])
    # Rolled edge.
    c.line(b, (x, y), (x1, y))
    c.line(h, (x + 60, y), (x1, y))
    c.line(b, (x1, y), (x1, y1))
    c.line(e, (x, y + 1), (x, y1))
    c.line(e, (x, y1), (x1, y1))
    c.line(e, (x + 1, y + 3), (x + 1, y1 - 1))
    c.line(e, (x + 3, y1 - 1), (x1 - 1, y1 - 1))
    # Stitches.
    for i in range(x + 4, x1 - 3, 4):
        c.line(h if i > 70 else b, (i, y + 3), (i + 1, y + 3))
        c.line(m if i < 100 else b, (i, y1 - 3), (i + 1, y1 - 3))
        c.dot(i + 2, y + 3, e)
        c.dot(i + 2, y1 - 3, e)
    for j in range(y + 6, y1 - 5, 4):
        c.line(b, (x + 3, j), (x + 3, j + 1))
        c.line(h, (x1 - 3, j), (x1 - 3, j + 1))
        c.dot(x + 3, j + 2, e)
        c.dot(x1 - 3, j + 2, e)
    # The gold line, and a tooled corner in each angle of it.
    gx0, gx1, gy0, gy1 = x + 6, x1 - 6, y + 6, y1 - 6
    c.line("l3", (gx0 + 9, gy0), (gx1 - 9, gy0))
    c.line("l5", (90, gy0), (gx1 - 9, gy0))
    c.line("l2", (gx0 + 9, gy1), (gx1 - 9, gy1))
    c.line("l2", (gx0, gy0 + 9), (gx0, gy1 - 9))
    c.line("l4", (gx1, gy0 + 9), (gx1, gy1 - 9))
    corner = ("GG.GGGGGG..",
              "G.G......G.",
              ".G.GGG....g",
              "G.G...G....",
              "G.G.G.G....",
              "G.G...G....",
              "G..GGG.....",
              "G..........",
              "G..........",
              ".G.........",
              "..g........")
    for fx, fy, hi, lo in ((0, 0, "l4", "l2"), (1, 0, "l6", "l4"), (0, 1, "l3", "l2"), (1, 1, "l5", "l3")):
        for j, row in enumerate(corner):
            for i, ch in enumerate(row):
                if ch != ".":
                    c.dot(gx1 - i if fx else gx0 + i, gy1 - j if fy else gy0 + j, hi if ch == "G" else lo)


# ---- the bill and the book -----------------------------------------------

def bill(c):
    # Its shadow on the wood, then the sheet.
    c.fill("o2", [(158, 20), (252, 20), (252, 118), (250, 122), (157, 122)])
    c.fill("p1", [(161, 17), (252, 17), (252, 119), (161, 119)])
    c.line("p3", (160, 18), (160, 119))
    c.line("p2", (160, 16), (252, 16))
    c.line("w", (196, 16), (252, 16))
    c.line("p3", (252, 17), (252, 118))
    c.line("p4", (161, 119), (252, 119))


def total(c):
    """A dark strip of enamelled steel with a bevel: the sum of the bill."""
    c.fill("o1", [(158, 121), (252, 121), (252, 138), (158, 138)])
    c.fill("d2", [(160, 120), (252, 120), (252, 136), (160, 136)])
    c.line("d5", (160, 120), (251, 120))
    c.line("w", (214, 120), (240, 120))
    c.line("d4", (251, 121), (251, 135))
    c.line("d1", (160, 135), (250, 135))
    c.fill("n1", [(161, 121), (251, 121), (251, 135), (161, 135)])


def book(c):
    x0, x1, y0, y1 = 8, 149, 125, 185
    # Cloth cover, then the edges of the leaves, then the open page.
    c.fill("o1", [(3, 126), (152, 126), (152, 192), (3, 192)])
    c.fill("r2", [(5, 122), (153, 122), (153, 190), (5, 190)])
    c.line("r4", (5, 122), (152, 122))
    c.line("r5", (100, 122), (152, 122))
    c.line("r3", (152, 122), (152, 189))
    c.line("r1", (5, 189), (152, 189))
    c.line("r1", (5, 123), (5, 189))
    for k, col in enumerate(("p4", "p3", "p4")):
        c.line(col, (6 + k // 2, 124 + k), (6 + k // 2, 188 - k))
        c.line(col, (6, 188 - k), (151 - k, 188 - k))
    c.line("p3", (150, 124), (150, 187))
    c.line("p4", (151, 124), (151, 188))
    c.fill("p1", [(x0, 124), (x1 + 1, 124), (x1 + 1, y1 + 1), (x0, y1 + 1)])
    c.line("w", (60, 124), (149, 124))
    c.line("p2", (7, 124), (7, 185))
    # Brass corners on the cover, and the ribbon that marks the page.
    for x, y, row in ((149, 186, ("...l", "..lm", ".lmn", "lmnn")), (5, 186, ("m...", "nm..", "nnm.", "nnnm")),
                      (149, 122, ("hhhm", ".hmn", "..mn", "...n"))):
        stamp(c, x, y, {"l": "l4", "m": "l5", "n": "l3", "h": "l6"}, *row)
    c.fill("r2", [(128, 186), (134, 186), (134, 192), (128, 192)])
    c.line("r4", (132, 186), (132, 191))
    c.line("r5", (133, 186), (133, 191))
    c.line("o1", (127, 187), (127, 191))


# ---- small things on the desk --------------------------------------------

def mug(c):
    """A striped china mug of tea, with the lamp on its right side."""
    # Shadow on the wood.
    c.fill("o2", curve((222, 184), (206, 186), (192, 182), (194, 174), (208, 166), (222, 160)) + [(236, 176)])
    c.fill("o1", curve((226, 184), (212, 185), (203, 181), (206, 174), (216, 168)) + [(236, 176)])
    # The handle: a loop of thick china, seen a little from above.
    c.fill("ink", curve((238, 156), (246, 154), (253, 157), (254, 164), (250, 171), (241, 174), (238, 170), closed=True))
    c.fill("d5", curve((238, 157), (246, 155), (252, 158), (253, 163), (249, 170), (241, 173), (238, 170), closed=True))
    c.line("w", *curve((240, 156), (246, 155), (251, 157), (252, 162), (250, 167)))
    c.line("d3", *curve((250, 169), (246, 172), (241, 173)))
    c.fill("o2", curve((239, 161), (244, 159), (248, 160), (248, 164), (245, 168), (239, 169), closed=True))
    c.line("ink", (240, 161), (244, 159), (247, 160))
    # The body, in five bands that follow the round of the mug.
    left, right, top, foot = 212, 242, 152, 176
    body = [(left, top), (right, top)] + curve((right, foot - 3), (right - 3, foot + 3), (227, foot + 8), (left + 3, foot + 3), (left, foot - 3))
    c.fill("ink", [(x - (x < 227), y + (y > 160)) for x, y in body])
    zones = ((212, 215), (215, 220), (220, 231), (231, 233), (233, 239), (239, 242))
    white = ("d3", "d4", "d6", "w", "d6", "d5")
    blue = ("b1", "b2", "b3", "b4", "b3", "b2")
    for k in range(6):
        y0 = 150 + k * 6
        band = curve((left, y0), (219, y0 + 7), (227, y0 + 8.4), (235, y0 + 7), (right, y0)) + \
            curve((right, y0 + 6), (235, y0 + 13), (227, y0 + 14.4), (219, y0 + 13), (left, y0 + 6))
        c.within(c.region(band) & c.region(body))
        for (x0, x1), col in zip(zones, blue if k % 2 else white):
            c.fill(col, [(x0, 140), (x1, 140), (x1, 192), (x0, 192)])
        c.within(None)
    c.within(c.region(body))
    c.line("d3", *curve((213, foot - 2), (218, foot + 4), (227, foot + 7), (236, foot + 4), (241, foot - 2)))
    c.within(None)
    # The rim, the inside wall, and the tea with the lamp in it.
    c.fill("d3", oval(227, 152, 15.5, 9))
    c.fill("w", oval(227.4, 151.6, 15, 8.4))
    c.fill("d5", oval(227, 152.4, 13.4, 7.4))
    c.fill("d3", oval(227.4, 152, 12.8, 6.8))
    c.fill("d6", [(214, 153), (222, 153), (226, 160), (216, 160)])
    c.within(c.region(oval(227, 152.4, 13.2, 7.2)))
    c.fill("t1", oval(227, 154.6, 12.2, 5.6))
    c.fill("t2", oval(226.4, 155.2, 10.8, 4.6))
    c.fill("t3", curve((219, 156), (224, 154), (231, 155), (233, 157), (226, 159), closed=True))
    c.line("l7", (229, 153), (234, 153))
    c.line("l6", (230, 154), (235, 154))
    c.within(None)
    c.line("w", *oval(227.4, 151.6, 14.6, 8, 0, 190, 262, 12))
    c.line("d5", *oval(227, 151.8, 15, 8.6, 0, 100, 178, 14))


def pen(c):
    """A fountain pen, its nib to the lower left."""
    def band(col, a, b, lo, hi):
        """A part of the pen: a and b along it, lo and hi across it."""
        (x0, y0), (x1, y1) = (160.0, 161.0), (207.0, 143.0)
        ux, uy = (x1 - x0) / 50.3, (y1 - y0) / 50.3
        c.fill(col, [(x0 + ux * t - uy * v, y0 + uy * t + ux * v)
                     for t, v in ((a, lo), (b, lo), (b, hi), (a, hi))])
    c.fill("o2", [(158, 166), (171, 162), (206, 149), (207, 152), (172, 166), (161, 168)])
    # Nib: gold, with a slit.
    c.fill("ink", [(158, 164), (168, 154), (173, 160), (162, 164)])
    c.fill("l5", [(159, 163), (168, 156), (171, 160)])
    c.line("l7", (163, 159), (168, 156))
    c.line("ink", (160, 162), (166, 159))
    # Section, gold ring, barrel.
    band("ink", 10, 50.5, -3.4, 3.6)
    band("b1", 10.5, 18, -2.6, 2.8)
    band("d3", 11, 17, -1.8, -.8)
    band("l3", 18, 20, -3.2, 3.4)
    band("l6", 18, 20, -2.2, .2)
    band("b1", 20.6, 49, -3, 3.2)
    band("b2", 20.6, 49.4, -3, 1.4)
    band("b3", 20.6, 49.4, -2.6, .2)
    band("b5", 22, 46, -2, -1)
    band("l4", 45, 46.6, -3, 3)
    band("l7", 45, 46.6, -2, -.6)


def keys(c):
    """Two keys on a split ring with a leather tag."""
    # Shadows first.
    c.fill("o1", curve((158, 184), (166, 179), (176, 180), (182, 184), (176, 190), (164, 190), closed=True))
    c.fill("o1", [(182, 178), (206, 187), (206, 191), (180, 183)])
    # Tag.
    c.fill("ink", curve((157, 178), (160, 172), (168, 171), (175, 176), (174, 183), (166, 187), (158, 185), closed=True))
    c.fill("r3", curve((158, 178), (161, 173), (168, 172), (174, 176), (173, 182), (166, 186), (159, 184), closed=True))
    c.line("r5", *curve((161, 173), (168, 172), (173, 175)))
    c.line("r1", *curve((159, 184), (166, 185), (172, 182)))
    for x, y in ((161, 176), (163, 175), (165, 174), (160, 179), (161, 182), (164, 183), (167, 183), (170, 181)):
        c.dot(x, y, "s5")
    c.fill("l4", oval(171, 178, 1.6, 1.6))
    # Split ring.
    c.line("ink", *oval(178, 178.6, 6, 5))
    c.line("d5", *oval(178, 178, 6, 5))
    c.line("w", *oval(178, 178, 6, 5, 0, 30, 110, 8))
    c.line("d3", *oval(178, 178, 6, 5, 0, 190, 280, 8))
    # A long brass key, and a steel one under it.
    c.line("ink", (184, 183), (203, 190))
    c.fill("d4", oval(184.4, 182.4, 3.6, 3))
    c.dot(183, 182, "o1")
    c.line("d5", (187, 183), (202, 188), w=2)
    c.line("w", (187, 182), (201, 187))
    c.dots("d3", (194, 187), (197, 188), (200, 189), (201, 189))
    c.fill("ink", oval(186.6, 175, 4.8, 3.8))
    c.line("ink", (190, 175), (209, 178), w=3)
    c.fill("l4", oval(186.6, 174.6, 4.2, 3.2))
    c.fill("l6", oval(187, 174, 3.2, 2))
    c.fill("o1", oval(185, 174.8, 1.6, 1.2))
    c.line("l5", (190, 174), (207, 177), w=2)
    c.line("l7", (191, 174), (206, 176))
    c.line("l3", (199, 178), (207, 179))
    c.dots("l4", (200, 179), (203, 179), (204, 179), (206, 180), (207, 180))


# ---- the money -----------------------------------------------------------

def coin():
    """A thick silver coin: milled edge, and a raised rim round its face."""
    c = Canvas(PALETTE, 24, 9)
    clear(c)
    c.fill("ink", oval(12, 2.6, 12, 2.6), [(0, 2.6), (24, 2.6), (24, 7), (0, 7)], oval(12, 7, 12, 2))
    c.within(c.region([(1, 2.6), (23, 2.6), (23, 6.4), (1, 6.4)], oval(12, 6.4, 11, 1.8)))
    for x in range(24):
        hi, lo = (("d2", "d2") if x < 3 else ("d3", "d2") if x < 7 else ("d4", "d3") if x < 13
                  else ("w", "d5") if x < 18 else ("d5", "d4") if x < 21 else ("d4", "d3"))
        c.line(hi if x % 2 else lo, (x, 2), (x, 8))
    c.within(None)
    # The rim and the face inside it.
    c.fill("d5", oval(12, 2.4, 11, 2.4))
    c.line("d3", (1, 2), (1, 3))
    c.line("d4", (2, 3), (4, 3))
    c.line("d6", (13, 4), (19, 4))
    c.fill("d4", oval(12, 2.5, 9, 1.5))
    c.line("d5", (7, 2), (17, 2))
    c.line("w", (11, 0), (17, 0))
    c.line("w", (13, 2), (16, 2))
    c.line("d3", (6, 3), (10, 3))
    return c


def sack():
    """A bag of coin, lying down and full, with its tied neck at the right."""
    c = Canvas(PALETTE, 24, 18)
    clear(c)
    out = [(1, 13), (1, 8), (1.6, 3), (4, .6), (9, 0), (14, .6), (17, 3), (18.4, 5.4), (20, 5.4), (22, 3), (24, 3.4),
           (23, 8), (24, 13), (22, 14.6), (20, 12.4), (19, 13), (19, 16), (17, 18), (3, 18), (1, 17)]
    c.fill("s1", out)
    c.within(c.region([(1.6, 12), (1.2, 8), (2.2, 4), (4.4, 1.6), (9, 1), (14, 1.6), (17, 4.4), (18, 8), (18, 15.4),
                       (16.6, 17), (3.4, 17), (2, 16)]))
    # Cloth pulled tight over the coins, and slack at the foot.
    c.fill("s2", [(0, 0), (24, 0), (24, 18), (0, 18)])
    c.fill("s3", [(3, 12), (3, 6), (5, 2), (18, 1), (18, 15), (12, 16), (7, 14)])
    c.fill("s4", [(5, 9), (6, 4), (9, 1), (15, 1), (18, 6), (18, 12), (14, 13), (9, 12)])
    c.fill("s5", [(8, 5), (10, 1.6), (15, 2), (17.6, 6), (17, 9), (13, 9), (9, 8)])
    c.fill("s6", [(11, 3), (14, 2.4), (16, 4), (16, 6), (12, 6)])
    c.line("s2", (18, 9), (14, 11), (9, 10))
    c.line("s5", (17, 11), (14, 12))
    c.line("s2", (17, 13), (13, 15), (10, 15))
    c.line("s2", (6, 3), (4, 7), (5, 11))
    c.line("s4", (5, 14), (8, 16), (13, 16))
    c.dots("s4", (3, 8), (3, 9))
    c.within(None)
    # The neck, fanned out, and the cord round it.
    c.fill("s4", [(19, 7), (22, 4), (23, 4), (22, 8), (23, 13), (22, 13), (19, 11)])
    c.fill("s6", [(20, 6.4), (22, 4), (23, 4), (22, 7)])
    c.line("s2", (20, 9), (20, 11))
    c.line("r4", (18, 6), (18, 12))
    c.dots("r5", (18, 6), (18, 7))
    c.dots("r2", (18, 11), (18, 12))
    return c


def bar():
    """A cast bar of gold: a bright top, and a front with a stamped mark."""
    c = Canvas(PALETTE, 32, 14)
    clear(c)
    c.fill("l1", [(4, 0), (28, 0), (32, 4), (32, 14), (0, 14), (0, 4)])
    # The top goes back from the front edge, all in the light.
    c.fill("l6", [(5, 1), (27, 1), (30.4, 4), (1.6, 4)])
    c.fill("l5", [(5, 1), (11, 1), (8, 4), (1.6, 4)])
    c.fill("l7", [(17, 1), (25, 1), (27, 4), (18, 4)])
    c.line("w", (20, 2), (25, 2))
    # The front edge, and the front in three tones from the lamp's side.
    c.line("l7", (1, 4), (30, 4))
    c.line("w", (17, 4), (28, 4))
    c.fill("l4", [(1, 5), (31, 5), (31, 13), (1, 13)])
    c.fill("l3", [(1, 5), (5, 5), (8, 13), (1, 13)])
    c.fill("l5", [(24, 5), (31, 5), (31, 11), (27, 11)])
    c.line("l3", (1, 11), (30, 11))
    c.line("l2", (1, 12), (30, 12))
    c.line("l3", (26, 12), (30, 12))
    # The mark: a sunk panel, dark above and lit below.
    c.fill("l3", [(10, 6), (22, 6), (22, 10), (10, 10)])
    c.line("l2", (10, 6), (21, 6))
    c.line("l2", (10, 6), (10, 9))
    c.line("l6", (11, 10), (22, 10))
    c.dots("l6", (12, 8), (14, 8), (15, 8), (17, 8), (18, 8), (20, 8))
    # Knocks on the corners.
    c.dots("l2", (3, 7), (29, 9))
    c.dots("l6", (3, 8), (29, 10))
    return c


# ---- the files -----------------------------------------------------------

def screen():
    c = Canvas(PALETTE)
    desk(c)
    strip(c)
    c.fill("o1", [(2, 18), (156, 18), (156, 122), (2, 122)])
    mat(c, "mat_credit")
    bill(c)
    total(c)
    book(c)
    mug(c)
    pen(c)
    keys(c)
    return c


def lay(c, piece, x, y):
    """Puts a sprite on a picture, without its clear pixels."""
    part = c.px[y:y + piece.h, x:x + piece.w]
    seen = piece.px != CLEAR
    part[seen] = piece.px[seen]


def with_money(c):
    """The desk as the game shows it, for the preview."""
    gold, bag, penny = bar(), sack(), coin()
    for i in range(7):
        lay(c, gold, 10 if i < 5 else 43, 101 - (i % 5) * 13)
    for i in range(8):
        lay(c, bag, 77 if i < 5 else 102, 97 - (i % 5) * 18)
    for i in range(9):
        lay(c, penny, 128, 106 - i * 7)
    return c


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    pieces = {"screen": screen(), "coin": coin(), "sack": sack(), "bar": bar()}
    for name in LEATHERS:
        c = Canvas(PALETTE)
        mat(c, name)
        pieces[name] = cut(c, *MAT, PALETTE)
    for name, c in pieces.items():
        c.levels[CLEAR] = CLEAR_COLOUR
        c.save(OUT / (name + ".png"))
        print(name, *check(OUT / (name + ".png")))
    im = with_money(screen()).image()
    im.resize((1024, 768), 0).save(PREVIEW)
