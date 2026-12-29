"""Draws the driving pictures: the dashboard with the map, the home street,
the road signs and the sprites. All of them have one palette.

Run it from any folder. It writes art/drive/*.png and x4 previews.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from pencil import check, curve, oval
from pencil_drive import CLEAR, DriveCanvas, enlarge

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "drive"
PREVIEW = TOP / "build" / "art"

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0), "white": (7, 7, 7),
    # Sea, from deep water to shoal and foam.
    "w1": (0, 1, 3), "w2": (0, 2, 4), "w3": (1, 3, 4), "w4": (1, 3, 5),
    "w5": (2, 4, 5), "w6": (4, 6, 6),
    # Lowland: deep shade, wood, bank, pasture, meadow, corn.
    "g1": (1, 2, 1), "g2": (1, 3, 2), "g3": (2, 3, 1),
    "g4": (2, 4, 2), "g5": (3, 4, 2), "g6": (4, 5, 2), "g7": (5, 5, 2),
    # Hills: cold shade to warm light.
    "h1": (1, 2, 2), "h2": (2, 3, 2), "h3": (3, 3, 2), "h4": (4, 4, 2),
    "h5": (5, 5, 3),
    # Rock of the cliffs.
    "c1": (3, 2, 2), "c2": (5, 3, 2), "c3": (5, 5, 5), "c4": (7, 7, 6),
    "c5": (5, 5, 4),
    # Sky in the windscreen, far hills and road.
    "k1": (2, 4, 6), "k2": (3, 5, 6), "k3": (4, 6, 7), "k4": (6, 6, 6),
    "k5": (7, 7, 6), "k6": (5, 5, 6), "k7": (7, 6, 5),
    "f1": (3, 4, 5), "f2": (2, 3, 4),
    # Black plastic, cool where the sky falls on it.
    "p1": (1, 1, 1), "p2": (1, 1, 2), "p3": (2, 2, 2), "p4": (2, 2, 3),
    "p5": (3, 3, 4), "p6": (4, 4, 5),
    # Chrome.
    "m1": (1, 2, 3), "m2": (2, 4, 5), "m3": (4, 5, 6), "m4": (6, 7, 7), "m5": (6, 5, 3),
    # Lit figures, lamps and signs.
    "amber0": (3, 1, 0), "amber1": (5, 3, 0), "amber2": (7, 5, 1), "amber3": (7, 6, 3),
    "red0": (3, 0, 0), "red1": (5, 0, 0), "red2": (7, 1, 1), "red3": (7, 4, 3),
    "green0": (0, 2, 1), "green1": (0, 3, 2), "green2": (1, 5, 2),
    "blue0": (0, 1, 2), "blue1": (0, 2, 5), "blue2": (2, 4, 7),
    # Brick, and the red paint of the car.
    "b1": (2, 1, 1), "b2": (3, 1, 1), "b3": (4, 2, 1), "b4": (5, 3, 2), "b5": (6, 4, 2),
    "r1": (2, 0, 1), "r2": (3, 0, 1), "r3": (4, 0, 1), "r4": (5, 1, 1), "r5": (6, 1, 1), "r6": (7, 3, 2), "r7": (7, 5, 4),
    # Skin.
    "skin0": (4, 2, 1), "skin1": (6, 4, 3), "skin2": (7, 6, 4),
}

# ---- the map ------------------------------------------------------------
# Places are those of the whole screen. The land is seen from high up in the
# south, with the light from the north-west: a south coast shows its cliff.

MAINLAND = [
    (112, -4), (158, -4), (159, 0), (163, -1), (166, 0), (170, 2), (171, 5),
    (174, 9), (177, 12), (177, 15), (175, 18), (176, 22), (177, 26), (178, 30),
    (181, 34), (182, 38), (185, 41), (182, 43), (185, 45), (190, 47), (195, 49),
    (200, 53), (202, 57), (205, 61), (209, 65), (212, 66), (208, 68), (208, 72),
    (210, 77), (214, 82), (217, 87), (214, 86), (211, 83), (207, 80), (202, 80),
    (195, 81), (195, 82), (201, 84), (206, 87), (210, 88), (215, 92), (218, 96),
    (219, 100), (218, 105), (214, 107), (212, 110), (214, 113), (218, 116),
    (222, 115), (222, 110), (225, 107), (230, 107), (236, 108), (241, 111),
    (245, 115), (247, 121), (246, 127), (244, 133), (243, 138), (240, 142),
    (235, 142), (238, 144), (239, 146), (236, 149), (231, 149), (233, 152),
    (229, 153), (233, 155), (231, 158), (226, 158), (221, 157), (217, 158),
    (217, 159), (222, 162), (226, 163), (231, 161), (229, 163), (226, 164), (231, 166), (237, 164),
    (242, 166), (241, 170), (242, 175), (238, 178), (233, 180), (233, 183),
    (227, 183), (222, 185), (218, 187), (212, 184), (205, 185), (199, 186),
    (197, 188), (195, 184), (191, 184), (187, 180), (188, 185), (184, 187),
    (178, 187), (178, 190), (172, 190), (170, 192), (166, 189), (162, 187),
    (157, 188), (154, 189), (153, 186), (152, 189), (152, 196), (112, 196),
    (117, 191), (121, 189), (123, 186), (124, 181), (125, 176), (128, 178),
    (130, 175), (127, 172), (131, 169), (137, 170), (142, 171), (148, 169),
    (153, 169), (151, 166), (153, 163), (155, 158), (158, 155), (159, 150),
    (162, 147), (159, 147), (156, 151), (153, 156), (147, 157), (145, 160),
    (142, 163), (136, 163), (131, 161), (129, 158), (125, 156), (121, 158),
    (122, 154), (118, 152), (110, 152), (110, 141), (118, 137), (123, 134),
    (127, 130), (129, 125), (132, 122), (128, 120), (130, 116), (133, 115),
    (129, 113), (130, 109), (125, 109), (121, 113), (116, 114), (118, 110),
    (122, 107), (126, 104), (130, 99), (135, 96), (140, 97), (145, 95),
    (148, 96), (151, 99), (152, 97), (149, 92), (151, 90), (154, 95), (159, 95),
    (155, 92), (152, 88), (152, 83), (154, 80), (159, 79), (154, 77), (151, 74),
    (153, 70), (156, 66), (154, 64), (157, 61), (154, 60), (152, 63), (151, 60),
    (149, 65), (147, 64), (146, 60), (143, 57), (139, 51), (139, 47), (142, 42),
    (142, 38), (146, 35), (153, 33), (146, 31), (140, 33), (136, 37), (132, 40),
    (128, 39), (126, 36), (125, 39), (122, 37), (124, 43), (121, 45), (112, 40),
]
ANGLESEY = [(118, 94), (121, 92), (125, 90), (128, 93), (131, 95), (129, 97),
            (127, 100), (122, 102), (119, 99)]
MAN = [(112, 66), (117, 58), (121, 56), (123, 53), (125, 56), (124, 61),
       (121, 65), (117, 69)]
WIGHT = [(183, 190), (186, 188), (189, 187), (193, 189), (190, 191), (188, 193),
         (185, 191)]
FRANCE = [(243, 196), (245, 190), (245, 184), (250, 180), (257, 178), (257, 196)]


def sea(c):
    c.fill("w2", [(120, 0), (256, 0), (256, 192), (120, 192)])
    # Deep water.
    c.fill("w1", curve((218, 0), (222, 16), (214, 28), (222, 44), (234, 60),
                       (232, 74), (240, 88), (248, 96), (258, 98)) + [(258, -2)])
    c.fill("w1", curve((116, 74), (124, 72), (132, 76), (134, 82), (127, 86),
                       (116, 88)))
    c.fill("w1", curve((118, 118), (122, 117), (124, 122), (121, 129), (116, 133)))
    # Shoals.
    for pts in (
            [(214, 108), (216, 100), (224, 98), (228, 104), (238, 106), (232, 110), (218, 118)],
            [(226, 150), (240, 148), (246, 154), (240, 160), (246, 164), (232, 168), (218, 162)],
            [(236, 176), (246, 170), (254, 174), (250, 182), (238, 188), (226, 186)],
            [(140, 60), (148, 68), (150, 82), (144, 92), (150, 98), (158, 98), (162, 78), (158, 58)],
            [(120, 46), (134, 44), (138, 36), (154, 31), (146, 44), (140, 54), (128, 50)],
            [(134, 164), (146, 160), (154, 156), (164, 144), (158, 160), (152, 168), (140, 168)],
            [(196, 80), (212, 80), (222, 88), (218, 94), (208, 86)],
            [(180, 186), (196, 182), (206, 188), (196, 194), (178, 194)],
            [(178, 28), (186, 34), (192, 44), (206, 54), (204, 62), (182, 46)]):
        c.fill("w3", curve(*pts, closed=True))


# What the cliffs are made of: a zone of the map, its upper and lower tone.
CLIFFS = [
    ("c4", "c3", [(204, 166), (256, 166), (256, 192), (204, 192)]),     # chalk
    ("c4", "c3", [(182, 186), (196, 186), (196, 192), (182, 192)]),
    ("c4", "c3", [(204, 63), (216, 63), (216, 72), (204, 72)]),
    ("c5", "c1", [(158, 183), (182, 183), (182, 192), (158, 192)]),     # limestone
    ("h5", "h3", [(148, 60), (164, 60), (164, 98), (148, 98)]),         # sand
    ("h5", "h3", [(194, 78), (256, 78), (256, 166), (194, 166)]),
    ("h2", "h1", [(120, 96), (134, 96), (134, 134), (120, 134)]),       # slate
    ("h2", "h1", [(120, 30), (150, 30), (150, 62), (120, 62)]),
]


def coast(c):
    land = c.region(MAINLAND, ANGLESEY, MAN, WIGHT, FRANCE)
    # The cliff that hangs below a south edge, and its shadow on the water.
    d1, d2, d3 = np.zeros_like(land), np.zeros_like(land), np.zeros_like(land)
    d1[1:], d2[2:], d3[3:] = land[:-1], land[:-2], land[:-3]
    c.paint(d3, "w1")
    c.paint(d2, "c1")
    c.paint(d1, "c2")
    for top, low, zone in CLIFFS:
        area = c.region(zone)
        c.paint(d2 & area, low)
        c.paint(d1 & area, top)
    c.paint(land, "g5")


# Surf where the swell meets a north, east or west shore.
SURF = [
    [(168, -1), (172, 2), (173, 5)], [(178, 12), (178, 16), (177, 18)], [(179, 27), (180, 30), (182, 32)],
    [(184, 38), (186, 40)], [(189, 45), (194, 47), (198, 50)], [(203, 56), (206, 60), (209, 63)],
    [(210, 71), (212, 76), (214, 79)], [(219, 93), (221, 98), (220, 102)], [(229, 105), (235, 106), (240, 109)],
    [(244, 112), (248, 117), (249, 122)], [(247, 130), (246, 135)], [(233, 163), (238, 162), (243, 164)],
    [(243, 169), (243, 173)], [(150, 77), (150, 81), (151, 86)], [(136, 48), (137, 51), (140, 55)],
    [(129, 98), (134, 94), (138, 95)], [(127, 118), (127, 121)], [(120, 90), (124, 88)],
    [(125, 172), (127, 169), (131, 167)], [(136, 168), (141, 169)], [(122, 181), (122, 184), (120, 187)],
    [(121, 111), (124, 107)], [(244, 186), (244, 189)],
]

# Swell on the open water: a place, and the runs of one group of waves.
SWELLS = [
    [(0, 0, 5), (1, 8, 12), (3, 3, 10), (6, -3, 2)],
    [(0, 2, 9), (2, -2, 3), (4, 5, 14), (5, -5, -1)],
    [(0, 0, 3), (2, 4, 11), (3, -4, 1)],
    [(0, 0, 6), (3, -5, 3), (5, 2, 6)],
]
WAVES = [
    (184, 17, 1), (199, 9, 2), (198, 24, 0), (190, 32, 2), (207, 38, 3), (214, 50, 1), (213, 60, 2),
    (218, 70, 0), (222, 82, 1), (228, 94, 0), (181, 5, 3), (243, 102, 2), (207, 17, 3),
    (226, 8, 1), (240, 18, 0), (229, 28, 2), (245, 34, 1), (232, 42, 0), (246, 52, 2), (240, 62, 1),
    (248, 74, 0), (238, 76, 3), (250, 88, 2), (248, 6, 3), (224, 20, 3), (251, 44, 3), (250, 64, 3),
    (124, 73, 0), (136, 68, 1), (134, 86, 2), (122, 48, 3), (133, 60, 3), (140, 76, 3), (124, 83, 2),
    (122, 120, 2), (122, 126, 3), (124, 165, 1), (136, 166, 3), (122, 171, 2),
    (249, 128, 0), (249, 138, 3), (244, 146, 1), (238, 156, 2), (250, 158, 1), (248, 168, 3),
    (232, 187, 0), (212, 189, 1), (201, 190, 3), (160, 191, 2),
]


# Where the shelf drops to deep water the two blues run into each other:
# strokes of one tone in the other.
DROP = [
    ("w2", [(3, 219, 227), (6, 222, 226), (12, 221, 231), (20, 217, 224), (23, 215, 221), (30, 214, 223), (34, 217, 221),
            (41, 220, 229), (47, 224, 230), (53, 229, 238), (57, 232, 236), (66, 233, 241), (70, 232, 237), (79, 235, 243),
            (84, 238, 243), (91, 243, 252)]),
    ("w1", [(5, 213, 219), (14, 215, 221), (17, 217, 221), (25, 208, 215), (28, 211, 214), (36, 211, 217), (44, 214, 222),
            (50, 221, 226), (61, 227, 234), (64, 229, 233), (73, 226, 232), (76, 228, 233), (87, 231, 239), (89, 235, 240),
            (97, 243, 250)]),
    ("w2", [(76, 128, 136), (79, 130, 138), (84, 125, 131)]),
    ("w1", [(73, 130, 137), (81, 134, 139)]),
]


def waves(c):
    for col, runs in DROP:
        c.within(c.of("w1", "w2"))
        c.rows(col, *runs)
    c.within(None)
    lit = {"w1": "w2", "w2": "w4", "w3": "w5"}
    before = {n: c.of(n) for n in lit}
    for x, y, n in WAVES:
        for dy, x0, x1 in SWELLS[n]:
            for px in range(x + x0, x + x1 + 1):
                for tone, area in before.items():
                    if 120 <= px < 256 and 0 <= y + dy < 192 and area[y + dy, px]:
                        c.dot(px, y + dy, lit[tone])
    water = before["w1"] | before["w2"] | before["w3"]
    # Foam lies where the water touches the land, near each line of SURF.
    shore = np.zeros_like(water)
    shore[1:] |= ~water[:-1]
    shore[:-1] |= ~water[1:]
    shore[:, 1:] |= ~water[:, :-1]
    shore[:, :-1] |= ~water[:, 1:]
    yy, xx = np.mgrid[0:c.h, 0:c.w]
    for n, pts in enumerate(SURF):
        near = np.zeros_like(water)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for t in np.linspace(0, 1, 12):
                near |= np.hypot(xx - x0 - (x1 - x0) * t, yy - y0 - (y1 - y0) * t) < 2.3
        c.paint(water & shore & near, "w6" if n % 3 == 0 else "w5")


# Ridges: the crest, then the length of each spur on its lit side and on its
# dark side. The first and last spur give the ends of the crest.
RIDGES = [
    # Southern Uplands and Cheviot: three crests, then the border hills.
    ([(119, 20), (125, 17), (131, 17), (137, 13), (144, 13), (149, 10), (157, 10)],
     [3, 6, 4, 6, 4, 5, 3], [3, 6, 4, 7, 4, 6, 3]),
    ([(119, 30), (125, 27), (130, 24), (136, 25), (142, 20), (149, 20), (155, 17)],
     [2, 5, 4, 5, 6, 4, 3], [2, 5, 6, 4, 6, 5, 3]),
    ([(161, 24), (164, 19), (169, 18), (171, 14)], [3, 5, 4, 2], [3, 6, 5, 2]),
    # Lakes: ridges that run out from the middle.
    ([(150, 40), (148, 44), (150, 48), (148, 53)], [2, 5, 4, 2], [3, 5, 5, 3]),
    ([(156, 42), (157, 46), (155, 51)], [2, 3, 2], [1, 3, 2]),
    # Pennines: one long crest that bends, with dales on its east side.
    ([(166, 35), (164, 40), (167, 45), (165, 51), (168, 57), (167, 62), (171, 68), (172, 74), (175, 80)],
     [2, 6, 4, 7, 4, 7, 4, 5, 2], [4, 8, 4, 10, 5, 10, 4, 7, 2]),
    ([(177, 84), (175, 89), (178, 94), (177, 100)], [2, 5, 4, 2], [2, 6, 5, 2]),
    # Yorkshire moors.
    ([(188, 60), (193, 56), (198, 57), (203, 61)], [2, 4, 4, 1], [2, 5, 4, 1]),
    # Wales: Snowdon, the Berwyns, the long back of the middle, the Beacons.
    ([(132, 107), (135, 103), (137, 99)], [4, 6, 2], [3, 6, 3]),
    ([(133, 115), (138, 110), (143, 109), (147, 103)], [3, 6, 5, 3], [3, 6, 6, 3]),
    ([(144, 115), (141, 120), (143, 125), (138, 130), (137, 136), (131, 141)],
     [3, 7, 5, 7, 5, 3], [3, 7, 5, 8, 6, 3]),
    ([(151, 118), (150, 124), (152, 129), (150, 135)], [2, 4, 3, 2], [2, 4, 4, 2]),
    ([(129, 150), (135, 147), (140, 149), (146, 145), (151, 146)], [2, 5, 4, 5, 2], [3, 6, 4, 6, 2]),
    # Exmoor and Dartmoor.
    ([(131, 175), (137, 173), (144, 174)], [1, 3, 1], [1, 4, 2]),
    ([(138, 191), (141, 186), (146, 185)], [3, 5, 2], [3, 5, 3]),
    # Man.
    ([(120, 63), (123, 58)], [2, 2], [2, 2]),
]

# Low hills of the south: chalk and limestone, a bank with a short shade.
DOWNS = [
    ([(157, 157), (161, 152), (165, 148), (170, 144)], [2, 3, 2, 1], [1, 3, 3, 1]),
    ([(190, 157), (196, 153), (202, 150), (207, 146)], [1, 3, 2, 1], [1, 3, 3, 1]),
    ([(204, 171), (211, 169), (219, 170), (227, 169), (234, 171)], [1, 2, 2, 2, 1], [1, 3, 2, 3, 1]),
    ([(203, 181), (210, 180), (217, 182), (223, 181)], [1, 2, 2, 1], [1, 3, 2, 1]),
    ([(170, 169), (177, 166), (184, 167)], [1, 2, 1], [1, 3, 2]),
    ([(162, 181), (168, 178), (174, 179)], [1, 2, 1], [1, 3, 1]),
    ([(205, 90), (207, 95), (209, 101)], [1, 2, 1], [1, 3, 1]),
    ([(200, 71), (202, 75), (205, 79)], [1, 2, 1], [1, 3, 1]),
]


def ridge(c, crest, lit, dark, low=False):
    """A crest with spurs. The light comes from the upper left, so one side of
    the crest is warm and the other cold; side valleys cut into both."""
    def side(sign, spurs, more=0, dip=.3):
        edge = []
        n = len(crest)
        for i, (x, y) in enumerate(crest):
            (x0, y0), (x1, y1) = crest[max(i - 1, 0)], crest[min(i + 1, n - 1)]
            dx, dy = x1 - x0, y1 - y0
            far = np.hypot(dx, dy)
            nx, ny = dy / far, -dx / far        # to one side of the crest
            if nx + ny > 0:
                nx, ny = -nx, -ny               # to the light
            nx, ny = nx * sign, ny * sign
            k = spurs[i] + more
            edge.append((x + .5 + nx * k, y + .5 + ny * k + (sign < 0)))
            if i < n - 1:                       # the head of the valley
                k = min(spurs[i], spurs[i + 1]) * dip + more
                edge.append(((x + crest[i + 1][0]) / 2 + .5 + nx * k,
                             (y + crest[i + 1][1]) / 2 + .5 + ny * k))
        return edge[::-1]
    spine = [(x + .5, y + .5) for x, y in crest]
    if low:
        c.fill("g3", spine + side(-1, dark))
        c.fill("g7", spine + side(1, [v * .6 for v in lit]))
        return
    c.fill("h2", spine + side(-1, dark))
    c.fill("h1", spine + side(-1, [v * .5 for v in dark], 0, .5))
    c.fill("h4", spine + side(1, lit))
    c.fill("h5", spine + side(1, [v * .5 for v in lit]))


def apron(c, crest, lit, dark):
    """The upland round a ridge, wider at each spur."""
    ends = list(crest)
    out = []
    for sign, spurs in ((-1, lit), (1, dark)):
        side = []
        for (x, y), v in zip(ends, spurs):
            side.append((x + sign * (v * .8 + 2), y + sign * v * .7 + 1))
        out += side if sign < 0 else side[::-1]
    c.fill("h3", curve(*out, closed=True, steps=3))


# Lowland: broad districts of one tone, then fields.
DISTRICTS = [
    ("g4", [(158, 74), (164, 80), (163, 84), (169, 86), (168, 94), (171, 99), (166, 103), (167, 109),
            (161, 108), (158, 113), (154, 108), (150, 104), (155, 101), (159, 97), (155, 88), (159, 82)]),
    ("g4", [(118, 31), (126, 34), (134, 30), (142, 31), (147, 27), (156, 29), (160, 27), (165, 32),
            (158, 33), (160, 39), (155, 40), (152, 36), (144, 34), (134, 36), (118, 38)]),
    ("g4", [(118, 172), (128, 170), (132, 178), (140, 178), (147, 171), (156, 170), (155, 175), (163, 177),
            (158, 181), (160, 188), (150, 187), (147, 182), (136, 184), (130, 194), (112, 192)]),
    ("g4", [(196, 172), (203, 175), (212, 173), (216, 176), (226, 173), (234, 175), (227, 180),
            (218, 178), (211, 181), (204, 178), (197, 181), (191, 178)]),
    ("g4", [(154, 130), (160, 128), (161, 133), (166, 137), (161, 141), (162, 146), (156, 145), (157, 138)]),
    ("h4", [(181, 46), (187, 46), (190, 50), (186, 54), (188, 60), (185, 64), (191, 67), (192, 72), (199, 74),
            (197, 79), (190, 81), (189, 75), (183, 72), (184, 66), (179, 60), (182, 54)]),
    ("h4", [(200, 88), (206, 88), (209, 92), (214, 93), (213, 98), (217, 101), (211, 104), (212, 108),
            (205, 110), (206, 104), (200, 102), (202, 96), (197, 93)]),
    ("h4", [(222, 119), (226, 112), (232, 114), (238, 111), (241, 117), (246, 118), (243, 125), (245, 129),
            (240, 134), (241, 138), (233, 138), (230, 143), (223, 139), (216, 142), (215, 135), (208, 134),
            (213, 129), (212, 124), (218, 124)]),
    ("h4", [(171, 172), (178, 170), (186, 170), (188, 174), (193, 176), (186, 178), (184, 182), (178, 178), (173, 179)]),
    ("h4", [(160, 5), (166, 6), (170, 4), (171, 9), (175, 12), (168, 13), (165, 10), (161, 10)]),
    ("h4", [(183, 110), (190, 107), (195, 111), (201, 112), (199, 117), (204, 122), (197, 121), (192, 117),
            (186, 119), (187, 114)]),
    ("h4", [(174, 136), (181, 135), (186, 139), (194, 138), (200, 142), (192, 144), (187, 143), (180, 146), (179, 141)]),
]

# A field: left, top, width, height, tone. Hedges leave the gaps.
FIELDS = [
    (217, 121, 5, 3, "g7"), (223, 120, 4, 4, "g4"), (228, 117, 6, 3, "g7"), (221, 126, 6, 3, "g5"),
    (229, 122, 5, 4, "g5"), (235, 121, 4, 3, "g4"), (236, 126, 5, 3, "g7"), (228, 128, 6, 4, "g7"),
    (219, 131, 5, 4, "g7"), (225, 134, 6, 3, "g4"), (233, 133, 5, 4, "g5"), (214, 135, 4, 3, "g5"),
    (201, 97, 4, 3, "g7"), (202, 102, 5, 3, "g5"), (208, 104, 4, 3, "g7"), (212, 97, 4, 4, "g5"),
    (185, 62, 4, 3, "g7"), (190, 67, 5, 3, "g7"), (186, 71, 4, 4, "g5"), (192, 74, 4, 3, "g5"),
    (184, 50, 4, 3, "g7"),
    (177, 172, 5, 3, "g7"), (183, 174, 4, 3, "g5"),
    (178, 113, 5, 3, "g6"), (184, 116, 4, 3, "g4"), (180, 119, 4, 4, "g6"), (188, 108, 5, 3, "g6"),
    (194, 113, 4, 4, "g6"), (199, 119, 5, 3, "g6"), (196, 139, 5, 3, "g6"), (202, 141, 4, 3, "g4"),
    (177, 137, 5, 3, "g6"), (183, 141, 5, 3, "g6"), (174, 151, 5, 3, "g6"), (180, 155, 4, 3, "g4"),
    (163, 101, 4, 3, "g5"), (158, 105, 5, 3, "g6"), (164, 107, 4, 3, "g6"), (150, 175, 5, 3, "g5"),
    (155, 180, 4, 3, "g6"), (128, 184, 5, 3, "g5"), (130, 3, 5, 2, "g6"), (142, 4, 5, 3, "g6"),
    (166, 27, 5, 3, "g6"), (171, 35, 4, 3, "g6"), (207, 175, 5, 2, "g6"), (221, 176, 5, 2, "g6"),
]

# A wood is a clump of round crowns in one of these outlines: its place, and
# the outline.
CLUMPS = [
    [" oo  oo   ", "ossoosso  ", "ssddssddoo", " dsooddsss", "  osssd dd", "  sddd    ", "   d      "],
    ["   oo ", " oossd", "ossddd", "sddoo ", " d ssd", "    d "],
    [" oo   ", "ossoo ", "sddssd", " d dd "],
    ["  oo    ", " ossdoo ", "ossddssd", "sddoosdd", " d ssdd ", "    dd  "],
    [" oo ", "ossd", " dd "],
]
WOODS = [
    (166, 22, 0), (129, 33, 2), (178, 44, 1), (158, 65, 4), (188, 88, 3), (182, 99, 2), (160, 112, 1),
    (170, 117, 4), (149, 146, 1), (226, 124, 0), (203, 125, 2), (184, 146, 2), (220, 147, 3),
    (207, 173, 0), (218, 175, 2), (180, 176, 1), (195, 161, 2), (152, 173, 2), (125, 187, 2),
    (120, 144, 4), (207, 115, 4), (137, 4, 2), (196, 64, 1), (249, 184, 3), (237, 112, 4), (199, 136, 4),
    (172, 158, 2), (123, 32, 4), (171, 184, 4), (174, 103, 4), (152, 34, 4),
]

RIVERS = [
    [(219, 160), (214, 158), (210, 160), (204, 158), (199, 157), (195, 154), (190, 153), (184, 151), (177, 153)],
    [(161, 148), (164, 143), (163, 138), (160, 133), (161, 126), (158, 120), (153, 117), (149, 117)],
    [(197, 83), (195, 88), (199, 94), (196, 100), (190, 105), (183, 109), (176, 110), (171, 107)],
    [(197, 83), (192, 79), (189, 73), (185, 68), (182, 62)],
    [(215, 112), (211, 118), (207, 123), (201, 126), (197, 130)],
    [(224, 110), (222, 117), (218, 124), (212, 128)],
    [(178, 30), (172, 32), (167, 32), (161, 30)],
    [(184, 42), (179, 42), (174, 45), (170, 45)],
    [(153, 33), (156, 36), (160, 40), (161, 45)],
    [(171, 5), (166, 7), (161, 13), (156, 14)],
    [(121, 3), (128, 8), (134, 9), (138, 12)],
    [(153, 187), (152, 182), (150, 178), (147, 176)],
    [(156, 95), (161, 92), (168, 92), (173, 88)],
    [(145, 160), (142, 155), (142, 151)],
    [(158, 151), (156, 143), (153, 139), (150, 137)],
    [(154, 79), (160, 76), (165, 73)],
]


def lowland(c, land):
    c.within(land)
    for tone, pts in DISTRICTS:
        c.fill(tone, curve(*pts, closed=True, steps=3))
    for x, y, w, h, tone in FIELDS:
        c.fill(tone, [(x + 1, y), (x + w + 1, y), (x + w, y + h), (x, y + h)])
    for pts in RIVERS:
        c.line("w3", *pts)
    for d in DOWNS:
        ridge(c, *d, low=True)
    c.within(None)


def woods(c, land):
    c.within(land)
    for x, y, n in WOODS:
        c.stamp(x, y, CLUMPS[n], {"o": "g3", "s": "g2", "d": "g1"})
    c.within(None)


def relief(c, land):
    c.within(land)
    for r in RIDGES:
        apron(c, *r)
    for r in RIDGES:
        ridge(c, *r)
    c.within(None)


def chart(c):
    c.within(c.region([(120, 0), (256, 0), (256, 192), (120, 192)]))
    sea(c)
    coast(c)
    c.within(None)
    waves(c)
    land = c.region(MAINLAND, ANGLESEY, MAN, WIGHT, FRANCE)
    land[:, :120] = False
    lowland(c, land)
    relief(c, land)
    woods(c, land)


# ---- the view through the windscreen --------------------------------------
# The horizon is y = 27, and the road runs to (71, 27).

def view(c):
    c.within(c.region([(0, 0), (120, 0), (120, 72), (0, 72)]))
    c.fill("k1", [(0, 0), (120, 0), (120, 48), (0, 48)])
    c.fill("k2", curve((-4, 12), (18, 10), (44, 13), (78, 9), (124, 11)) + [(124, 48), (-4, 48)])
    c.fill("k3", curve((-4, 20), (30, 18), (66, 20), (124, 17)) + [(124, 48), (-4, 48)])
    # A bank of cloud far off, lit from the left, with a flat foot.
    c.fill("k6", [(-1, 24)] + curve((-1, 13), (5, 9), (12, 10), (16, 14), (23, 13), (29, 17), (38, 18), (46, 22))
           + [(50, 24)])
    c.fill("k4", [(-1, 21)] + curve((-1, 13), (5, 9), (11, 10), (14, 14), (8, 17), (14, 18), (20, 14), (25, 14),
                                    (27, 18), (20, 20)))
    c.fill("k5", curve((-1, 13), (5, 9), (10, 10), (11, 13), (5, 15), (-1, 17)))
    c.fill("k5", curve((16, 15), (21, 13), (24, 15), (18, 17), closed=True))
    c.fill("k6", [(70, 25)] + curve((74, 22), (82, 20), (88, 16), (96, 17), (101, 13), (110, 15), (121, 12)) + [(121, 25)])
    c.fill("k4", curve((84, 20), (89, 16), (95, 17), (99, 14), (106, 15), (104, 19), (96, 19), (90, 21), closed=True))
    c.fill("k5", curve((99, 16), (102, 13), (107, 14), (105, 17), closed=True))
    c.fill("k5", curve((86, 19), (90, 16), (94, 17), (90, 19), closed=True))
    c.fill("k7", [(0, 24), (120, 24), (120, 30), (0, 30)])
    # Hills, far to near.
    c.fill("f1", curve((-2, 23), (12, 20), (26, 22), (40, 25), (54, 24), (66, 26), (84, 24), (98, 21), (112, 23), (122, 22))
           + [(122, 34), (-2, 34)])
    c.fill("f2", curve((84, 27), (96, 24), (106, 24), (122, 25)) + [(122, 34), (84, 34)])
    c.fill("h2", curve((-2, 27), (16, 24), (32, 26), (50, 27), (62, 28)) + [(62, 34), (-2, 34)])
    c.fill("g2", curve((-2, 29), (20, 28), (46, 28), (71, 28), (96, 28), (122, 27)) + [(122, 48), (-2, 48)])
    # Fields: long strips that turn to the light.
    c.fill("g5", [(0, 29), (30, 28), (56, 28), (24, 32), (0, 34)])
    c.fill("g6", [(8, 29), (28, 28), (38, 28), (14, 31), (2, 31)])
    c.fill("g5", [(84, 29), (122, 28), (122, 34), (98, 32)])
    c.fill("g7", [(94, 29), (112, 28), (120, 30), (104, 31)])
    c.fill("g4", [(0, 34), (24, 32), (56, 29), (66, 28), (30, 40), (4, 48), (0, 48)])
    c.fill("g4", [(76, 28), (98, 32), (122, 35), (122, 48), (112, 48)])
    # Hedges.
    c.line("g1", (0, 33), (12, 33), (24, 32), (40, 30), (56, 29))
    c.line("g1", (88, 30), (100, 32), (120, 35))
    # Road, verges and lines.
    c.fill("p5", [(70, 28), (73, 28), (124, 50), (14, 50)])
    c.fill("p6", [(70, 28), (72, 28), (76, 34), (62, 34)])
    c.fill("g6", [(69, 28), (70, 28), (22, 48), (14, 48)])
    c.fill("g6", [(73, 28), (74, 28), (124, 47), (122, 49)])
    c.line("k5", (68, 30), (30, 46))
    c.line("k5", (75, 30), (110, 45))
    for x0, y0, x1, y1 in ((72, 29, 72, 30), (73, 32, 74, 33), (75, 35, 77, 38)):
        c.line("k5", (x0, y0), (x1, y1))
    c.fill("k5", [(78, 40), (80, 40), (85, 46), (82, 46)])
    # Trees at the sides of the road.
    tree(c, 101, 32, 0)
    tree(c, 108, 34, 1)
    tree(c, 46, 31, 2)
    tree(c, 1, 35, 1)
    # The wiper at rest.
    c.line("ink", (0, 44), (12, 43), (34, 40))
    c.line("p6", (2, 43), (12, 42), (32, 39))
    # The rubber round the glass and the pillar at the driver's side.
    c.fill("ink", [(0, 0), (120, 0), (120, 2), (0, 2)])
    c.fill("ink", [(107, 0), (120, 0), (120, 50), (113, 50), (110, 6)])
    c.fill("p4", [(111, 0), (120, 0), (120, 50), (116, 50)])
    c.fill("p2", [(115, 0), (120, 0), (120, 50), (119, 50)])
    c.line("p6", (111, 2), (113, 24))
    c.line("p5", (113, 24), (115, 45))
    c.within(None)


TREES = [
    ["   ooo   ", " oosoos  ", "oossssds ", "osssdssdd", "sssdsdsdd", " sddsddd ", "  dd dd  ", "    d    ", "    d    "],
    ["  oo   ", " osso  ", "ossdss ", "sssdsdd", "sddsddd", " dd dd ", "   d   "],
    [" oo ", "ossd", "ssdd", " dd "],
]


def tree(c, x, y, n):
    """A tree with its foot at (x, y)."""
    rows = TREES[n]
    c.stamp(x - len(rows[0]) // 2, y - len(rows) + 1, rows, {"o": "g3", "s": "g2", "d": "g1"})


# ---- the dashboard ----------------------------------------------------------

MID = (60.5, 98.5)      # the middle of the dial


def arc(r, a0=180, a1=0, foot=None, steps=60):
    """A half circle round the middle of the dial, with straight sides down to
    foot."""
    pts = oval(*MID, r, r, 0, a0, a1, steps)
    if foot:
        pts = [(pts[0][0], foot)] + pts + [(pts[-1][0], foot)]
    return pts


def recess(c, x, y, w, h):
    """A black window in a chrome frame. The upper edge throws a shadow in,
    the lower edge takes the light."""
    c.fill("p3", [(x - 2, y - 1), (x + w + 2, y - 1), (x + w + 2, y + h + 1), (x + w + 1, y + h + 2),
                  (x - 1, y + h + 2), (x - 2, y + h + 1)])
    c.line("p6", (x - 2, y), (x - 2, y + h - 1))
    c.line("p5", (x + w + 1, y + 1), (x + w + 1, y + h - 1))
    c.fill("ink", [(x - 1, y - 1), (x + w + 1, y - 1), (x + w + 1, y + h), (x - 1, y + h)])
    c.line("m2", (x - 1, y + h), (x + w, y + h))
    c.line("m3", (x + 1, y + h), (x + w * 3 // 5, y + h))
    c.line("m4", (x + 4, y + h), (x + w // 3, y + h))
    c.line("p5", (x - 1, y + h + 1), (x + w // 2, y + h + 1))
    c.line("p2", (x + w // 2 + 1, y + h + 1), (x + w, y + h + 1))
    c.fill("black", [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def padding(c):
    """The top of the dashboard and the hood over the dial."""
    c.fill("p2", [(0, 46), (120, 46), (120, 108), (0, 108)])
    # The shelf under the glass, bright where the sky lies on it, then the
    # roll of its near edge.
    c.fill("p5", [(0, 46), (120, 46), (120, 49), (0, 49)])
    c.fill("p6", [(0, 46), (24, 46), (12, 48), (0, 48)])
    c.fill("p6", [(100, 46), (119, 46), (119, 48), (108, 48)])
    c.fill("p4", [(0, 49), (120, 49), (120, 53), (0, 53)])
    c.fill("p3", [(0, 53), (120, 53), (120, 55), (0, 55)])
    c.line("ink", (0, 56), (119, 56))
    c.line("p4", (0, 57), (119, 57))
    for x in (2, 8, 14, 100, 106, 112):
        lean = 1 if x < 60 else -1
        c.line("ink", (x + lean, 49), (x + 3 + lean, 49))
        c.line("ink", (x, 50), (x + 3, 50))
        c.line("p6", (x, 51), (x + 3, 51))
    # The hood: a thick roll with the light along its top.
    c.fill("ink", arc(61, foot=106))
    c.fill("p2", arc(60, foot=106))
    c.fill("p4", arc(60, 168, 24) + arc(56.6, 24, 168))
    c.fill("p5", arc(60, 150, 44) + arc(57.4, 44, 150))
    c.fill("p6", arc(60, 132, 62) + arc(58.2, 62, 132))
    c.fill("m3", arc(60, 118, 84) + arc(59, 84, 118))
    c.fill("p2", arc(57, foot=106))
    c.fill("ink", arc(55.4, foot=106))


def dial(c):
    # Chrome ring: the outer half looks up at the sky, the inner half shows
    # the same things the other way round.
    outer = ((180, 170, "p5"), (170, 160, "m2"), (160, 148, "m3"), (148, 112, "m4"), (112, 98, "m3"), (98, 84, "m2"),
             (84, 70, "m1"), (70, 60, "m2"), (60, 42, "m3"), (42, 30, "m2"), (30, 14, "m1"), (14, 0, "p5"))
    inner = ((180, 160, "m1"), (160, 146, "p5"), (146, 130, "m2"), (130, 116, "m3"), (116, 100, "p5"), (100, 60, "m1"),
             (60, 48, "p5"), (48, 34, "m2"), (34, 20, "m3"), (20, 8, "m5"), (8, 0, "p5"))
    c.fill("ink", arc(54.4, foot=105))
    c.fill("m2", arc(53.6))
    c.fill("m1", arc(52))
    for r1, r0, bands in ((53.6, 52, outer), (52, 50.6, inner)):
        for a0, a1, col in bands:
            c.fill(col, arc(r1, a0, a1, steps=8) + arc(r0, a1, a0, steps=8))
    c.fill("white", arc(53.6, 138, 122, steps=6) + arc(52.2, 122, 138, steps=6))
    c.rows("p5", *[(y, 7, 8) for y in range(98, 105)], *[(y, 112, 113) for y in range(98, 105)])
    c.rows("m1", *[(y, 9, 9) for y in range(98, 105)], *[(y, 111, 111) for y in range(98, 105)])
    c.fill("black", [(10, 98), (111, 98), (111, 104), (10, 104)])
    c.fill("black", arc(50.6))
    c.fill("ink", arc(49.4, foot=103))
    # The foot of the ring.
    c.rows("m2", (104, 9, 111))
    c.rows("m3", (104, 14, 58))
    c.rows("m4", (104, 20, 40))
    # The scale. The right half is the left half in a mirror.
    for i in range(17):
        a = np.radians(158 - 4.25 * i)
        r0 = 43 if i % 4 == 0 else 46.2
        pts = [(MID[0] + np.cos(a) * r, MID[1] - np.sin(a) * r) for r in (r0, 48.2)]
        for k, side in ((i, pts), (32 - i, [(120.99 - np.floor(x), y) for x, y in pts])):
            c.line("red2" if k >= 22 else "white" if k % 4 == 0 else "k6", *side)


def fascia(c):
    c.fill("p2", [(0, 105), (120, 105), (120, 192), (0, 192)])
    c.line("p4", (0, 106), (0, 190))
    c.line("ink", (119, 57), (119, 191))
    plate(c, 2, 106, 118, 134)
    plate(c, 2, 137, 118, 168)
    trim(c)
    plate(c, 2, 169, 118, 191)
    recess(c, 14, 118, 68, 13)
    recess(c, 6, 150, 108, 12)
    recess(c, 56, 171, 58, 16)
    lamps(c)
    knob(c)
    hazard_button(c)
    # The scale under the fuel.
    for i in range(9):
        x = 12 + i * 12 - (i == 8)
        c.line("red2" if i < 2 else "k6", (x, 165), (x, 166 if i % 2 == 0 else 165))


def plate(c, x0, y0, x1, y1):
    """A satin black plate with round corners that stands out of the panel."""
    def shape(k):
        return [(x0 + k + 2, y0 + k), (x1 - k - 2, y0 + k), (x1 - k, y0 + k + 2), (x1 - k, y1 - k - 2),
                (x1 - k - 2, y1 - k), (x0 + k + 2, y1 - k), (x0 + k, y1 - k - 2), (x0 + k, y0 + k + 2)]
    c.fill("ink", shape(-1))
    c.fill("p3", shape(0))
    c.within(c.region(shape(0)))
    c.line("p5", (x0, y0), (x1, y0))
    c.line("p6", (x0 + 8, y0), (x0 + 62, y0))
    c.line("p4", (x0, y0 + 2), (x0, y1 - 8))
    c.line("p2", (x1 - 1, y0 + 2), (x1 - 1, y1))
    c.line("p2", (x0 + 2, y1 - 1), (x1, y1 - 1))
    c.within(None)
    c.fill("p1", shape(1))


def trim(c):
    """A strip of bright metal between the two plates, with the sky in it."""
    c.rows("m2", (134, 1, 118))
    c.rows("m3", (134, 5, 76))
    c.rows("m4", (134, 12, 44))
    c.rows("m1", (135, 1, 118))
    c.rows("p5", (135, 5, 60))


def knob(c):
    """The small knob that sets the distance back."""
    c.stamp(4, 120, ["  kkk  ", " kmhsk ", "kmhhsdk", "khhssdk", "kssssdk", "ksssddk", " kdddk ", "  kkk  ", "   ll  "],
            {"k": "ink", "m": "m4", "h": "m3", "s": "p6", "d": "p4", "l": "p5"})


LAMP_ART = [
    ("green0", "green1", ["   o   ", "  oo   ", " oooooo", "oooooo ", " ooooo ", "  oo   ", "   o   "]),
    ("blue0", "blue1", ["  ooo o", " oo o  ", "oo  ooo", "oo  o  ", "oo  ooo", " oo o  ", "  ooo o"]),
    ("red0", "red1", ["   oo  ", "    o  ", "o oooo ", " oooooo", " oooo o", " oooo  ", "       "]),
    ("amber0", "amber1", [" o   o ", "o  o  o", "o  o  o", "o  o  o", "o     o", "o  o  o", " o   o "]),
]


def lamps(c):
    """Warning lamps at the foot of the dial, two on each side of the needle."""
    for (glass, sign, rows), x in zip(LAMP_ART, (17, 29, 85, 97)):
        y = 95
        c.fill("p4", [(x - 1, y - 1), (x + 8, y - 1), (x + 8, y + 8), (x - 1, y + 8)])
        c.fill(glass, [(x, y), (x + 7, y), (x + 7, y + 7), (x, y + 7)])
        c.stamp(x, y, rows, {"o": sign})
        c.rows("p5", (y + 7, x, x + 6))


def hazard_button(c):
    """The red push button at the edge of the plate: the light lies on its
    upper edge and its foot turns away."""
    c.stamp(107, 118, [
        " kkkkkkkk ",
        "kllllmmmmk",
        "klmmmmmmdk",
        "kmmmmmmmdk",
        "kmmmwwmmdk",
        "kmmmwwmmdk",
        "kmmwmmwmdk",
        "kmmwmmwmdk",
        "kmwwwwwwdk",
        "kmmmmmmmdk",
        "kmddddddek",
        "keeeeeeeek",
        "keeeeeeeek",
        " kkkkkkkk ",
    ], {"k": "black", "l": "red3", "m": "red1", "d": "red0", "e": "r1", "w": "white"})


def touch_up(c):
    """Single pixels where two shapes leave a speck between them."""
    c.dots("g4", (150, 32), (150, 33))
    c.dots("g5", (183, 42), (183, 43), (187, 185), (154, 188), (195, 186), (182, 43), (182, 42))
    c.dots("g6", (38, 41), (35, 42), (33, 43))
    c.dots("w2", (151, 168))
    c.dots("w3", (150, 168))
    c.dots("h1", (152, 20), (146, 14), (151, 50), (190, 60), (142, 150))
    c.dots("k5", (9, 9))
    c.dots("k1", (10, 9))
    c.dots("k2", (100, 13), (87, 16), (23, 13))


def screen():
    c = DriveCanvas(PALETTE)
    chart(c)
    view(c)
    touch_up(c)
    c.within(c.region([(0, 0), (120, 0), (120, 192), (0, 192)]))
    padding(c)
    dial(c)
    c.within(None)
    fascia(c)
    return c


# ---- the home street --------------------------------------------------------------
# The horizon is y = 86. Lines along the street run to (-90, 86), lines across
# it to (230, 86). One storey unit is measured on the front of the terrace.

EYE = 86
BASE, EAVES = 23, 57        # below and above the horizon, at x = 120


def front(s, v):
    """A point on the terrace: s houses from the right edge, and v from 0 at
    the pavement to 1 at the eaves."""
    x = -90 + 224 / (1 + .3 * s)
    f = (x + 90) / 210
    return (x, EYE + BASE * f - (BASE + EAVES) * f * v)


def street(depth, x):
    """The height of a line along the street, depth below the eye at x = 120."""
    return (x, EYE + depth * (x + 90) / 210)


def quad(c, col, s0, s1, v0, v1):
    c.fill(col, [front(s0, v0), front(s1, v0), front(s1, v1), front(s0, v1)])


def home_sky(c):
    c.fill("k2", [(0, 0), (120, 0), (120, 192), (0, 192)])
    c.fill("k1", [(0, 0), (120, 0), (120, 12)] + curve((120, 12), (80, 8), (40, 14), (-2, 9)))
    c.fill("k3", curve((-2, 34), (20, 30), (50, 33), (122, 26)) + [(122, 100), (-2, 100)])
    c.fill("k7", curve((-2, 60), (16, 57), (40, 60), (60, 58)) + [(60, 100), (-2, 100)])
    # Cloud that the low sun lights from the right.
    c.fill("k6", [(-1, 54)] + curve((-1, 40), (6, 36), (12, 38), (17, 32), (26, 30), (32, 35), (40, 36), (44, 42), (52, 46),
                                    (56, 51)) + [(50, 54)])
    c.fill("k4", curve((6, 46), (10, 40), (16, 40), (18, 34), (26, 31), (31, 36), (39, 37), (43, 43), (50, 47), (40, 48),
                       (34, 44), (24, 47), (14, 45), closed=True))
    c.fill("k5", curve((20, 38), (24, 32), (30, 35), (30, 39), (25, 41), closed=True))
    c.fill("k5", curve((33, 42), (37, 38), (42, 42), (48, 46), (40, 46), closed=True))
    c.fill("k5", curve((4, 41), (7, 37), (11, 39), (9, 43), closed=True))


def home_far(c):
    """The end of the street: a hill, a mill and its chimney."""
    c.fill("f1", curve((-2, 70), (10, 66), (24, 69), (40, 74), (60, 76)) + [(60, 100), (-2, 100)])
    c.fill("h2", curve((-2, 79), (12, 76), (30, 78), (50, 80)) + [(50, 100), (-2, 100)])
    c.fill("b2", [(8, 45), (12, 45), (13, 84), (7, 84)])
    c.fill("b3", [(10, 45), (12, 45), (13, 84), (10, 84)])
    c.rows("b4", (45, 7, 12), (48, 8, 11))
    c.fill("p4", [(-1, 70), (16, 72), (16, 96), (-1, 96)])
    c.fill("p5", [(-1, 70), (4, 67), (6, 70), (10, 68), (12, 71), (16, 70), (16, 74), (-1, 74)])
    for x in (2, 6, 10):
        c.rows("k7", (77, x, x + 1), (78, x, x + 1), (82, x, x + 1))


def terrace(c):
    # The roof: slate, with its ridge above the eaves.
    def roof(s, v):
        x, y = front(s, 1)
        f = (x + 90) / 210
        return (x - 7 * v * f, y - 24 * f * v)
    c.fill("p4", [roof(-.2, 0), roof(4.6, 0), roof(4.6, 1), roof(-.2, 1)])
    for v in (.17, .34, .5, .66, .82):
        c.line("p5", roof(-.2, v), roof(1.1 + v, v))
        c.line("p2", roof(1.5 + v, v), roof(2.4 + v * .6, v))
        c.line("p5", roof(2.8 + v, v), roof(3.5 + v * .5, v))
    for s0, s1, v0, v1 in ((.2, .5, .34, .5), (.75, 1, .5, .66), (1.3, 1.6, .17, .34), (2.2, 2.5, .5, .66)):
        c.fill("p5", [roof(s0, v0), roof(s1, v0), roof(s1, v1), roof(s0, v1)])
    c.line("p6", roof(-.2, 1), roof(4.6, 1))
    # The walls.
    quad(c, "b3", -.2, 4.6, 0, 1)
    for s in range(5):
        house(c, s)
    # Gutter, and its shadow on the bricks.
    a, b = front(-.2, 1), front(4.6, 1)
    c.fill("b1", [a, b, (b[0], b[1] + 2), (a[0], a[1] + 4)])
    c.line("ink", (a[0], a[1] + 1), b)
    c.line("p6", a, (b[0], b[1] - 1))
    # Chimney stacks on the party walls.
    for s in (0, 1, 2, 3, 4):
        x, y = roof(s + .02, .85)
        f = (x + 97) / 210
        w, h = 13 * f, 17 * f
        c.fill("b2", [(x - w * .75, y - h), (x - w * .2, y - h), (x - w * .2, y + 5 * f), (x - w * .75, y - 1 * f)])
        c.fill("b4", [(x - w * .2, y - h), (x + w * .45, y - h), (x + w * .45, y + 1 * f), (x - w * .2, y + 5 * f)])
        c.line("b5", (x - w * .75, y - h), (x + w * .45, y - h))
        c.line("b1", (x - w * .75, y - h + 1), (x + w * .4, y - h + 1))
        for k in (-.5, 0, .32) if f > .45 else (-.3, .2):
            c.fill("b5", [(x + w * k - 1, y - h - 5 * f), (x + w * k + 1, y - h - 5 * f), (x + w * k + 1, y - h),
                          (x + w * k - 1, y - h)])
            c.dot(x + w * k - 1, y - h - 1, "b3")


def smoke(c):
    """One fire is lit: a thin plume that the wind takes to the left."""
    c.fill("k6", curve((45, 20), (43, 16), (38, 14), (34, 10), (26, 9), (18, 5), (26, 5), (35, 6), (41, 10), (46, 13), (47, 20),
                       closed=True))
    c.fill("k4", curve((46, 19), (44, 14), (39, 11), (34, 8), (27, 7), (35, 7), (41, 11), (46, 14), closed=True))


DOORS = [("green0", "green1", "green2"), ("blue0", "blue1", "blue2"), ("r1", "r3", "r5"), ("p2", "p4", "p6"),
         ("green0", "green1", "green2")]


def house(c, n):
    near = n < 2
    # Courses of brick: a few runs of lighter and darker ones.
    for i, (s0, s1, v) in enumerate((
            (.05, .3, .08), (.1, .42, .16), (.6, .96, .56), (.05, .26, .52), (.3, .7, .54), (.42, .56, .7), (.44, .57, .78),
            (.42, .55, .86), (.9, .98, .7), (.88, .97, .8), (.02, .1, .66), (.03, .11, .76), (.02, .1, .86), (.6, .98, .12),
            (.62, .8, .06), (.3, .66, .93), (.02, .28, .94), (.7, .98, .95), (.36, .5, .3), (.35, .52, .38), (.36, .5, .22),
            (.38, .5, .46), (.03, .09, .3), (.02, .08, .4))):
        if n > 2 and i % 2:
            continue
        c.line(("b4", "b2", "b4")[i % 3], front(n + s0, v), front(n + s1, v))
    # The party wall: a downpipe.
    c.line("b1", front(n + .985, 0), front(n + .985, .97))
    if near:
        c.line("p5", front(n + .965, 0), front(n + .965, .97))
    # Upper windows, then the lower one, then the door.
    for s0, s1, v0, v1 in ((.12, .40, .62, .88), (.60, .86, .62, .88), (.54, .90, .17, .46)):
        window(c, n, s0, s1, v0, v1)
    dark, mid, lit = DOORS[n]
    quad(c, "k4", n + .09, n + .36, 0, .50)
    quad(c, "k5", n + .09, n + .36, .455, .50)
    quad(c, "ink", n + .12, n + .33, 0, .45)
    quad(c, "m2", n + .13, n + .32, .385, .44)
    quad(c, mid, n + .13, n + .32, .025, .37)
    if near:
        c.line(lit, front(n + .13, .36), front(n + .32, .36))
        c.line(lit, front(n + .135, .03), front(n + .135, .36))
        for s0, s1 in ((.16, .21), (.24, .29)):
            quad(c, dark, n + s0, n + s1, .06, .15)
            quad(c, dark, n + s0, n + s1, .21, .33)
            c.line(lit, front(n + s1, .06), front(n + s1, .15))
            c.line(lit, front(n + s1, .21), front(n + s1, .33))
        c.line("amber3", front(n + .25, .18), front(n + .20, .18))
    quad(c, "k4", n + .08, n + .37, -.01, .025)
    c.line("p5", front(n + .08, -.015), front(n + .37, -.015))


def window(c, n, s0, s1, v0, v1):
    """A sash window: stone lintel and sill, white frame, curtains, and the
    sky in the upper panes."""
    quad(c, "k4", n + s0 - .02, n + s1 + .02, v1, v1 + .045)
    c.line("k5", front(n + s0 - .02, v1 + .045), front(n + s1 + .02, v1 + .045))
    quad(c, "ink", n + s0, n + s1, v0, v1)
    quad(c, "white", n + s0 + .01, n + s1 - .005, v0, v1 - .012)
    a, b = n + s0 + .035, n + s1 - .03
    quad(c, "m1", a, b, v0 + .02, v1 - .035)
    m = (v0 + v1) / 2
    quad(c, "k2" if n % 2 == 0 else "m2", a, b, m + .02, v1 - .035)
    c.fill("k3", [front(a, v1 - .035), front(a + (b - a) * .5, v1 - .035), front(a + (b - a) * .2, m + .02),
                  front(a, m + .02)])
    # Curtains at both sides of the lower pane.
    w = (b - a) * .22
    for s in (a, b - w):
        quad(c, "k7" if n % 2 == 0 else "k4", s, s + w, v0 + .02, m)
    c.line("white", front(a, m), front(b, m))
    if n < 2:
        c.line("white", front((a + b) / 2, v0 + .01), front((a + b) / 2, v1 - .03))
    quad(c, "k4", n + s0 - .03, n + s1 + .03, v0 - .035, v0)
    c.line("b1", front(n + s0 - .02, v0 - .045), front(n + s1 + .02, v0 - .045))


def pavement(c):
    c.fill("p6", [street(BASE, 0), street(BASE, 120), street(29, 120), street(29, 0)])
    c.fill("k6", [street(BASE + 1, 60), street(BASE + 1, 120), street(27, 120), street(27, 78)])
    for x in (4, 12, 21, 32, 45, 60, 77, 97, 118):
        x0, y0 = street(BASE, x)
        c.line("p5", (x0, y0 + 1), (x0 + 5, street(27, x0 + 5)[1]))
    c.fill("k4", [street(27.4, 0), street(27.4, 120), street(29, 120), street(29, 0)])
    c.fill("p2", [street(29, 0), street(29, 120), street(32, 120), street(32, 0)])
    # The road: grey far off, near black where the words go.
    c.fill("p4", [street(31, 0), street(31, 120), (120, 192), (0, 192)])
    c.fill("p5", curve((-2, 101), (20, 104), (44, 109), (62, 114), (40, 112), (20, 109), (-2, 107)))
    c.fill("p2", curve((-2, 117), (24, 118), (54, 122), (86, 125), (122, 124)) + [(122, 192), (-2, 192)])
    c.rows("p4", (120, 6, 19), (122, 30, 44))
    c.rows("p2", (113, 4, 16), (115, 20, 33), (116, 8, 15))


# The car at the kerb. Its side runs along the street and its front across it.
# h is a height in metres above the road, with the eye at 1.6.

def flank(x, h):
    return (x, EYE + 33 * (x + 90) / 180 * (1 - h / 1.6))


def nose(x, h):
    return (x, EYE + 33 * (230 - x) / 140 * (1 - h / 1.6))


def side(c, col, *pts):
    c.fill(col, [flank(*p) for p in pts])


def face(c, col, x0, x1, h0, h1):
    c.fill(col, [nose(x0, h0), nose(x1, h0), nose(x1, h1), nose(x0, h1)])


def parked_car(c):
    # Its shadow falls away from the sun, to the left.
    c.fill("ink", [(33, 107), (44, 105), (112, 112), (113, 116), (91, 122), (84, 121), (40, 112)])
    # Cabin: roof, glass and pillars.
    c.fill("r2", [flank(39, .92), flank(45, 1.33), (47, 88.4), (66, 88), (89, 88.4), (98, 97.5), flank(77, .92)])
    c.fill("r5", [(47, 88), (66, 87.6), (88, 88), (90, 90), flank(67, 1.33), flank(46, 1.33)])
    c.line("r7", (48, 88), (66, 88), (86, 88))
    c.fill("ink", [flank(67.5, 1.30), (88.6, 90), (97.4, 97.2), flank(77, .93)])
    c.fill("m1", [(69, 91), (88, 91), (95, 97), (78, 98)])
    c.fill("k3", [(72, 91), (79, 91), (86, 98), (79, 98)])
    c.fill("m2", [(82, 91), (85, 91), (92, 97), (88, 98)])
    c.fill("ink", [(71, 98), (72, 95), (74, 95), (76, 98)])
    side(c, "ink", (43, .95), (46.5, 1.27), (56, 1.27), (56, .95))
    side(c, "ink", (58, .95), (58, 1.27), (65.6, 1.27), (73, .95))
    side(c, "m1", (44.4, .99), (47.4, 1.22), (55, 1.22), (55, .99))
    side(c, "m1", (59, .99), (59, 1.22), (65, 1.22), (71, .99))
    side(c, "k3", (47, 1.10), (48, 1.22), (54, 1.22), (51, 1.0))
    side(c, "k3", (60, 1.1), (60, 1.22), (64, 1.22), (62, 1.0))
    # The side.
    whole = [(39, .35), (38.6, .62), (39.4, .93), (77, .93), (90.6, .81), (91, .30), (86, .22), (42, .24)]
    side(c, "r3", *whole)
    c.within(c.region([flank(*p) for p in whole]))
    side(c, "r4", (38, .58), (38, .95), (77, .95), (92, .84), (92, .58))
    side(c, "r5", (39, .80), (39, .95), (77, .95), (92, .84), (92, .73), (76, .80))
    side(c, "r2", (38, .2), (38, .40), (92, .36), (92, .2))
    side(c, "ink", (38, .50), (38, .58), (92, .57), (92, .49))
    c.line("r7", flank(41, .90), flank(76, .90), flank(90, .80))
    c.line("p5", flank(58, .55), flank(72, .55))
    c.line("r1", flank(57, .24), flank(57, .92))
    c.line("r1", flank(74, .30), flank(75, .90))
    c.line("ink", flank(60, .74), flank(63, .74))
    c.line("k4", flank(60, .79), flank(63, .79))
    side(c, "amber2", (38, .62), (38, .82), (40.4, .82), (40.4, .62))
    c.within(None)
    wheel(c, 49.5, 3.7)
    wheel(c, 80.5, 4.8)
    # The bonnet, lit from the right.
    top = [flank(77, .93), (98, 97), nose(112, .81), flank(90.6, .81)]
    c.fill("r5", top)
    c.fill("r6", [(88, 98), (98, 97), nose(112, .81), (101, 101.4)])
    c.fill("r7", [(93, 98), (98, 97.4), (108, 100), (104, 100.6)])
    c.line("r3", flank(78, .93), (97, 97))
    c.line("r3", (84, 98), (97, 102))
    # The front.
    face(c, "r4", 90.6, 113, .30, .81)
    c.line("r6", nose(91, .80), nose(112, .80))
    face(c, "r1", 90.6, 113, .22, .36)
    face(c, "ink", 91, 112.4, .45, .76)
    for h in (.57, .68):
        c.line("p5", nose(97, h), nose(106, h))
    for x0, x1 in ((91.6, 96), (107, 111.6)):
        face(c, "k4", x0, x1, .52, .75)
        face(c, "white", x0 + 1, x1, .56, .71)
        c.line("w6", nose(x0 + 1, .56), nose(x1 - 1, .56))
    face(c, "amber2", 90.6, 91.8, .54, .74)
    # Chrome bumper, round the corner on to the side, and a plate.
    face(c, "k4", 90, 113.6, .34, .46)
    side(c, "m3", (85, .34), (85, .45), (90.6, .46), (90.6, .34))
    c.line("white", nose(91, .45), nose(113, .45))
    c.line("p5", nose(90, .33), nose(113, .33))
    c.line("p5", flank(85, .33), flank(90, .33))
    face(c, "k5", 98, 106, .20, .34)
    c.line("ink", nose(100, .27), nose(104, .27))
    side(c, "k4", (36.6, .34), (36.6, .45), (42, .45), (42, .34))
    # The tyre on the far side, below the bumper.
    face(c, "ink", 108, 112, 0, .24)
    c.dots("ink", (86, 108), (86, 112), (87, 112), (87, 113), (86, 113), (107, 111))
    # Door mirror.
    c.fill("ink", [(74, 96), (78, 96), (78, 99), (75, 99)])
    c.rows("p6", (96, 75, 77))


def wheel(c, x, w):
    cx, cy = flank(x, .29)
    r = .29 * 33 * (x + 90) / 180 / 1.6
    c.fill("black", oval(cx, cy - .6, w + 1.4, r + 1.6, 0, 0, 180) + [(cx - w - 1.4, cy + 1), (cx + w + 1.4, cy + 1)])
    c.fill("ink", oval(cx + 1, cy, w, r))
    c.fill("black", oval(cx, cy, w, r))
    c.fill("p5", oval(cx, cy, w * .62, r * .62))
    c.fill("k6", oval(cx + .3, cy - .3, w * .45, r * .45))
    c.fill("p2", oval(cx, cy, w * .22, r * .22))
    c.dot(cx + 1, cy - r * .4, "white")


def home():
    c = DriveCanvas(PALETTE, 120, 192)
    home_sky(c)
    home_far(c)
    terrace(c)
    smoke(c)
    pavement(c)
    parked_car(c)
    return c


# ---- the road signs -----------------------------------------------------------

def plate_sign(edge, field, lit):
    """A motorway or main road sign: a flat field in a white line."""
    c = DriveCanvas(PALETTE, 52, 28, CLEAR)

    def shape(k, r):
        x1, y1 = 52 - k, 28 - k
        return [(k + r, k), (x1 - r, k), (x1 - r / 3, k + r / 3), (x1, k + r), (x1, y1 - r), (x1 - r / 3, y1 - r / 3),
                (x1 - r, y1), (k + r, y1), (k + r / 3, y1 - r / 3), (k, y1 - r), (k, k + r), (k + r / 3, k + r / 3)]
    c.fill(edge, shape(0, 4))
    c.rows(lit, (0, 5, 40))
    c.fill("k4", shape(1, 3.4))
    c.fill("white", shape(1, 3.4)[:3] + [(49, 3), (30, 3), (3, 26), (1, 26)] + shape(1, 3.4)[-2:])
    c.fill(field, shape(3, 2))
    c.rows(edge, (24, 5, 46))
    c.rows(lit, (3, 6, 30))
    return c


def limit(national=False):
    c = DriveCanvas(PALETTE, 28, 28, CLEAR)
    c.fill("ink", oval(14, 14, 14, 14))
    if national:
        c.fill("k6", oval(14, 14, 13.2, 13.2))
        c.fill("k4", oval(13.6, 13.6, 12.6, 12.6))
        c.fill("white", oval(13.4, 13.4, 11.8, 11.8))
        c.within(c.region(oval(14, 14, 13.2, 13.2)))
        c.fill("ink", [(20.5, 0), (26.5, 6), (7.5, 28), (1.5, 22)])
        c.line("p4", (20, 2), (3, 21))
        c.within(None)
        return c
    c.fill("red0", oval(14, 14, 13.4, 13.4))
    c.fill("red1", oval(13.8, 13.8, 13, 13))
    c.fill("red2", oval(13.4, 13.4, 12.4, 12.4))
    c.line("red3", *oval(14, 14, 12.8, 12.8, 0, 112, 158, 8))
    c.fill("red0", oval(13.8, 13.8, 10.3, 10.3))
    c.fill("k4", oval(14, 14, 10.1, 10.1))
    c.fill("white", oval(14.2, 14.2, 9.8, 9.8))
    return c


DANGER = [
    " kk ", "kkkk", "kkkk", "kkkk", "kkkk", " kk ", " kk ", " kk ", "    ", " kk ", "kkkk", " kk ",
]
SLIPPERY = [
    "   kkkk    ", "  k    k   ", " kkkkkkkk  ", " k kkkk k  ", " kk    kk  ", "           ", "  k   k    ",
    "   k   k   ", "    k   k  ", "   k   k   ", "  k   k    ",
]
WORKS = [
    "      kk         ", "      kk         ", "    kkk          ", "   kkkkkk        ", "   kkk  kk       ",
    "   kkk   kk      ", "   kkk    k      ", "   kkkk    k     ", "  kk  kk   k  k  ", "  k    k   kkkkk ",
    " kk    k   kkkkkk", " kk    kk kkkkkkk",
]


def triangle(rows, x, y):
    c = DriveCanvas(PALETTE, 32, 28, CLEAR)

    def shape(k):
        """k is how far inside the edge of the sign it lies."""
        up, side = 1.94 * k, 1.66 * k
        r = max(2.4 - k * .4, .5)
        return [(16 - r * .7, up), (16 + r * .7, up), (16 + r * 1.3, up + r * .7), (31 - side, 26.4 - k - r),
                (32 - side - r * .3, 27.4 - k), (32 - side - r, 28 - k), (side + r, 28 - k), (side + r * .3, 27.4 - k),
                (side + 1, 26.4 - k - r), (16 - r * 1.3, up + r * .7)]
    c.fill("ink", shape(0))
    c.fill("red1", shape(.8))
    c.within(c.region(shape(.8)))
    c.fill("red2", [(p[0] - .7, p[1] - .7) for p in shape(1)])
    c.line("red3", (15, 2), (2, 25))
    c.within(None)
    c.fill("red0", shape(3.4))
    c.fill("white", [(p[0] + .3, p[1] + .5) for p in shape(3.9)])
    c.stamp(x, y, rows, {"k": "ink"})
    return c


# ---- the sprites ----------------------------------------------------------------
# k is the outline of all of them. A vehicle has a light, a middle and a dark
# tone (l, m, d), glass (g, w), chrome (c) and lamps (y, r).

ICONS = [
    ({"l": "red3", "m": "red2", "d": "red1"}, [
        "                ",
        "                ",
        "                ",
        "                ",
        "    kkkkkkk     ",
        "   klllllllk    ",
        "  klggkwgggmk   ",
        " klggwkggggwmk  ",
        "kllllllllllllkkk",
        "kmmmmmmmmmmmmllk",
        "krmmmmmmmmmmmmyk",
        "kdkkkddddddkkkdk",
        "ckkskkkkkkkkskkc",
        "  kkk      kkk  ",
        "                ",
        "                "]),
    ({"l": "green2", "m": "green1", "d": "green0"}, [
        "                ",
        "                ",
        "                ",
        "  c cc cc c     ",
        " kkkkkkkkkkk    ",
        "klllllllllllk   ",
        "kwgkwggkwgggmk  ",
        "kggkgggkggggwmkk",
        "kllllllllllllllk",
        "kmmmmmmmmmmmmmmk",
        "krmmmmmmmmmmmmyk",
        "kdkkkddddddkkkdk",
        "ckkskkkkkkkkskkc",
        "  kkk      kkk  ",
        "                ",
        "                "]),
    ({"l": "k3", "m": "blue2", "d": "blue1"}, [
        "                ",
        "                ",
        " kkkkkkkkk      ",
        "klllllllllkk    ",
        "kmmmmmmmmmkllk  ",
        "kmmmmmmmmmkgglk ",
        "kmmmmmmmmmkggwlk",
        "kmmmmmmmmmkggggk",
        "kmmmmmmmmmmllllk",
        "kddddddddddmmmmk",
        "krmmmmmmmmmmmmyk",
        "kdkkkddddddkkkdk",
        "ckkskkkkkkkkskkc",
        "  kkk      kkk  ",
        "                ",
        "                "]),
    ({"l": "amber3", "m": "amber2", "d": "amber1"}, [
        "kkkkkkkkkkkkkkk ",
        "klllllllllllllkk",
        "kmmmmmmmmmkllllk",
        "kmmmmmmmmmkggggk",
        "kmmmmmmmmmkggggk",
        "kmmmmmmmmmkgggwk",
        "kvvvvvvvvvkvvvvk",
        "kvvvvvvvvvmvvvvk",
        "kmmmmmmmmmmmmmmk",
        "kmmmmmmmmmmmmmyk",
        "kddddddddddddddk",
        "kdkkkddddddkkkdk",
        "ckkskkkkkkkkskkc",
        "  kkk      kkk  ",
        "                ",
        "                "]),
    ({"l": "white", "m": "amber3", "d": "amber2"}, [
        "                ",
        "                ",
        "     kkkkkk     ",
        "   kkllllllkk   ",
        "   klllmmmmmk   ",
        "  kllkkkkkkmmk  ",
        "  kllk    kmdk  ",
        "  klmk    kmdk  ",
        "  klmk    kmdk  ",
        "  klmk    kmdk  ",
        "  kmmkkkkkkddk  ",
        "   kmmmmmdddk   ",
        "   kkddddddkk   ",
        "     kkkkkk     ",
        "                ",
        "                "]),
    ({"l": "white", "m": "amber3", "d": "amber2"}, [
        "     kkkkkk     ",
        "   kkllllllkk   ",
        "  kllllllmmmmk  ",
        " klllkkkkkkmmmk ",
        " kllk      kmmk ",
        "kllk        kmdk",
        "kllk        kmdk",
        "kllk        kmdk",
        "klmk        kmdk",
        "klmk        kmdk",
        "klmk        kddk",
        " kmmk      kddk ",
        " kmmmkkkkkkdddk ",
        "  kmmmmddddddk  ",
        "   kkddddddkk   ",
        "     kkkkkk     "]),
    ({"l": "red3", "m": "red2", "d": "red1", "v": "white", "s": "k6", "b": "blue1"}, [
        "                ",
        "       k  kkk   ",
        "      klk kck   ",
        "     kllmkksk   ",
        "    kllmmmksk   ",
        "   kllmmmmmdk   ",
        "  kllmmmmmmddk  ",
        " klmmmmmmmmmddk ",
        "kkkkvvvvvvvskkkk",
        "  kvvvvvvvvssk  ",
        "  kvggkvkkkvsk  ",
        "  kvgwkvkbkvsk  ",
        "  kvkkkvkbkssk  ",
        "  kvvvvskbkssk  ",
        "  kkkkkkkkkkkk  ",
        "                "]),
    ({"l": "skin2", "m": "skin1", "d": "skin0", "b": "blue1", "s": "blue2"}, [
        "                ",
        "                ",
        "                ",
        "kkk kkkk        ",
        "kssklllmkkkkkk  ",
        "kbskllmmllllllk ",
        "kbskllmmmmmmmmk ",
        "kbskllmdkkkkkk  ",
        "kbskllmmmmk     ",
        "kbsklmmkkk      ",
        "kbskmmmmdk      ",
        "kbbkmmkkk       ",
        "kbbkdmmdk       ",
        "kkk kkkk        ",
        "                ",
        "                "]),
]
SAME = {"k": "ink", "g": "m1", "w": "m3", "c": "k4", "s": "k6", "y": "amber3", "r": "red3", "v": "white"}


def icons():
    c = DriveCanvas(PALETTE, 16, 128, CLEAR)
    for n, (tones, rows) in enumerate(ICONS):
        c.stamp(0, n * 16, rows, {**SAME, **tones})
    return c


PICTURES = {
    "screen": screen,
    "home": home,
    "sign_motorway": lambda: plate_sign("blue0", "blue1", "blue2"),
    "sign_road": lambda: plate_sign("green0", "green1", "green2"),
    "limit": limit,
    "national": lambda: limit(True),
    "danger": lambda: triangle(DANGER, 14, 12),
    "slippery": lambda: triangle(SLIPPERY, 11, 12),
    "works": lambda: triangle(WORKS, 8, 11),
    "icons": icons,
}


def sheet(made):
    """All the small pictures on one flat ground."""
    out = Image.new("RGB", (256, 136), (73, 73, 109))
    for name, x, y in (("sign_motorway", 4, 4), ("sign_road", 60, 4), ("limit", 116, 2), ("national", 148, 2),
                       ("danger", 4, 38), ("slippery", 40, 38), ("works", 76, 38)):
        paste(out, made[name], (0, 0, made[name].w, made[name].h), x, y)
    for n in range(8):
        for k, ground in enumerate(("g5", "w2")):
            x, y = 4 + n * 22 + 4, 76 + k * 28
            r, g, b = (round(v * 255 / 7) for v in PALETTE[ground])
            out.paste((r, g, b), (x - 3, y - 3, x + 19, y + 19))
            paste(out, made["icons"], (0, n * 16, 16, n * 16 + 16), x, y)
    return out


def paste(out, c, box, x, y):
    part = c.image().crop(box)
    solid = Image.fromarray((c.px[box[1]:box[3], box[0]:box[2]] != 255).astype(np.uint8) * 255)
    out.paste(part.convert("RGB"), (x, y), solid)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    made = {name: draw() for name, draw in PICTURES.items()}
    for name, c in made.items():
        big = PREVIEW / ("drive-%s-x4.png" % name) if name in ("screen", "home") else None
        c.save(OUT / (name + ".png"), big)
        print(name, *check(OUT / (name + ".png")))
    enlarge(sheet(made)).save(PREVIEW / "drive-signs-x4.png")
