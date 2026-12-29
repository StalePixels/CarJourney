"""Colours the original's loading screen: a loaded car in a lane at sunrise.

The set pixels of the original, the ink, come from its file. Every one of them
stays a line or a letter here. This program has the colours, and the shapes
that go behind, between and inside the lines.

The lane runs to (101, 57), the height of the viewer's eye. The sun is low on
the left, so the left faces are warm and the right ones cool.

Run it from any folder. It writes art/loading/screen.png and a x4 preview.
"""
from pathlib import Path
import sys

import numpy as np

from pencil import Canvas, check, curve, oval

TOP = Path(__file__).resolve().parents[2]
sys.path.insert(1, str(TOP / "tools"))
import config  # noqa: E402
import originals  # noqa: E402
import pictures  # noqa: E402

OUT = TOP / "art" / "loading" / "screen.png"
PREVIEW = TOP / "build" / "art" / "loading-x4.png"

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0),
    # Sky, from the night above to the sun at the horizon.
    "n1": (0, 1, 3), "s1": (1, 1, 3), "s2": (2, 2, 4), "s3": (3, 3, 5),
    "s4": (5, 3, 4), "s5": (6, 4, 3), "s6": (7, 5, 3), "s7": (7, 6, 4),
    # Hills and glass.
    "h1": (0, 1, 2), "h2": (1, 2, 3), "h3": (2, 3, 4), "h4": (3, 5, 5),
    "h5": (5, 6, 6),
    # Grass and trees.
    "g0": (0, 1, 1), "g1": (0, 2, 1), "g2": (1, 3, 1), "g3": (3, 4, 1),
    "g4": (5, 5, 2),
    # Red paint.
    "r1": (2, 0, 1), "r2": (3, 0, 1), "r3": (4, 0, 1), "r4": (5, 1, 1),
    "r5": (6, 1, 1), "r6": (7, 3, 1), "r7": (7, 5, 3),
    # Tarmac and steel.
    "d1": (1, 1, 2), "d2": (2, 2, 3), "d3": (3, 3, 4), "d4": (4, 4, 5),
    "d5": (5, 5, 6), "d6": (6, 6, 7), "white": (7, 7, 7),
    # Leather, brick and stone.
    "w1": (2, 1, 0), "w2": (3, 1, 1), "w3": (4, 2, 1), "w4": (5, 3, 1),
    "w5": (6, 4, 2), "t1": (2, 1, 2), "t2": (3, 2, 3), "t3": (4, 3, 3),
    "t4": (5, 4, 4), "t5": (6, 5, 4),
    # Gold, lamps and letters.
    "l1": (4, 2, 0), "l2": (6, 3, 0), "l3": (7, 5, 1), "l4": (7, 6, 2),
    "l5": (7, 7, 4), "l6": (7, 7, 6),
    # Skin.
    "f1": (3, 1, 1), "f2": (5, 2, 2), "f3": (6, 4, 3), "f4": (7, 5, 4),
    # The jacket.
    "b1": (0, 0, 2), "b2": (0, 1, 3), "b3": (1, 2, 5), "b4": (2, 4, 6),
}


def original_ink():
    """The set pixels of the original's loading screen."""
    cfg = config.load(pictures.CONFIG)
    tables = pictures.Tables(pictures.TABLES)
    tables.configure(cfg)
    screen = next(p for p in tables.pictures if p.id == pictures.LOADING_ID)
    data = screen.original(originals.Originals(str(TOP / "original"), cfg))
    pixels = np.frombuffer(bytes(screen.plain(data)), np.uint8)
    return pixels.reshape(screen.height, screen.width) == pictures.WHITE


class Screen(Canvas):
    """A canvas that keeps the ink apart from the paper."""

    def __init__(self):
        super().__init__(PALETTE)
        self.ink = original_ink()

    def box(self, x0, y0, x1, y1):
        """The pixels from (x0, y0) to (x1, y1), both ends included."""
        m = np.zeros_like(self.ink)
        m[y0:y1 + 1, x0:x1 + 1] = True
        return m

    def cell(self, *seeds, edge=None):
        """The paper round each seed, as far as the ink lets it go. edge is
        an area that it stays in, where the ink has a gap."""
        out = np.zeros_like(self.ink)
        for seed in seeds:
            todo = [seed]
            while todo:
                x, y = todo.pop()
                if (0 <= x < self.w and 0 <= y < self.h
                        and not self.ink[y, x] and not out[y, x]
                        and (edge is None or edge[y, x])):
                    out[y, x] = True
                    todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        return out

    def trace(self, col, *areas):
        """Gives the ink inside the areas a colour."""
        for a in areas:
            self.paint(a & self.ink, col)

    def lit(self, col, *areas):
        """Paints the paper inside the areas, and leaves the ink."""
        for a in areas:
            self.paint(a & ~self.ink, col)


# ---- the scene behind ------------------------------------------------------
def sky(c):
    c.fill("n1", [(0, 0), (256, 0), (256, 60), (0, 60)])
    c.fill("s1", [(0, 40), (256, 40), (256, 60), (0, 60)])
    c.fill("s2", [(0, 43), (30, 43), (44, 42), (92, 42), (108, 43), (150, 43),
                  (166, 44), (212, 44), (228, 45), (256, 45), (256, 60), (0, 60)])
    c.fill("s4", [(0, 46), (24, 46), (40, 45), (84, 45), (98, 46), (134, 46),
                  (150, 47), (190, 47), (206, 48), (256, 49), (256, 60), (0, 60)])
    c.fill("s5", [(0, 48), (70, 48), (88, 49), (128, 49), (150, 50), (184, 50),
                  (200, 51), (256, 52), (256, 60), (0, 60)])
    c.fill("s6", [(0, 51), (80, 51), (100, 52), (150, 52), (164, 53),
                  (256, 54), (256, 60), (0, 60)])
    c.fill("s7", [(0, 54), (90, 54), (120, 55), (256, 56), (256, 60), (0, 60)])
    # long thin clouds
    c.fill("s1", [(150, 43), (164, 42), (186, 42), (200, 43), (190, 45), (160, 45)])
    c.fill("s3", [(196, 47), (208, 46), (236, 46), (248, 47), (234, 48), (204, 48)])
    c.fill("s4", [(56, 50), (66, 49), (80, 49), (84, 50), (76, 51), (62, 51)])


def land(c):
    # far hills
    c.fill("h3", curve((112, 57), (138, 53), (156, 50), (178, 52), (196, 55),
                       (214, 52), (236, 49), (256, 50)) + [(256, 64), (112, 64)])
    c.fill("h2", curve((140, 60), (168, 56), (190, 56), (214, 58), (236, 55),
                       (256, 54)) + [(256, 66), (140, 66)])
    c.fill("h3", curve((0, 54), (20, 53), (44, 55), (66, 54), (90, 58))
           + [(90, 64), (0, 64)])
    # the sun, half behind them
    c.fill("l4", oval(70, 55, 7, 6))
    c.fill("l6", oval(70, 55, 5, 4))
    c.fill("h3", curve((54, 58), (62, 57), (78, 57), (90, 58)) + [(90, 62), (54, 62)])
    # the fields
    c.fill("g1", [(0, 60), (256, 60), (256, 160), (0, 160)])
    c.fill("g2", [(0, 60), (60, 59), (120, 59), (170, 60), (256, 60),
                  (256, 61), (170, 62), (110, 63), (0, 63)])
    c.fill("g3", [(54, 59), (90, 59), (88, 61), (54, 61)])
    # a rise in the field, where the first light comes
    c.fill("g2", curve((166, 112), (196, 111), (226, 107), (256, 108)) +
           curve((256, 111), (228, 111), (204, 115), (170, 114)))
    # a hedge and trees between the fields
    c.fill("g0", curve((140, 60), (150, 58), (160, 60), (174, 59), (186, 60),
                       (196, 57), (204, 55), (212, 57), (220, 60), (240, 59),
                       (256, 60)) + [(256, 62), (140, 62)])


def cottage(c):
    # the gable end in the sun, the long front in shade
    c.fill("t4", [(6, 72), (6, 53), (13, 45), (20, 53), (20, 72)])
    c.fill("t5", [(6, 72), (6, 54), (13, 46), (13, 72)])
    c.fill("t2", [(20, 53), (52, 53), (52, 72), (20, 72)])
    c.fill("t1", [(20, 53), (52, 53), (52, 55), (20, 55)])
    # slates
    c.fill("d2", [(13, 44), (46, 44), (54, 54), (21, 54)])
    c.fill("d3", [(13, 44), (46, 44), (47, 45), (14, 45)])
    c.line("d1", (21, 53), (53, 53))
    c.line("t5", (13, 44), (20, 52))
    # chimneys
    c.fill("w3", [(15, 41), (19, 41), (19, 46), (15, 46)])
    c.fill("w5", [(15, 41), (17, 41), (17, 45), (15, 45)])
    c.fill("w2", [(41, 41), (45, 41), (45, 45), (41, 45)])
    c.fill("w4", [(41, 41), (42, 41), (42, 45), (41, 45)])
    # windows and the door
    for x in (24, 44):
        c.fill("ink", [(x, 58), (x + 5, 58), (x + 5, 64), (x, 64)])
    c.fill("l3", [(25, 59), (28, 59), (28, 63), (25, 63)])
    c.fill("l5", [(25, 59), (26, 59), (26, 63), (25, 63)])
    c.fill("h2", [(45, 59), (48, 59), (48, 63), (45, 63)])
    c.fill("ink", [(34, 58), (39, 58), (39, 72), (34, 72)])
    c.fill("g1", [(35, 59), (38, 59), (38, 72), (35, 72)])
    c.fill("ink", [(12, 57), (14, 57), (14, 61), (12, 61)])


def garden_wall(c):
    c.fill("t2", [(0, 67), (64, 67), (64, 79), (0, 79)])
    c.fill("t4", [(0, 66), (66, 66), (66, 68), (0, 68)])
    c.fill("g0", [(0, 78), (66, 78), (66, 80), (0, 80)])
    stones = [
        (68, [0, 7, 13, 22, 29, 38, 44, 53, 60, 67]),
        (72, [-3, 4, 11, 17, 26, 34, 41, 49, 56, 65]),
        (75, [0, 8, 15, 22, 31, 37, 46, 52, 61, 69]),
    ]
    for (y, xs), h in zip(stones, (4, 3, 3)):
        for i, (a, b) in enumerate(zip(xs, xs[1:])):
            c.fill("t1", [(a, y), (b, y), (b, y + h), (a, y + h)])
            col = ("t3", "t2", "t3", "t2", "t2")[(i * 3 + y) % 5]
            c.fill(col, [(a, y), (b - 1, y), (b - 1, y + h - 1), (a, y + h - 1)])
    for x in (0, 9, 16, 25, 33, 42, 50, 59):
        c.dot(x, 67, "t2")
    # the bush in front of it
    c.fill("g0", curve((-2, 82), (0, 70), (5, 66), (11, 69), (14, 75), (17, 82)))
    c.fill("g1", curve((-2, 78), (1, 70), (5, 67), (9, 70), (11, 75), (6, 77)))
    c.fill("g2", curve((-2, 74), (1, 70), (5, 68), (6, 71), (3, 74)))


def tuft(c, x, y, h, col):
    """Blades of grass from one root."""
    c.line(col, (x, y), (x, y - h))
    c.line(col, (x - 1, y), (x - 2, y - h + 1))
    c.line(col, (x + 1, y), (x + 3, y - h + 1))


def lane(c):
    # verges, a lighter edge at the tarmac
    c.fill("g2", [(0, 118), (101, 57), (0, 104)])
    c.fill("g2", [(101, 57), (256, 172), (256, 190), (226, 160)])
    c.fill("g3", [(101, 57), (240, 162), (226, 162), (101, 60)])
    c.fill("g3", [(101, 57), (0, 128), (0, 131), (101, 60)])
    # tarmac
    c.fill("d2", [(101, 57), (231, 160), (0, 160), (0, 131)])
    c.line("d3", (101, 57), (230, 159))
    c.line("d3", (0, 131), (70, 80))
    for x, y, h, col in ((8, 100, 5, "g2"), (27, 92, 4, "g2"), (43, 88, 3, "g2"),
                         (14, 114, 5, "g3"), (36, 101, 4, "g3"),
                         (234, 153, 6, "g3"), (248, 156, 7, "g3"),
                         (189, 122, 4, "g2"), (246, 128, 5, "g2"),
                         (226, 118, 4, "g2")):
        tuft(c, x, y, h, col)
    # a milestone
    c.fill("g0", [(206, 134), (214, 132), (236, 134), (228, 137), (210, 137)])
    c.fill("t2", [(201, 137), (201, 121), (204, 118), (210, 118), (213, 121), (213, 137)])
    c.fill("t4", [(201, 136), (201, 121), (204, 118), (208, 118), (210, 121), (210, 136)])
    c.fill("t5", [(201, 134), (201, 121), (204, 118), (206, 118), (203, 122), (203, 134)])
    tuft(c, 203, 138, 3, "g3")
    tuft(c, 211, 138, 3, "g2")


def ground_shadow(c):
    c.fill("d1", [(134, 112), (146, 111), (162, 114), (176, 120), (181, 126),
                  (178, 131), (164, 135), (134, 138), (90, 138), (70, 136),
                  (70, 118)])
    c.fill("ink", [(70, 116), (136, 114), (144, 119), (148, 126), (144, 132),
                   (132, 136), (76, 136)])
    # tyres
    for x in (70, 119):
        c.fill("black", [(x, 118), (x + 13, 118), (x + 13, 133), (x + 11, 135),
                         (x + 2, 135), (x, 133)])
        c.fill("d2", [(x + 1, 124), (x + 2, 124), (x + 2, 133), (x + 1, 133)])
        c.fill("d1", [(x + 5, 124), (x + 6, 124), (x + 6, 134), (x + 5, 134)])


# ---- the car ---------------------------------------------------------------
def luggage(c):
    upper = c.box(85, 45, 115, 54)
    lower = c.box(85, 55, 115, 58)
    c.trace("w1", upper, lower)
    c.lit("w4", c.cell((98, 50)))
    c.lit("w5", c.cell((98, 50)) & c.box(88, 46, 108, 48))
    c.lit("w3", c.cell((98, 50)) & c.box(97, 51, 108, 53), c.box(105, 53, 107, 53))
    c.lit("w5", c.cell((88, 52)))
    c.lit("w2", c.cell((111, 50)))
    c.lit("l4", c.cell((93, 50), (103, 49)))
    c.lit("l3", c.box(94, 51, 94, 51) | c.box(104, 50, 104, 50))
    # the case under it
    c.lit("h3", c.cell((95, 58)))
    c.lit("h4", c.box(89, 56, 95, 57))
    c.lit("h2", c.box(105, 55, 113, 58))
    c.lit("h4", c.cell((86, 57)))
    c.lit("h1", c.cell((114, 55)))
    c.trace("l4", c.box(96, 56, 104, 57))


def cabin(c):
    # the edge of the roof
    c.lit("r5", c.box(85, 60, 115, 63))
    c.lit("r6", c.box(88, 60, 107, 60))
    c.lit("r3", c.box(106, 60, 114, 61))
    c.trace("r1", c.box(85, 59, 115, 64))
    # glass
    glass = c.cell((100, 70), (87, 77))
    c.lit("h1", glass)
    c.within(glass)
    c.fill("h2", [(84, 65), (116, 65), (118, 68), (82, 68)])
    c.fill("h3", [(92, 65), (101, 65), (91, 78), (81, 78)])
    c.fill("h4", [(94, 65), (97, 65), (87, 78), (84, 78)])
    # the seats
    c.fill("ink", [(104, 79), (105, 71), (107, 69), (111, 69), (113, 71), (115, 79)])
    c.within(None)
    c.trace("r1", c.box(85, 65, 85, 65))


def doors(c):
    left = c.box(67, 58, 84, 86)
    skin = c.cell((70, 76), (75, 62), (83, 64))
    c.lit("r5", skin & left)
    c.within(skin & left)
    c.fill("r6", [(66, 80), (69, 72), (73, 70), (72, 76), (70, 84)])
    c.fill("r3", [(76, 78), (86, 62), (86, 80), (72, 88)])
    c.within(None)
    c.lit("s5", c.cell((78, 68)))
    c.lit("s7", c.box(76, 63, 78, 69) & c.cell((78, 68)))
    c.lit("h2", c.box(74, 71, 80, 75) & c.cell((78, 68)))
    c.lit("h5", c.cell((73, 66)))

    right = c.cell((130, 78), (118, 66))
    c.lit("r3", right)
    c.lit("r2", right & c.region([(127, 72), (136, 80), (126, 86), (124, 78)]))
    c.lit("h3", c.cell((123, 68)))
    c.lit("h4", c.cell((123, 68)) & c.region([(121, 64), (123, 64), (125, 73), (123, 73)]))
    c.lit("r3", c.box(125, 60, 126, 66), c.box(127, 67, 129, 72))


def bonnet(c):
    top = c.cell((100, 92), (76, 92), (128, 95))
    c.lit("r5", top)
    c.within(top & ~c.ink)
    # the left wing turns up to the light
    c.fill("r6", [(78, 78), (85, 79), (80, 93), (76, 102), (66, 102)])
    c.fill("r7", [(79, 80), (82, 80), (78, 89), (73, 97), (70, 98)])
    # light on the middle
    c.fill("r6", [(86, 79), (97, 79), (90, 90), (83, 101), (81, 100), (86, 86)])
    c.fill("r7", [(88, 80), (93, 80), (88, 86), (87, 86)])
    c.fill("r6", [(104, 79), (108, 79), (105, 84), (103, 84)])
    # the right side falls away
    c.fill("r4", [(114, 79), (118, 79), (125, 103), (104, 103), (113, 92)])
    c.fill("r3", [(117, 79), (125, 79), (137, 102), (122, 102)])
    c.fill("r2", [(124, 79), (126, 80), (137, 102), (131, 102)])
    c.within(None)
    c.lit("ink", c.cell((100, 85)))
    c.lit("d2", c.box(92, 86, 109, 86))


def front(c):
    c.lit("r5", c.box(66, 100, 80, 113))
    c.lit("r3", c.box(122, 100, 136, 113))
    c.lit("r6", c.box(77, 103, 79, 104), c.box(66, 101, 67, 108))
    # grille
    c.lit("ink", c.cell((100, 104)))
    # lamps
    for a, b in ((69, 76), (124, 133)):
        c.lit("l4", c.box(a, 103, b, 111) & (c.cell((72, 107)) | c.cell((129, 107))))
    c.lit("l6", c.box(70, 106, 73, 109), c.box(128, 106, 131, 109))
    c.lit("l3", c.box(75, 106, 75, 110), c.box(125, 106, 125, 110))
    # bumper
    under = c.cell((100, 118))
    c.lit("d5", under)
    c.lit("white", under & c.region([(66, 113), (76, 115), (108, 115), (104, 117), (72, 117)]))
    c.lit("d4", under & c.box(64, 117, 137, 118))
    c.lit("d5", under & c.box(72, 117, 92, 117))
    c.lit("d4", under & c.region([(114, 114), (138, 112), (138, 119), (106, 119)]))
    c.lit("d3", under & c.region([(126, 113), (138, 112), (138, 119), (100, 119), (112, 117)]))
    c.lit("d1", under & c.box(64, 119, 137, 119))
    # the apron below it
    c.lit("r3", under & c.box(64, 120, 137, 124))
    c.lit("r4", under & c.box(76, 120, 100, 121))
    c.lit("r2", under & c.box(112, 120, 137, 124), under & c.box(96, 123, 137, 123))
    c.lit("d2", c.cell((74, 121), (100, 127), (128, 121)))
    # plate
    c.lit("l6", c.box(90, 126, 110, 130))
    for x in (92, 95, 98, 102, 105, 108):
        c.lit("d2", c.box(x, 127, x, 129))


def car_lines(c):
    c.trace("r1", c.box(64, 58, 84, 101), c.box(116, 58, 126, 101),
            c.region([(124, 57), (127, 57), (127, 66), (130, 67), (136, 80),
                      (134, 100), (137, 102), (118, 101)]))
    c.trace("r2", c.box(80, 78, 123, 99))
    c.trace("r7", c.box(79, 78, 104, 78))
    c.trace("r5", c.box(105, 78, 124, 78))
    c.trace("r1", c.box(134, 97, 135, 99), c.box(65, 100, 136, 114))
    c.trace("d4", c.box(91, 84, 110, 87))
    c.trace("d5", c.box(83, 105, 118, 111))
    c.trace("d6", c.box(83, 105, 98, 111))
    c.trace("ink", c.box(64, 112, 137, 114))
    c.trace("ink", c.box(64, 115, 137, 131))
    c.trace("d3", c.box(89, 128, 111, 131))
    c.trace("d1", c.box(133, 114, 137, 120))
    c.trace("d5", c.box(68, 103, 76, 111), c.box(124, 103, 133, 111))
    c.trace("d5", c.box(83, 75, 91, 77))


# ---- the driver ------------------------------------------------------------
def driver(c):
    head = c.cell((130, 50))
    c.lit("f3", head)
    c.within(head)
    c.fill("f4", [(122, 45), (130, 45), (130, 49), (127, 54), (122, 54)])
    c.fill("f2", [(132, 51), (139, 48), (139, 58), (125, 58), (125, 56), (129, 55)])
    # hair and ear
    c.fill("w2", [(133, 46), (139, 45), (139, 53), (135, 54), (133, 50)])
    c.fill("f4", [(131, 48), (133, 48), (133, 50), (132, 51), (131, 51)])
    # a flat cap, the peak over the eye
    c.fill("d2", [(124, 46), (124, 44), (128, 40), (139, 40), (139, 47), (134, 47), (131, 46)])
    c.fill("d3", [(126, 44), (129, 41), (136, 42), (134, 45), (127, 45)])
    c.fill("d4", [(127, 43), (129, 41), (133, 42), (131, 44), (127, 44)])
    c.fill("d1", [(125, 44), (132, 44), (132, 45), (125, 45)])
    c.fill("f3", [(125, 45), (132, 45), (132, 46), (125, 46)])
    c.within(None)
    c.trace("ink", c.box(122, 41, 139, 57))

    coat = c.box(126, 57, 145, 80)
    body = c.cell((138, 65), (136, 77), (131, 65), edge=coat)
    c.lit("b2", body)
    c.within(body)
    # shoulder and chest
    c.fill("b3", [(127, 57), (137, 57), (141, 64), (139, 68), (134, 66), (129, 61)])
    c.fill("b4", [(127, 58), (134, 58), (137, 61), (133, 62), (129, 60)])
    # the arm that lies on the door
    c.fill("b3", [(130, 64), (136, 66), (143, 70), (141, 74), (137, 71), (130, 67)])
    c.fill("b4", [(130, 64), (134, 66), (139, 69), (138, 70), (130, 66)])
    c.fill("b1", [(136, 75), (142, 77), (142, 80), (134, 80)])
    # its hand
    c.fill("f4", [(127, 62), (130, 62), (130, 65), (127, 65)])
    c.within(None)
    c.trace("ink", coat & ~c.region([(116, 57), (126, 57), (127, 66), (129, 67),
                                     (136, 80), (134, 84), (116, 84)]))
    # trousers
    legs = c.cell((134, 88))
    c.lit("t2", legs)
    c.lit("t1", legs & c.region([(134, 80), (140, 80), (137, 100), (134, 96)]),
          c.box(134, 95, 135, 98))
    c.trace("ink", c.box(136, 81, 139, 99))


# ---- signs and letters -----------------------------------------------------
def star(c):
    # each arm is a folded band: one half in the light, one in shade
    middle = (29, 22)
    arms = (("l5", (18, -4), (40, -4)), ("l4", (40, -4), (56, 23)),
            ("l3", (62, 23), (29, 62)), ("l4", (29, 62), (-4, 24)),
            ("l5", (2, 24), (18, -4)))
    for col, a, b in arms:
        c.trace(col, c.region([middle, a, b]) & c.box(8, 0, 48, 38))
    c.lit("l1", c.cell((31, 10), (17, 15), (42, 20), (18, 29), (34, 34)))
    c.lit("l2", c.box(30, 5, 30, 14), c.cell((31, 10)) & c.box(30, 14, 32, 14))


def crest(c):
    # a windmill on a hill, in a shield
    field = c.region([(5, 163), (19, 163), (20, 167), (21, 172), (21, 181), (3, 181),
                      (3, 172), (4, 167)])
    c.lit("h2", field)
    c.lit("h3", field & c.box(3, 170, 20, 175))
    c.lit("g1", field & c.region([(3, 181), (3, 179), (8, 176), (15, 175), (21, 178), (21, 181)]))
    c.lit("g0", c.box(5, 181, 19, 181))
    c.lit("w4", c.box(11, 169, 13, 174))
    c.trace("l4", c.box(2, 162, 21, 190))
    c.trace("l6", c.box(5, 164, 9, 174), c.box(10, 164, 14, 167))
    c.trace("s7", c.box(10, 168, 14, 175))
    c.trace("g4", c.box(5, 176, 19, 180))
    c.trace("l6", c.box(15, 173, 19, 177))
    c.lit("r3", c.box(4, 183, 19, 185), c.box(5, 186, 18, 189))
    c.trace("l6", c.box(6, 184, 18, 188))


def letters(c):
    shade(c, "ink", c.box(40, 142, 170, 155))
    c.trace("l5", c.box(40, 142, 170, 148))
    c.trace("l3", c.box(40, 149, 170, 155))
    c.trace("l6", c.box(165, 62, 255, 106))
    c.trace("h5", c.box(54, 4, 104, 14))
    c.trace("l6", c.box(54, 18, 226, 27))
    c.trace("l4", c.box(54, 28, 226, 36))
    c.trace("l4", c.box(24, 163, 170, 191))


def shade(c, col, area):
    """A shadow one pixel to the right of and below the letters."""
    low = np.zeros_like(c.ink)
    low[1:, 1:] = (c.ink & area)[:-1, :-1]
    c.lit(col, low)


def draw():
    c = Screen()
    sky(c)
    land(c)
    cottage(c)
    garden_wall(c)
    lane(c)
    ground_shadow(c)
    c.fill("b1", [(0, 160), (256, 160), (256, 192), (0, 192)])
    driver(c)
    luggage(c)
    cabin(c)
    doors(c)
    bonnet(c)
    front(c)
    car_lines(c)
    star(c)
    crest(c)
    letters(c)
    return c


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, PREVIEW)
    print(*check(OUT))
