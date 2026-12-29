"""Draws the traffic scene: a standing queue on a motorway in a wet dusk.

The view is from the driver's seat of the red car, in the middle lane. The eye
is 1.15 m above the road, and the lines along the road run to EYE. Beyond the
near vehicles the road climbs a hillside, so the queue shows above the roofs.
The low light is ahead and to the right.

Run it from any folder. It writes art/scenes/traffic.png and a x4 preview.
"""
from pathlib import Path

from pencil import Canvas, check, curve, oval
from pencil_places import Face, rows, stamp

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "scenes" / "traffic.png"
PREVIEW = TOP / "build" / "art" / "traffic-x4.png"

EYE = (160, 76)

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0),
    # Sky and air, from cold shadow to the clear strip on the horizon.
    "k2": (1, 2, 3), "k3": (1, 3, 4), "k4": (2, 4, 5),
    "k5": (4, 5, 5), "k6": (5, 6, 5), "k7": (7, 6, 4), "k8": (7, 7, 5),
    # Land, nearer to farther.
    "h1": (0, 1, 1), "h2": (1, 2, 2), "h3": (2, 3, 3), "h4": (3, 4, 4),
    "h5": (4, 5, 4), "h6": (3, 4, 2),
    # Aluminium, chrome and dirty white paint.
    "m1": (1, 1, 2), "m2": (2, 2, 3), "m3": (3, 3, 4), "m4": (4, 4, 4),
    "m5": (5, 5, 5), "m6": (6, 6, 5), "m7": (7, 7, 6),
    # Red paint, and lamps.
    "r1": (2, 0, 1), "r2": (3, 0, 1), "r3": (4, 1, 1), "r4": (5, 1, 1),
    "r5": (6, 3, 2), "r6": (7, 5, 3),
    "l1": (6, 0, 0), "l2": (7, 2, 1), "l3": (7, 5, 3), "l4": (7, 7, 4),
    "o1": (4, 2, 0), "o2": (6, 4, 0),
    # Sand-coloured paint, leather and card.
    "b1": (2, 1, 1), "b2": (3, 2, 1), "b3": (4, 3, 2), "b4": (5, 4, 3),
    "b5": (6, 5, 4),
    # Blue paint and the driver's jacket.
    "u1": (0, 0, 2), "u2": (0, 1, 3), "u3": (1, 2, 4), "u4": (2, 3, 5),
    "u5": (4, 5, 6),
    # Skin.
    "f1": (3, 1, 1), "f2": (5, 2, 2), "f3": (6, 4, 3), "f4": (7, 5, 4),
    # The radio's dial.
    "g1": (0, 2, 1), "g2": (1, 4, 2), "g3": (4, 6, 3),
}


def sky(c):
    c.fill("k8", [(0, 0), (256, 0), (256, 80), (0, 80)])
    # Layers of cloud, each with a torn lower edge above the clear strip.
    c.fill("k7", curve((-4, 48), (20, 44), (60, 45), (104, 40), (122, 41), (150, 36), (178, 36),
                       (192, 33), (214, 35), (236, 30), (260, 31)) + [(260, -2), (-4, -2)])
    c.fill("k6", curve((-4, 42), (80, 38), (112, 37), (126, 33), (150, 34), (166, 29),
                       (194, 31), (208, 27), (232, 28), (260, 23)) + [(260, -2), (-4, -2)])
    c.fill("k5", curve((-4, 36), (80, 33), (104, 33), (118, 29), (142, 30), (156, 24),
                       (186, 26), (200, 21), (226, 22), (260, 16)) + [(260, -2), (-4, -2)])
    c.fill("k4", curve((-4, 30), (20, 25), (70, 27), (96, 27), (108, 23), (130, 24), (146, 18),
                       (178, 20), (194, 15), (218, 16), (238, 10), (260, 11)) + [(260, -2), (-4, -2)])
    c.fill("k3", curve((-4, 20), (30, 16), (90, 19), (104, 15), (128, 17), (142, 11), (172, 13),
                       (188, 8), (212, 9), (230, 4), (260, 5)) + [(260, -2), (-4, -2)])
    c.fill("k2", curve((-4, 9), (30, 6), (84, 9), (110, 7), (136, 5), (168, 5), (190, 1),
                       (214, 1), (230, -2)) + [(-4, -2)])
    # Torn cloud below the layers: thin, uneven, and lit from under.
    for body, under, shape in (
            ("k4", "k7", [(92, 34), (97, 31), (106, 32), (112, 29), (121, 30), (129, 32), (120, 33), (110, 35), (101, 34)]),
            ("k3", "k6", [(150, 27), (160, 24), (166, 25), (175, 21), (186, 23), (199, 22), (190, 26), (178, 26), (170, 29), (160, 28)]),
            ("k4", "k8", [(196, 33), (206, 30), (216, 31), (224, 27), (238, 27), (252, 24), (258, 25), (258, 28), (244, 30), (232, 32), (222, 31), (212, 34)]),
            ("k5", "k8", [(152, 38), (162, 36), (172, 37), (184, 35), (178, 38), (166, 39)]),
            ("k2", "k5", [(206, 14), (216, 11), (226, 12), (236, 7), (250, 8), (258, 6), (258, 11), (244, 14), (232, 14), (222, 17)])):
        c.fill(under, [(x, y + 1.6) for x, y in shape])
        c.fill(body, shape)
    rows(c, "k7", (29, 140, 151), (30, 146, 158), (24, 214, 226), (25, 208, 218))
    rows(c, "k8", (35, 128, 139), (36, 122, 131), (31, 172, 187), (32, 166, 176))


def hills(c):
    # Three ridges, each paler and warmer than the one before it.
    c.fill("h5", curve((-4, 46), (30, 41), (88, 46), (112, 45), (128, 42), (150, 44), (186, 45),
                       (206, 41), (228, 38), (244, 40), (260, 38)) + [(260, 90), (-4, 90)])
    c.fill("h4", curve((-4, 54), (60, 50), (110, 50), (126, 47), (148, 47), (170, 44), (210, 45),
                       (226, 43), (246, 45), (260, 42)) + [(260, 90), (-4, 90)])
    c.fill("h3", curve((-4, 58), (60, 56), (110, 57), (132, 52), (156, 46), (176, 42.5),
                       (190, 41), (206, 43), (226, 49), (260, 53)) + [(260, 90), (-4, 90)])
    # Fields on the slope take the light in strips that narrow uphill.
    c.fill("h6", [(150, 50), (164, 45.5), (174, 44), (173, 47), (164, 50), (154, 53)])
    c.fill("h6", curve((126, 62), (138, 56), (152, 54), (166, 52.6), (180, 53), (170, 57),
                       (152, 61), (134, 66)))
    c.fill("h6", [(208, 46), (218, 48), (232, 53), (226, 55), (214, 51)])
    c.fill("h2", [(130, 54), (147, 50), (152, 53), (137, 56), (126, 61)])
    c.fill("h2", curve((124, 72), (140, 64), (160, 60), (182, 56), (190, 59), (172, 66), (150, 73)))
    # Hedges, broken by gates.
    for pts in ([(126, 62), (138, 56), (152, 53)], [(156, 52), (168, 50), (176, 48)],
                [(150, 50), (155, 54), (153, 60)], [(208, 45), (216, 51), (226, 55), (238, 57)],
                [(133, 66), (150, 61), (160, 59)]):
        c.line("h1", *curve(*pts))
    # Woods: a ragged top, and a paler rim where the sky comes through.
    c.fill("h2", [(126, 52), (128, 48), (130, 49), (132, 46), (135, 47), (137, 44), (140, 46),
                  (143, 45), (146, 47), (148, 46), (150, 49), (146, 51), (136, 53)])
    c.fill("h2", [(201, 43), (203, 40), (205, 41), (208, 38), (211, 40), (213, 39), (216, 42),
                  (220, 42), (222, 45), (225, 46), (226, 49), (214, 46)])
    # The near bank beyond the other carriageway, with its trees.
    c.fill("h2", [(196, 82), (206, 70), (214, 64), (217, 61), (221, 62), (223, 57), (227, 55),
                  (230, 57), (233, 52), (237, 50), (240, 52), (243, 48), (248, 45), (251, 47),
                  (254, 43), (256, 42), (256, 92), (196, 92)])
    c.fill("h1", [(212, 80), (218, 71), (224, 68), (228, 63), (232, 64), (236, 59), (241, 60),
                  (245, 55), (249, 56), (252, 52), (256, 52), (256, 92), (212, 92)])
    for x, y, h in ((233, 60, 9), (243, 55, 8), (250, 54, 8), (225, 65, 7)):
        c.line("h1", (x, y), (x, y - h))
        c.line("h1", (x, y - 3), (x + 2, y - 6))
        c.line("h1", (x, y - 4), (x - 2, y - 7))


def pylons(c):
    """A line of pylons that crosses the hill and shrinks with distance."""
    for x, y, h, col in ((143, 58, 25, "h2"), (199, 45, 13, "h2"), (228, 42, 8, "h4")):
        w = h * .16
        c.line(col, (x - w, y), (x, y - h))
        c.line(col, (x + w, y), (x, y - h))
        for f, r in ((.66, .24), (.8, .18), (.93, .11)):
            c.line(col, (x - h * r, y - h * f), (x + h * r, y - h * f))
        if h > 20:
            c.line(col, (x - w, y), (x + w * .6, y - h * .36))
            c.line(col, (x + w, y), (x - w * .6, y - h * .36))
    c.line("h4", *curve((149, 38), (172, 38), (196, 34)))
    c.line("h4", *curve((202, 34), (214, 36), (227, 35)))
    c.line("h4", *curve((137, 38), (120, 38), (100, 32)))


def far_road(c):
    """The road on the hillside, and the queue on it."""
    left = curve((146, 80), (166, 70), (190, 63), (199, 58), (194, 54), (180, 50),
                 (176.5, 46.5), (182, 43), (187, 40.6))
    right = curve((190, 40.6), (186, 43.6), (184.6, 46), (191, 48.7), (207, 52.5), (217, 58),
                  (213, 66), (205, 74), (198, 84))
    c.fill("m3", left + right)
    c.within(c.region(left + right))
    c.fill("k5", left + curve((188.5, 40.4), (184, 43.4), (180.8, 46.4), (184.6, 49.4), (199, 53.4),
                              (207, 57.8), (202, 64), (188, 71), (172, 84)))
    rows(c, "k7", (56, 200, 205), (57, 200, 206), (59, 199, 205), (60, 197, 203), (46, 177, 179),
         (62, 194, 200), (52, 189, 194), (50, 182, 186), (41, 186, 188), (42, 184, 186))
    c.line("h2", *curve((189, 40.4), (185, 43), (182, 46.4), (185, 48.8), (200, 53.2),
                        (208.6, 57.8), (203, 64), (190, 71), (180, 80)))
    c.within(None)


# Vehicles of the far queue, typed as pixels. d is the dark body, e its lit
# edge, g glass, R and r lamps, w a pale body, k the shadow on the road.
FAR = {
    "d": "m1", "e": "m4", "g": "k3", "R": "l2", "r": "l1", "w": "m6", "s": "m5", "k": "ink",
    "b": "b3", "B": "b2", "u": "u3", "v": "u2", "y": "o2", "h": "l4", "H": "l3", "c": "r3",
    "x": "m2", "n": "m3",
}


def far_queue(c):
    # From the crest down: first only lamps, then roofs, then whole vehicles.
    for x, y, col in ((187, 40, "l1"), (185, 41, "l2"), (183, 42, "l1"), (181, 43, "l2"),
                      (179, 44, "l1"), (177, 45, "l2"), (178, 47, "l2"), (181, 49, "l2")):
        c.dot(x, y, col)
        c.dot(x, y - 1, "m1")
    for x, y in ((188, 43), (186, 45), (189, 48), (196, 50)):
        c.dots("l4", (x, y))
    for x, y, art in (
            (184, 47, ("dd", "rr")), (187, 48, ("ss", "sn", "rr")), (190, 50, ("dd", "Rr")),
            (193, 49, ("www", "wsn", "wsn", "rkr")), (197, 52, (".u.", "uuu", "rvr")),
            (202, 54, (".dd.", "dged", "RddR")),
            (201, 58, (".ss.", "sggn", "RnnR", "k..k")),
            (194, 59, ("wwws", "wwsn", "wwsn", "wwsn", "rkkr")),
            (180, 57, (".yyyyn", "yyyynn", "yyyynn", "yyyynn", "yyyynn", "dddddd", "RdkkdR", "kk..kk")),
            (182, 66, ("..sssss..", ".sgggggn.", ".sgggggn.", "snnnnnnnn", "RRnnnnnRR", "nnnwwnnnn", "kk.....kk")),
            (170, 63, (".wwwwwws", "wwwwwwss", "wggwggss", "wggwggss", "wwwwwwss", "wwwwwwss",
                       "RwwwwwsR", "xxxxxxxx", "kk....kk")),
            (161, 68, ("..uuuuu..", ".uggggguv", "uuggggguv", "uuuuuuuuv", "RRuuuuRRv", "vvvwwvvv.", "kk....kk.")),
            (149, 60, ("wwwwwwwwwes", "wssssssssne", "wssssssssne", "wssssssssne", "wssssssssne",
                       "wssssssssne", "wssssssssne", "wssssssssne", "yyyyyyyyyyy", "wssssssssne", "xxxxxxxxxxx", "RRdddddddRR",
                       "ddk....kdd", "kkk....kkk")),
            (211, 58, ("hd", "dd")), (209, 63, (".xx.", "xggx", "hxxh")),
            (203, 69, (".xxxx.", "xggggx", "hhxxhh", "k....k"))):
        stamp(c, x, y, FAR, *art)


def near_road(c):
    """Wet tarmac between the near vehicles, down to the bonnet."""
    c.fill("m2", [(0, 88), (110, 84), (150, 79), (212, 79), (256, 88), (256, 124), (0, 124)])
    # The water gives back the clear strip of sky, in broken bands.
    rows(c, "m3", (86, 118, 200), (87, 112, 206), (89, 104, 204), (91, 108, 208), (93, 100, 206),
         (95, 176, 206), (97, 88, 126), (98, 178, 204), (100, 92, 122), (102, 180, 214))
    rows(c, "k5", (84, 124, 188), (85, 130, 192), (88, 128, 200), (90, 176, 198), (92, 178, 203),
         (94, 180, 200), (96, 180, 198), (99, 183, 197), (101, 186, 199), (104, 188, 200))
    rows(c, "k7", (86, 178, 187), (89, 180, 190), (91, 183, 195), (93, 185, 194), (95, 186, 196),
         (98, 188, 194))
    # Lane lines run to the eye point.
    for (x0, y0), (x1, y1) in (((183, 95), (186, 98)), ((194, 104), (201, 111)), ((177, 90), (178, 91))):
        c.fill("m6", [(x0, y0), (x0 + 2, y0), (x1 + 3, y1), (x1, y1)])
    for (x0, y0), (x1, y1) in (((120, 92), (112, 95)), ((100, 99.5), (84, 105.5))):
        c.fill("m6", [(x0 - 2, y0), (x0 + 1, y0), (x1 + 1, y1), (x1 - 4, y1)])


def verge(c):
    """The left bank: grass, bare trees and the hard shoulder."""
    c.fill("h2", [(0, 40), (6, 42), (14, 48), (26, 54), (26, 96), (0, 96)])
    c.fill("h1", [(0, 58), (8, 60), (16, 66), (27, 70), (27, 94), (0, 97)])
    for col, pts in (
            ("h1", [(4, 66), (5, 48), (4, 36), (7, 24)]), ("h1", [(5, 66), (6, 48), (5, 38)]),
            ("h1", [(5, 48), (10, 40), (13, 28)]), ("h1", [(10, 40), (16, 36), (19, 29)]),
            ("h1", [(4, 42), (0, 35)]), ("h1", [(5, 33), (2, 25)]), ("h1", [(12, 33), (10, 25)]),
            ("h1", [(18, 70), (19, 58), (21, 48)]), ("h1", [(19, 60), (24, 53)]), ("h1", [(19, 57), (16, 50)]),
            ("h1", [(14, 37), (15, 31)]), ("h1", [(7, 44), (12, 45)])):
        c.line(col, *pts)
    # Post-and-rail fence and the edge of the shoulder.
    c.line("m3", (0, 77), (26, 77))
    c.line("m3", (0, 81), (26, 80))
    for x in (3, 13, 22):
        c.line("m3", (x, 74), (x, 86))
    c.fill("m2", [(0, 93), (27, 89), (27, 124), (0, 124)])
    c.line("m5", (0, 98), (27, 93))


def lorry(c):
    back = Face((25, 9), (88, 9), (88, 80), (25, 80))
    side = Face((88, 9), (129, 47), (129, 78), (88, 80))
    # Shadow on the road, and what is seen through below the trailer.
    c.fill("ink", [(25, 100), (30, 107), (88, 107), (131, 91), (131, 78), (25, 80)])
    rows(c, "m2", (99, 45, 69), (101, 47, 68), (96, 44, 70), (93, 46, 69))
    rows(c, "m3", (91, 47, 68), (94, 50, 66))

    # The tractor unit shows past the end of the trailer.
    c.fill("u2", [(129, 57), (134, 58), (134, 82), (129, 84)])
    c.fill("k5", [(131, 60), (134, 60), (134, 67), (131, 67)])
    c.line("ink", (135, 60), (135, 66))

    # Side of the trailer: ribbed aluminium that takes the light from ahead.
    c.fill("m5", side.box(0, 0, 1, 1))
    c.within(c.region(side.box(0, 0, 1, 1)))
    for i in range(12):
        u = i / 12
        c.line("m4", side.at(u + .02, 0), side.at(u + .02, 1))
        if i > 3:
            c.line("m6", side.at(u + .05, .05), side.at(u + .05, .95))
        else:
            c.fill("m6", side.box(u + .035, .04, u + .05, .97))
    c.fill("m4", side.box(0, .8, 1, 1))
    c.fill("o1", side.box(0, .30, 1, .47))
    c.fill("o2", side.box(0, .32, 1, .39))
    c.fill("m3", side.box(0, .955, 1, 1.02))
    c.fill("m6", side.box(0, 0, 1, .03))
    # Road dirt thrown up from the wheels.
    c.fill("m3", side.pts((0, .82), (.06, .74), (.12, .8), (.2, .86), (.3, .84), (.42, .92), (.42, 1), (0, 1)))
    c.within(None)
    c.line("m7", side.at(0, 0), side.at(1, 0))
    c.line("m2", side.at(0, 1), side.at(1, 1))

    # Under the side: rear axles, landing legs, tank.
    for x, y, rx, ry in ((93, 93, 5, 11), (103, 90, 4.4, 9.6)):
        c.fill("black", oval(x, y, rx, ry))
        c.fill("m1", oval(x + .8, y, rx - 1.4, ry - 2.4))
        c.fill("m3", oval(x + 1, y, rx - 2.8, ry - 5.4))
        c.line("m2", *oval(x, y, rx - .5, ry - .5, 0, 20, 110, 10))
        c.dot(x + 1, y, "m5")
    c.fill("m1", [(110, 80), (119, 79), (119, 86), (110, 88)])
    c.line("m3", (110, 80), (118, 79))
    c.fill("m1", [(123, 79), (125, 79), (125, 88), (123, 88)])

    # The back is in shade. Two doors with their locking bars.
    c.fill("m2", back.box(0, 0, 1, 1))
    c.fill("m3", [(28, 14), (85, 14), (85, 76), (28, 76)])
    # Our own headlamps light the lower half of the doors.
    # A dipped beam has a flat top that kicks up to the left.
    c.fill("m4", [(29, 51), (39, 53), (52, 60), (85, 60), (85, 76), (29, 76)])
    c.fill("m5", [(32, 64), (45, 65), (54, 68), (73, 68), (80, 71), (80, 76), (32, 76)])
    c.line("m1", (56, 13), (56, 76))
    c.line("m4", (57, 14), (57, 59))
    c.line("m6", (57, 60), (57, 75))
    # Top rail, corner posts, marker lamps.
    c.line("m4", (25, 9), (88, 9))
    c.line("m3", (26, 10), (87, 10))
    c.line("m1", (28, 13), (85, 13))
    c.line("m3", (26, 11), (26, 79))
    c.line("m4", (87, 10), (87, 79))
    c.line("m1", (28, 14), (28, 76))
    c.line("m1", (85, 14), (85, 76))
    rows(c, "l1", (11, 29, 31), (11, 82, 84))
    # Four locking bars: a dark line, a lit line, brackets, and the handles.
    for x in (36, 48, 65, 77):
        c.line("m1", (x + 1, 14), (x + 1, 76))
        c.line("m4", (x, 14), (x, 58))
        c.line("m6", (x, 59), (x, 75))
        for y in (17, 35, 73):
            c.fill("m1", [(x - 1, y), (x + 3, y), (x + 3, y + 3), (x - 1, y + 3)])
            rows(c, "m4", (y, x - 1, x + 1))
    for x0, x1, y in ((37, 44, 57), (49, 54, 60), (58, 64, 60), (69, 76, 57)):
        c.line("m1", (x0, y + 1), (x1, y + 1))
        c.line("m6", (x0, y), (x1, y))
    # Hinges down both outer edges.
    for y in (20, 34, 48, 62):
        for x in (29, 81):
            c.fill("m2", [(x, y), (x + 4, y), (x + 4, y + 2), (x, y + 2)])
            rows(c, "m5", (y, x, x + 3))
    # Streaks of dirt run down from the brackets.
    for x, y0, y1 in ((33, 22, 30), (41, 40, 50), (53, 16, 26), (61, 38, 47), (71, 20, 33), (80, 50, 58)):
        c.line("m2", (x, y0), (x, y1))
    for x, y0, y1 in ((45, 63, 72), (52, 66, 75), (62, 64, 71), (70, 67, 75), (81, 66, 73)):
        c.line("m3", (x, y0), (x, y1))
    # Sill, bumper beam and lamps.
    c.fill("m1", [(25, 77), (88, 77), (88, 81), (25, 81)])
    c.line("m4", (26, 77), (87, 77))
    c.fill("m2", [(27, 84), (87, 84), (87, 91), (27, 91)])
    c.line("m4", (27, 84), (86, 84))
    for x in (28, 74):
        c.fill("ink", [(x, 85), (x + 12, 85), (x + 12, 90), (x, 90)])
        c.fill("l1", [(x + 1, 86), (x + 7, 86), (x + 7, 89), (x + 1, 89)])
        c.fill("l2", [(x + 2, 86), (x + 6, 86), (x + 6, 88), (x + 2, 88)])
        rows(c, "l3", (86, x + 3, x + 4))
        rows(c, "o2", (86, x + 8, x + 10), (87, x + 8, x + 10))
        rows(c, "o1", (88, x + 8, x + 10))
    # Number plate: marks, not letters.
    c.fill("o2", [(49, 86), (65, 86), (65, 90), (49, 90)])
    for x in (51, 53, 56, 58, 60, 62):
        c.line("ink", (x, 87), (x, 88))
    # Mudflaps and the twin tyres behind them.
    for x in (30, 70):
        c.fill("black", [(x, 91), (x + 15, 91), (x + 15, 105), (x + 13, 107), (x + 2, 107), (x, 105)])
        c.fill("m1", [(x + 1, 91), (x + 14, 91), (x + 14, 100), (x + 1, 100)])
        c.line("m2", (x + 2, 99), (x + 13, 99))
        c.line("ink", (x + 7, 100), (x + 7, 106))
        rows(c, "m1", (102, x + 1, x + 5), (104, x + 1, x + 5), (102, x + 9, x + 13), (104, x + 9, x + 13))
    # Red light on the wet road.
    rows(c, "r2", (108, 26, 44), (110, 24, 42), (112, 28, 45), (108, 72, 90), (110, 74, 94), (112, 70, 88), (114, 76, 92))
    rows(c, "l1", (109, 30, 39), (111, 31, 38), (109, 76, 86), (111, 77, 85), (113, 78, 84))


def van(c):
    """A white panel van, two vehicles ahead in the right lane."""
    c.fill("m5", [(188, 66), (190, 64), (207, 64), (209, 66), (209, 84), (188, 84)])
    c.fill("m4", [(182, 68), (188, 66), (188, 84), (182, 82)])
    c.fill("m6", [(189, 65), (208, 65), (208, 67), (189, 67)])
    c.line("m7", (190, 64), (206, 64))
    c.fill("k2", [(190, 69), (197, 69), (197, 75), (190, 75)])
    c.fill("k2", [(200, 69), (207, 69), (207, 75), (200, 75)])
    rows(c, "k5", (69, 194, 196), (70, 193, 195), (69, 204, 206), (70, 203, 205))
    c.line("m2", (198, 66), (198, 83))
    c.line("m3", (189, 77), (207, 77))
    c.fill("l1", [(188, 78), (190, 78), (190, 82), (188, 82)])
    c.fill("l1", [(207, 78), (209, 78), (209, 82), (207, 82)])
    c.dots("l3", (188, 79), (208, 79))
    rows(c, "m1", (84, 187, 209), (85, 187, 209))
    c.fill("ink", [(189, 86), (193, 86), (193, 90), (189, 90)])
    c.fill("ink", [(204, 86), (208, 86), (208, 90), (204, 90)])
    rows(c, "ink", (89, 186, 208), (90, 189, 206))


def blue_car(c):
    """The saloon at the right, cut by the edge of the windscreen."""
    c.fill("ink", [(200, 97), (228, 109), (256, 111), (256, 106), (214, 94)])
    # Side: bonnet, screen, roof, boot.
    c.fill("u3", [(203, 85), (208, 81), (226, 80), (230, 84), (230, 103), (226, 104), (204, 96)])
    c.fill("u2", [(203, 91), (230, 95), (230, 103), (226, 104), (204, 96)])
    c.line("u5", (204, 84), (209, 81), (227, 83))
    c.line("u4", (204, 86), (229, 87))
    c.fill("ink", [(208, 82), (214, 71), (227, 69), (232, 83)])
    c.fill("k5", [(211, 81), (215, 73), (218, 72.6), (218, 82)])
    c.fill("k7", [(212, 81), (215, 76), (218, 75), (218, 79)])
    c.fill("k3", [(220, 82), (220, 72.4), (224, 72), (228, 82)])
    c.fill("k5", [(220, 82), (220, 77), (225, 76), (227, 82)])
    # Wheels.
    for x, y, rx, ry in ((210, 95, 3.4, 6), (224, 100, 4.4, 8.4)):
        c.fill("black", oval(x, y, rx, ry))
        c.fill("m1", oval(x + .4, y, rx - 1, ry - 1.6))
        c.fill("m4", oval(x + .6, y, rx - 2, ry - 4))
    # Roof and back.
    c.fill("u3", [(214, 71), (228, 68), (256, 67.6), (256, 71), (229, 71.4)])
    c.line("u5", (215, 70), (228, 68), (256, 67))
    c.fill("u3", [(227, 69), (232, 69), (234, 83), (256, 83), (256, 104), (230, 104), (228, 86)])
    c.fill("ink", [(231, 71), (256, 70), (256, 82), (234, 82)])
    c.fill("k2", [(233, 72), (256, 71), (256, 81), (235, 81)])
    c.fill("k3", [(243, 71), (256, 71), (256, 76), (249, 81), (240, 81)])
    c.fill("ink", curve((250, 81), (249, 76), (252, 73), (256, 73)) + [(256, 81)])
    # The boot lid takes light from the sky on its flat top.
    c.fill("u4", [(231, 83), (256, 83), (256, 85), (232, 85)])
    c.line("u5", (233, 83), (256, 83))
    c.fill("u2", [(230, 94), (256, 94), (256, 104), (230, 104)])
    c.line("u1", (241, 86), (241, 96))
    c.fill("ink", [(230, 87), (241, 87), (241, 95), (230, 95)])
    c.fill("l1", [(231, 88), (240, 88), (240, 94), (231, 94)])
    c.fill("l2", [(231, 88), (237, 88), (237, 92), (231, 92)])
    c.fill("l3", [(232, 89), (235, 89), (235, 91), (232, 91)])
    c.fill("o2", [(238, 88), (240, 88), (240, 94), (238, 94)])
    # Bumper.
    c.fill("ink", [(228, 96), (256, 96), (256, 102), (229, 102)])
    c.fill("m4", [(229, 97), (256, 97), (256, 100), (229, 100)])
    c.line("m7", (230, 97), (256, 97))
    c.line("m2", (230, 100), (256, 100))
    c.fill("ink", [(230, 104), (238, 104), (238, 111), (231, 111)])
    rows(c, "r2", (112, 228, 246), (114, 230, 250), (110, 240, 250))
    rows(c, "l1", (113, 231, 240), (111, 232, 238))


def family_car(c):
    """The car ahead: luggage on the roof and children at the back window."""
    c.fill("ink", [(118, 108), (124, 116), (174, 116), (181, 107), (174, 100), (124, 100)])
    # Tyres.
    for x in (125, 163):
        c.fill("black", [(x, 100), (x + 9, 100), (x + 9, 113), (x + 7, 115), (x + 1, 115), (x, 113)])
        rows(c, "m1", (107, x + 1, x + 7), (109, x + 1, x + 7), (111, x + 1, x + 7))
    # Body.
    c.fill("b4", curve((130, 69), (138, 67.6), (150, 67), (160, 67.6), (167, 69)) +
           curve((167, 69), (171, 77), (174, 84)) + curve((174, 84), (176, 90), (175, 104)) +
           curve((122, 104), (121, 90), (123, 84)) + curve((123, 84), (126, 77), (130, 69)))
    c.fill("b5", [(131, 68.4), (166, 68.4), (167, 70), (130, 70)])
    c.line("b5", (170, 74), (174, 83))
    # Rear window.
    c.fill("ink", [(132, 71), (165, 71), (170, 84), (127, 84)])
    glass = c.region([(133, 72), (164, 72), (168.6, 83), (128.4, 83)])
    c.paint(glass, "k2")
    c.within(glass)
    c.fill("k5", [(136, 72), (162, 72), (164, 76), (134, 76)])
    c.fill("k7", [(140, 73), (160, 73), (161, 75), (139, 75)])
    c.fill("m1", [(128, 79), (170, 79), (170, 84), (128, 84)])
    # Parents, seen as dark heads against the light of the windscreen.
    c.fill("ink", curve((133, 84), (134, 77), (137, 74), (141, 74), (143, 77), (144, 84)))
    c.fill("ink", curve((154, 84), (155, 77), (157, 74.4), (161, 74.4), (163, 77), (165, 84)))
    c.within(None)
    kid = {"H": "b2", "h": "b1", "f": "f4", "F": "f3", "g": "f2", "e": "ink", "c": "r4", "C": "r2",
           "y": "o2", "w": "m7", "u": "u4"}
    stamp(c, 145, 75, kid,
          "..yyyy...",
          ".yyyyyy..",
          ".yffffy..",
          ".fefFeF..",
          ".ffffFg..",
          "..fgFg...",
          ".uuFguu..",
          "uuuuuuuu.")
    stamp(c, 134, 77, kid,
          "..HHHH.....",
          ".HHHHHh.ff.",
          ".HffffF.fF.",
          ".fefFeg.Ff.",
          ".ffffFg.cC.",
          "..Fggg.ccC.")
    c.line("m4", (128, 83), (169, 83))
    # The tailgate: a lit shelf, a flat panel, the turn-under.
    c.fill("b5", [(123, 85), (174, 85), (175, 87), (122, 87)])
    c.fill("b3", [(122, 95), (176, 95), (175, 104), (122, 104)])
    c.fill("b2", [(122, 101), (176, 101), (175, 105), (123, 105)])
    c.line("b2", (134, 87), (134, 96))
    c.line("b2", (163, 87), (163, 96))
    # Our own headlamps on the panel.
    c.fill("b5", curve((137, 95), (140, 90), (149, 88), (158, 90), (161, 95)))
    # Lamp clusters, brake lamps on.
    for x, m in ((123, 0), (164, 1)):
        c.fill("ink", [(x, 87), (x + 11, 87), (x + 11, 97), (x, 97)])
        c.fill("l1", [(x + 1, 88), (x + 10, 88), (x + 10, 93), (x + 1, 93)])
        c.fill("l2", [(x + 2, 88), (x + 9, 88), (x + 9, 92), (x + 2, 92)])
        c.fill("l3", [(x + 3, 89), (x + 8, 89), (x + 8, 91), (x + 3, 91)])
        rows(c, "l4", (89, x + 4, x + 6))
        rows(c, "o2", (94, x + 1, x + 6 - m), (95, x + 1, x + 6 - m))
        rows(c, "m5", (94, x + 7, x + 9), (95, x + 7, x + 9))
    # Yellow plate, chrome bumper.
    c.fill("ink", [(140, 90), (158, 90), (158, 96), (140, 96)])
    c.fill("l4", [(141, 91), (157, 91), (157, 95), (141, 95)])
    for x in (142, 144, 147, 149, 151, 154):
        c.line("ink", (x, 92), (x, 93))
    c.fill("ink", [(120, 97), (178, 97), (178, 103), (120, 103)])
    c.fill("m4", [(121, 98), (177, 98), (177, 101), (121, 101)])
    c.line("m7", (122, 98), (176, 98))
    c.line("m2", (121, 101), (176, 101))
    rows(c, "l2", (99, 125, 131), (99, 167, 173))
    for x in (136, 160):
        c.fill("m1", [(x, 97), (x + 3, 97), (x + 3, 103), (x, 103)])
    # Exhaust and its breath in the cold air.
    c.fill("m3", [(140, 105), (144, 105), (144, 108), (140, 108)])
    c.fill("m3", curve((133, 111), (137, 108), (142, 107), (146, 109), (152, 110), (148, 113),
                       (140, 114), closed=True))
    c.fill("m4", curve((137, 111), (142, 108.6), (146, 111), (141, 112.6), closed=True))
    # Red in the wet under the lamps.
    rows(c, "r2", (112, 111, 122), (115, 112, 134), (112, 176, 186), (115, 164, 184))
    rows(c, "l1", (113, 113, 121), (113, 177, 184), (116, 116, 130), (116, 167, 180))


def luggage(c):
    # Roof rack.
    c.line("m1", (132, 67), (166, 67))
    c.line("m5", (131, 65), (167, 65))
    for x in (133, 144, 155, 165):
        c.line("m2", (x, 65), (x, 68))
    # A brown case, a rolled tent and a trunk under a strap.
    c.fill("b1", [(134, 55), (149, 55), (149, 65), (134, 65)])
    c.fill("b2", [(135, 56), (148, 56), (148, 64), (135, 64)])
    rows(c, "b4", (55, 135, 147))
    rows(c, "b3", (56, 135, 147))
    c.line("b1", (138, 56), (138, 64))
    c.line("b1", (145, 56), (145, 64))
    c.dots("o2", (138, 60), (145, 60))
    rows(c, "b1", (60, 140, 143))
    c.fill("r1", [(150, 60), (152, 58), (159, 58), (160, 60), (160, 65), (150, 65)])
    c.fill("r3", [(150, 60), (152, 58), (159, 58), (160, 60), (160, 62), (150, 62)])
    rows(c, "r5", (58, 152, 158))
    rows(c, "ink", (62, 150, 159))
    c.line("ink", (153, 57), (154, 56), (157, 56), (158, 57))
    c.fill("u2", [(160, 58), (167, 58), (167, 65), (160, 65)])
    rows(c, "u4", (58, 160, 166))
    c.line("u3", (166, 58), (166, 64))
    rows(c, "m5", (61, 162, 164))


def bonnet(c):
    """Our own red bonnet under the windscreen."""
    edge = curve((42, 122), (50, 114), (74, 110), (120, 107.6), (170, 107.6), (194, 109.4),
                 (206, 112), (244, 124))
    c.fill("ink", [(x, y - 1) for x, y in edge])
    a = c.region(edge)
    c.paint(a, "r3")
    c.within(a)
    c.fill("r4", curve((50, 122), (66, 113), (100, 110), (150, 109), (190, 110.4), (212, 116),
                       (232, 123)))
    c.fill("r2", [(42, 122), (52, 114), (58, 113), (50, 122)])
    c.line("r6", *curve((74, 111), (120, 108.6), (170, 108.6), (190, 109.8)))
    c.line("r5", *curve((60, 113), (90, 110.4), (110, 109.6)))
    c.line("r5", *curve((190, 110), (204, 112.4), (220, 118)))
    # The pressing: two creases that run away to the eye point.
    c.line("r2", (100, 122), (117, 110))
    c.line("r5", (101, 122), (118, 110))
    c.line("r2", (190, 122), (178, 110))
    c.line("r5", (189, 122), (177, 110))
    # Sky in the wet paint.
    c.fill("r5", curve((122, 114), (136, 111.6), (160, 111.4), (174, 113), (168, 114.6),
                       (150, 114), (134, 116), closed=True))
    rows(c, "r6", (112, 137, 158), (113, 134, 146))
    c.fill("r3", [(118, 118), (150, 116.4), (180, 118), (184, 121), (116, 121)])
    c.within(None)


def dashboard(c):
    # The padded top, with the sky on its front roll.
    c.fill("ink", [(0, 121), (90, 119), (186, 119), (256, 122), (256, 192), (0, 192)])
    c.fill("m2", [(0, 123), (90, 121), (186, 121), (186, 128), (0, 128)])
    c.line("k2", (0, 127), (186, 127))
    c.line("k3", (30, 127), (143, 127))
    # Demister slots.
    for x in (22, 56, 90):
        c.fill("ink", [(x, 123.6), (x + 22, 123.2), (x + 24, 125), (x - 1, 125.4)])
    # The passenger's side: one flat dark panel.
    c.fill("m1", [(0, 130), (143, 130), (143, 192), (0, 192)])
    # The middle: radio, heater, ashtray.
    c.fill("m1", [(146, 130), (192, 130), (192, 192), (146, 192)])
    c.line("m2", (146, 130), (188, 130))
    radio(c)
    # Heater slides, red and blue ends.
    for y, x in ((155, 158), (160, 170)):
        c.fill("ink", [(150, y), (184, y), (184, y + 2), (150, y + 2)])
        rows(c, "m2", (y + 2, 150, 183))
        c.fill("m3", [(x, y - 1), (x + 4, y - 1), (x + 4, y + 3), (x, y + 3)])
        rows(c, "m5", (y - 1, x, x + 3))
        rows(c, "u4", (y, 150, 151))
        rows(c, "r4", (y, 182, 183))
    c.fill("ink", [(150, 167), (180, 167), (180, 178), (150, 178)])
    c.fill("m2", [(151, 168), (179, 168), (179, 177), (151, 177)])
    c.fill("m1", [(151, 170), (179, 170), (179, 177), (151, 177)])
    rows(c, "m4", (169, 161, 168))


def radio(c):
    """The car radio: the only warm thing in the car."""
    c.fill("ink", [(147, 133), (189, 133), (189, 151), (147, 151)])
    c.fill("m2", [(148, 134), (188, 134), (188, 150), (148, 150)])
    rows(c, "m4", (134, 148, 187))
    c.fill("ink", [(155, 136), (181, 136), (181, 143), (155, 143)])
    c.fill("g2", [(156, 137), (180, 137), (180, 142), (156, 142)])
    rows(c, "g3", (137, 158, 177), (141, 156, 179), (138, 162, 173))
    for x in (158, 161, 164, 167, 170, 173, 176):
        c.dot(x, 139, "g1")
        c.dot(x, 141, "g1")
    for x in (160, 165, 172, 177):
        c.dot(x, 139, "l4")
    c.line("l2", (168, 137), (168, 141))
    c.dot(168, 137, "l3")
    # Five push buttons.
    for x in (156, 161, 166, 171, 176):
        c.fill("m5", [(x, 145), (x + 4, 145), (x + 4, 148), (x, 148)])
        rows(c, "m3", (147, x, x + 3))
        rows(c, "ink", (148, x, x + 3))
    # Two turned knobs.
    for x in (151.5, 184.5):
        c.fill("ink", oval(x, 141.5, 3.4, 4))
        c.fill("m3", oval(x, 141, 2.8, 3.2))
        c.fill("m5", oval(x - .4, 140.4, 1.8, 2))
        c.dot(x, 138, "m7")
    # Green light spilt on the ledge below.
    rows(c, "g1", (151, 154, 182), (152, 158, 178))


def instruments(c):
    # The hood, and two dials seen through the wheel.
    c.fill("m1", curve((186, 146), (190, 132), (200, 127), (226, 125), (258, 127)) +
           [(258, 192), (186, 192)])
    c.line("k3", *curve((192, 131), (201, 127), (226, 125), (258, 127)))
    c.line("k2", *curve((190, 134), (200, 129), (226, 127), (258, 129)))
    c.fill("ink", curve((190, 192), (193, 139), (202, 132), (226, 130.6), (258, 132)) + [(258, 192)])
    for x, y, r, a in ((211, 158, 12, 222), (240, 158, 12, 205)):
        c.fill("m3", oval(x, y, r, r))
        c.fill("m1", oval(x, y, r - 1, r - 1))
        for k in range(9):
            q = oval(x, y, r - 2.6, r - 2.6, 0, 225 - k * 33.75, 225 - k * 33.75, 1)[0]
            c.dot(q[0], q[1], "g3" if k % 2 == 0 else "g2")
        c.line("l2", (x, y), oval(x, y, r - 4, r - 4, 0, a, a, 1)[0])
        c.dots("m5", (x, y), (x - 1, y))


def wheel(c):
    """The steering wheel, with the driver's left hand at ten o'clock."""
    cx, cy = 226, 185
    rim = c.region(oval(cx, cy, 44, 45)) & ~c.region(oval(cx, cy, 37, 38))
    # Spokes and the pad.
    c.fill("ink", [(188, 183), (214, 176), (238, 176), (256, 181), (256, 192), (189, 192)])
    c.fill("m2", [(189, 184), (214, 178), (238, 178), (256, 183), (256, 192), (190, 192)])
    c.fill("m1", [(190, 187), (212, 182), (240, 182), (256, 186), (256, 192), (190, 192)])
    c.line("m3", (190, 184), (214, 178), (238, 178), (256, 183))
    c.paint(rim, "ink")
    c.within(rim)
    c.fill("m1", oval(cx + .6, cy - .6, 43, 44))
    c.paint(c.region(oval(cx, cy + 1, 38.6, 40)), "ink")
    # The top of the rim takes the light of the windscreen.
    c.line("m3", *oval(cx, cy, 42, 43, 0, 40, 135, 26))
    c.line("k5", *oval(cx, cy, 42, 43, 0, 62, 112, 16))
    c.line("g1", *oval(cx, cy, 42, 43, 0, 150, 178, 10))
    c.within(None)


def hand(c):
    # Sleeve: heavy blue cotton, folds gathered at the elbow, buttoned cuff.
    c.fill("ink", [(160, 192), (172, 178), (183, 165), (199, 174), (197, 184), (194, 192)])
    c.fill("u2", [(162, 192), (173, 179), (184, 167), (197, 175), (195, 184), (192, 192)])
    c.fill("u3", [(163, 192), (174, 179), (184, 168), (189, 171), (180, 183), (175, 192)])
    c.fill("u4", [(170, 185), (178, 176), (185, 168), (187, 170), (179, 180), (172, 188)])
    c.fill("u1", [(176, 192), (184, 181), (187, 181), (182, 187), (180, 192)])
    c.fill("u1", [(188, 192), (191, 183), (195, 180), (193, 187), (192, 192)])
    c.fill("u3", [(187, 180), (192, 175), (196, 176), (190, 182)])
    c.line("u5", (184, 167), (190, 170))
    # The hand holds the rim: four fingers go over its outer edge, the thumb lies along it.
    c.fill("ink", [(182, 168), (180, 162), (181, 156), (185, 150), (190, 146), (196, 145),
                   (200, 148), (206, 150), (209, 153), (207, 156), (202, 158), (200, 166), (197, 175)])
    c.fill("f3", [(184, 167), (183, 160), (187, 153), (192, 149), (197, 149), (200, 154),
                  (200, 160), (198, 166), (195, 173)])
    for x, y in ((184, 162), (185.6, 157), (189, 152), (194, 148.6)):
        c.fill("f1", oval(x + .6, y + .8, 3.2, 3))
        c.fill("f3", oval(x + .4, y, 2.8, 2.6))
        c.fill("f4", oval(x, y - .6, 1.6, 1.4))
    c.fill("f3", [(187, 160), (190, 155), (195, 151), (199, 154), (198, 164), (194, 170), (187, 166)])
    c.fill("f4", [(189, 160), (192, 156), (195, 154), (196, 157), (193, 163), (190, 164)])
    c.fill("f2", [(190, 171), (195, 166), (198, 158), (200, 157), (199, 166), (195, 174)])
    c.fill("f3", [(197, 151), (200, 150), (206, 151), (208, 153), (206, 155), (200, 157)])
    c.line("f4", (200, 151), (206, 152))
    c.dots("b5", (206, 152), (207, 153))
    c.line("f1", (200, 157), (206, 155))


def mirror(c):
    """The mirror shows the driver: cap, tired eyes, and lamps behind him."""
    c.fill("ink", [(152, 0), (159, 0), (160, 4), (151, 4)])
    c.fill("ink", curve((126, 6), (130, 2.6), (156, 2), (182, 2.6), (186, 6), (185, 17), (181, 21),
                        (156, 21.6), (131, 21), (127, 17), closed=True))
    glass = c.region(curve((128, 6), (131, 4), (156, 3.6), (181, 4), (184, 6), (183, 16.6), (180, 19),
                           (156, 19.8), (132, 19), (129, 16.6), closed=True))
    c.paint(glass, "m1")
    c.within(glass)
    # The back window with the queue behind.
    c.fill("k2", [(128, 8), (147, 7), (147, 15), (128, 16)])
    c.fill("k3", [(128, 8), (147, 7), (147, 10), (128, 11)])
    for x in (132, 140):
        c.dots("l4", (x, 13), (x + 1, 13))
        c.dots("l3", (x, 14), (x + 1, 14))
    c.fill("ink", [(146, 3), (149, 3), (149, 20), (146, 20)])
    # Face.
    c.fill("f2", [(150, 9), (180, 9), (178, 20), (152, 20)])
    c.fill("f3", [(152, 9), (173, 9), (172, 20), (154, 20)])
    c.fill("f4", [(162, 13), (166, 13), (167, 20), (161, 20)])
    c.fill("f1", [(174, 9), (181, 9), (180, 20), (176, 20)])
    # Cap: the peak throws a shadow on the brow.
    c.fill("m2", [(148, 3), (182, 3), (182, 8), (148, 8)])
    c.fill("m3", [(150, 3), (174, 3), (172, 6), (150, 6)])
    c.fill("ink", [(148, 8), (182, 7), (181, 10), (149, 10)])
    rows(c, "f1", (10, 151, 177))
    eye = {"b": "b1", "l": "f1", "w": "m7", "p": "ink", "u": "u4", "s": "f2", "f": "f4"}
    stamp(c, 153, 11, eye,
          ".bbbbbb",
          "llllll.",
          "lwupwl.",
          ".sssss.",
          "..fff..")
    stamp(c, 167, 11, eye,
          "bbbbbb..",
          ".llllll.",
          ".lwupwl.",
          "..sssss.",
          "...fff..")
    c.line("f2", (166, 15), (167, 19))
    c.within(None)
    c.line("k3", (133, 3), (180, 3))


def frame(c):
    # The headlining, and the pillar at the driver's side.
    rows(c, "ink", (0, 0, 255), (1, 0, 255))
    c.fill("ink", [(240, 0), (256, 0), (256, 30)])
    c.fill("m1", [(245, 0), (256, 0), (256, 20)])


def draw():
    c = Canvas(PALETTE)
    sky(c)
    hills(c)
    pylons(c)
    far_road(c)
    far_queue(c)
    near_road(c)
    verge(c)
    lorry(c)
    van(c)
    blue_car(c)
    family_car(c)
    luggage(c)
    bonnet(c)
    dashboard(c)
    instruments(c)
    wheel(c)
    hand(c)
    mirror(c)
    frame(c)
    return c


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, PREVIEW)
    print(*check(OUT))
