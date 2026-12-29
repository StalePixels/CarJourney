"""Draws the jail scene: the driver at the bars of a cell, one shaft of light.

The view is from the passage outside, at the height of the driver's chest. The
light comes from a high window in the left wall. It crosses the driver's face
and chest, and lands on the back wall on the right.

Run it from any folder. It writes art/scenes/jail.png and a x4 preview.
"""
from pathlib import Path

from pencil import Canvas, check, oval
from pencil_ends import form, path, rows, settle, stroke

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "scenes" / "jail.png"
PREVIEW = TOP / "build" / "art" / "jail-x4.png"

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0),
    # Air and wall in the shaft of light.
    "a1": (2, 3, 3), "a2": (3, 3, 3), "a3": (4, 4, 3), "a4": (1, 2, 1), "a5": (2, 3, 2),
    # Plaster, from deep shade to full light.
    "p1": (1, 1, 2), "p2": (1, 2, 2), "p3": (2, 2, 3), "p4": (3, 3, 3),
    "p5": (4, 4, 3), "p6": (6, 5, 3), "p7": (7, 6, 4), "p8": (7, 7, 5),
    # Green gloss paint on the lower wall.
    "g1": (0, 1, 1), "g2": (0, 2, 2), "g3": (1, 3, 2), "g4": (2, 3, 2),
    "g5": (4, 4, 2), "g6": (5, 5, 3),
    # Skin.
    "f0": (1, 0, 1), "f1": (2, 0, 1), "f2": (3, 1, 1), "f3": (4, 2, 1),
    "f4": (5, 3, 2), "f5": (6, 4, 2), "f6": (7, 5, 3), "f7": (7, 6, 4),
    "m1": (4, 2, 2), "m2": (5, 3, 2),
    # Dark blue cloth.
    "j1": (0, 0, 2), "j2": (0, 1, 3), "j3": (1, 2, 4), "j4": (2, 3, 5),
    "j5": (4, 4, 5), "j6": (6, 5, 4),
    # Brown tweed.
    "h1": (2, 1, 1), "h2": (3, 2, 2), "h3": (4, 3, 2), "h4": (5, 4, 3),
    "h5": (6, 5, 3),
    # Steel.
    "b1": (1, 1, 1), "b2": (2, 2, 2), "b3": (3, 3, 4), "b4": (4, 5, 5),
    "b5": (6, 6, 5), "b6": (7, 7, 6),
    # Shirt.
    "s1": (2, 2, 4), "s2": (4, 4, 5), "s3": (6, 6, 6), "s4": (7, 7, 7),
}

BARS = (28, 94, 160, 226)
CORE = [(74, 18), (240, 74), (240, 118), (186, 130), (70, 57)]
BEAM = [(74, 10), (240, 64), (240, 128), (186, 142), (46, 56)]


def brickwork(c, area, body, joint, lit, shift=0):
    """Painted brick on the back wall: joints, and a few worn upper edges."""
    c.paint(area, body)
    c.within(area)
    for n, y in enumerate(range(0, 192, 8)):
        c.line(joint, (0, y), (256, y))
        for i, x in enumerate(range(52 + (n % 2) * 10, 256, 20)):
            c.line(joint, (x, y), (x, y + 7))
            if (i * 5 + n * 3 + shift) % 7 == 0:
                c.line(lit, (x + 2, y + 1), (x + 13, y + 1))
                c.line(lit, (x + 2, y + 2), (x + 5, y + 2))
            elif (i * 3 + n * 5 + shift) % 8 == 1:
                c.line(lit, (x + 8, y + 1), (x + 18, y + 1))
    c.within(None)


def cell(c):
    upper = c.region([(84, 0), (256, 0), (256, 96), (84, 96)])
    lower = c.region([(84, 96), (256, 96), (256, 192), (84, 192)])
    beam = c.region(BEAM)
    core = c.region(CORE)
    brickwork(c, upper, "p2", "p1", "p3")
    brickwork(c, lower, "g1", "ink", "g2", 3)
    brickwork(c, upper & beam, "p3", "p1", "a2")
    brickwork(c, lower & beam, "g2", "g1", "g3", 3)
    brickwork(c, upper & core, "a2", "p3", "a3")
    brickwork(c, lower & core, "a5", "g2", "p4", 3)
    # The line between the two paints.
    c.fill("ink", [(84, 95), (256, 95), (256, 98), (84, 98)])
    # Where the shaft lands: four panes, cut by the bars of the window.
    panes = [[(x, 60 + (x - 178) * .28), (x + 13, 60 + (x - 165) * .28),
              (x + 13, 112 + (x - 165) * .28), (x, 112 + (x - 178) * .28)]
             for x in (180, 197, 214, 231)]
    pool = c.region(*panes)
    brickwork(c, upper & pool, "p7", "p6", "p8")
    brickwork(c, lower & pool, "g5", "g4", "g6", 3)
    c.within(pool)
    c.fill("g3", [(52, 95), (256, 95), (256, 98), (52, 98)])
    c.within(None)

    # The left wall runs away from us to the corner at x = 84.
    c.fill("p1", [(0, 0), (84, 0), (84, 96), (0, 88)])
    c.fill("g1", [(0, 88), (84, 96), (84, 192), (0, 192)])
    c.fill("ink", [(0, 87), (84, 95), (84, 98), (0, 91)])
    for k in range(-1, 14):
        y0, y1 = 91 + (k - 6) * 15, 96 + (k - 6) * 8
        c.line("ink", (0, y0), (84, y1))
        for x in ((14, 40, 60, 76) if k % 2 else (0, 28, 51, 68)):
            t = x / 84
            c.line("ink", (x, y0 + (y1 - y0) * t),
                   (x, y0 + 15 + (y1 + 8 - y0 - 15) * t))
    c.line("p2", (84, 0), (84, 94))


def window(c):
    # The shaft leaves the window across the side wall.
    c.fill("p3", [(70, 10), (84, 14), (84, 72), (70, 64), (50, 54)])
    c.fill("a2", [(74, 18), (84, 21), (84, 64), (70, 57)])
    form(c, "ink", [(38, 0), (76, 9), (76, 58), (38, 50)])
    # Sky, brightest low down where the sun is.
    c.fill("s3", [(41, 3), (68, 9), (68, 51), (41, 46)])
    c.fill("s4", [(41, 18), (68, 23), (68, 51), (41, 46)])
    # The deep reveal: the far side and the sill take the light.
    c.fill("p6", [(68, 9), (75, 10), (75, 57), (68, 51)])
    c.fill("p8", [(68, 9), (70, 9), (70, 53), (68, 51)])
    c.fill("p5", [(41, 46), (68, 51), (75, 57), (38, 50)])
    c.fill("p7", [(41, 46), (68, 51), (70, 53), (42, 48)])
    for x in (46, 53, 60):
        y = 4 + (x - 41) * .22
        c.fill("ink", [(x, y), (x + 3, y + 1), (x + 3, y + 45), (x, y + 44)])
        c.line("p5", (x + 2, y + 2), (x + 2, y + 43))
    c.fill("ink", [(41, 26), (68, 31), (68, 33), (41, 28)])


def tally(c):
    """Days, scratched on the plaster in groups of five."""
    for x, y, n in ((174, 18, 4), (186, 19, 4), (198, 18, 4), (210, 19, 2),
                    (175, 32, 4), (187, 32, 4)):
        for i in range(n):
            c.line("p4", (x + i * 2, y + i % 2), (x + i * 2, y + 6))
        if n == 4:
            c.line("p5", (x - 2, y + 5), (x + 8, y + 1))


def bunk(c):
    c.fill("ink", [(176, 158), (256, 158), (256, 192), (176, 192)])
    # Mattress and grey blanket, with two dark stripes in the weave.
    form(c, "p3", [(180, 143), (256, 143), (256, 163), (180, 163)],
         ("a2", [(180, 143), (256, 143), (256, 147), (180, 147)]),
         ("p1", [(180, 160), (256, 160), (256, 164), (180, 164)]),
         ("h1", [(233, 143), (237, 143), (238, 164), (234, 164)]),
         ("h1", [(240, 143), (242, 143), (243, 164), (241, 164)]))
    stroke(c, "p1", (221, 149), (224, 154), (223, 160))
    # Pillow, still in the edge of the light.
    form(c, "p5", path((205, 143, 0), (207, 134), (214, 129), (225, 131), (236, 129),
                       (244, 133), (246, 143, 0)),
         ("p7", path((208, 135), (214, 129), (225, 131), (236, 129), (242, 132), (232, 134),
                     (222, 135), (214, 134))),
         ("p4", path((206, 140), (218, 141), (232, 139), (246, 137), (247, 144), (205, 144))))
    stroke(c, "p4", (224, 132), (226, 136), (224, 139))
    # Iron frame and leg.
    c.fill("b2", [(176, 163), (256, 163), (256, 166), (176, 166)])
    c.line("b3", (176, 163), (256, 163))
    c.fill("b2", [(246, 166), (249, 166), (249, 181), (246, 181)])


def torso(c):
    # The jacket: one outline for the shoulders and chest.
    coat = path((132, 100), (118, 109), (100, 114), (88, 124), (80, 142), (70, 166),
                (60, 192, 0), (226, 192, 0), (220, 168), (210, 142), (201, 124),
                (184, 115), (170, 108), (164, 98))
    form(c, "j2", coat,
         # Light on the near shoulder and the front of the chest.
         ("j3", path((126, 104), (118, 109), (100, 113), (87, 124), (79, 142), (70, 168),
                     (78, 170), (90, 150), (98, 134), (112, 128), (124, 134), (134, 150),
                     (140, 160), (138, 132), (130, 110))),
         ("j4", path((118, 108), (100, 114), (88, 125), (82, 140), (86, 144), (94, 130),
                     (106, 121), (122, 119), (128, 126), (128, 112))),
         ("j5", path((112, 110), (100, 114), (91, 121), (90, 126), (98, 121), (110, 116))),
         ("j3", path((166, 114), (180, 117), (190, 122), (184, 126), (172, 124), (162, 128))),
         ("j1", path((188, 118), (202, 126), (212, 146), (226, 192, 0), (190, 192, 0),
                     (198, 160), (194, 136))),
         ("j1", path((108, 134), (118, 146), (122, 166), (116, 192, 0), (100, 192, 0),
                     (108, 164))))
    # Folds that hang from the shoulders and pull to the buttons.
    c.fill("j1", path((124, 132), (130, 144), (138, 154), (144, 156), (134, 146)))
    c.fill("j4", path((126, 128), (133, 140), (141, 150), (142, 146), (135, 134)))
    c.fill("j1", path((180, 128), (174, 142), (158, 154), (150, 156), (166, 144)))
    c.fill("j3", path((184, 128), (180, 142), (168, 152), (160, 156), (172, 142)))
    c.fill("j1", path((126, 162), (136, 168), (144, 168), (136, 172)))
    c.fill("j3", path((124, 158), (134, 163), (143, 164), (134, 166)))
    # The front edge, with its stitching and buttons.
    c.fill("j1", [(147, 142), (150, 142), (152, 192), (148, 192)])
    c.line("j4", (146, 144), (147, 192))
    for y in (158, 180):
        c.fill("ink", [(140, y), (144, y), (144, y + 4), (140, y + 4)])
        c.line("j5", (140, y), (142, y))
    # Shirt in the opening.
    form(c, "s2", [(126, 104), (166, 104), (158, 126), (148, 146), (138, 136), (130, 120)],
         ("s3", [(126, 104), (138, 112), (147, 134), (146, 144), (130, 122)]),
         ("s1", [(156, 108), (168, 100), (152, 142), (148, 146), (151, 126)]))


def head(c):
    # Neck: the light stops at the shadow of the jaw.
    form(c, "f2", path((132, 86), (131, 100), (136, 112), (146, 120), (156, 114), (163, 102),
                       (163, 76)),
         ("f5", path((131, 99), (134, 110), (145, 119), (148, 111), (142, 103), (136, 99))),
         ("f4", path((142, 102), (149, 111), (147, 119), (151, 117), (152, 108), (146, 100))),
         ("f1", path((150, 98), (160, 84), (166, 76), (166, 104), (156, 116), (154, 106))))
    # The cord of the neck.
    stroke(c, "f3", (158, 88), (154, 101), (150, 114))
    # Hair at the back, under the cap.
    form(c, "h1", path((146, 52), (163, 50), (163, 64), (160, 74), (153, 77), (146, 66)))
    # Face, turned to the light.
    face = path((113, 48), (109, 53), (109, 57), (112, 61), (110, 65), (110, 72), (112, 79),
                (111, 83), (112, 87), (113, 92), (117, 98), (125, 100), (134, 96), (145, 88),
                (150, 80), (152, 68), (152, 50), (134, 42))
    area = form(c, "f5", face,
                # Shadow side: temple, hollow of the cheek, jaw.
                ("f4", path((140, 48), (142, 60), (139, 67), (138, 74), (132, 81), (131, 88),
                            (124, 100), (152, 96), (158, 50))),
                ("f3", path((146, 48), (146, 66), (143, 74), (137, 82), (135, 90), (126, 98),
                            (128, 102), (156, 96), (158, 48))),
                # The plane of the cheekbone, and the chin.
                ("f6", path((122, 69), (131, 67), (139, 64), (138, 69), (133, 74), (127, 80),
                            (123, 78))),
                ("f7", path((123, 70), (131, 68), (136, 67), (133, 71), (127, 75), (124, 74))),
                ("f6", path((114, 92), (118, 91), (123, 93), (122, 97), (117, 97))),
                ("f7", path((115, 92), (118, 92), (120, 94), (117, 95))),
                # Shadow of the peak across the brow.
                ("f3", path((108, 46), (108, 58), (116, 57), (124, 58), (136, 60), (146, 60),
                            (150, 44))))
    c.within(area)
    # Eye sockets.
    c.fill("f3", path((120, 57), (128, 57), (138, 59), (139, 63), (133, 66), (126, 66),
                      (121, 63)))
    c.fill("f3", path((109, 57), (115, 57), (116, 63), (112, 65)))
    # A day's beard on the lip, chin and jaw.
    c.fill("h4", path((112, 80), (118, 79), (124, 81), (126, 85), (120, 83), (112, 83)))
    c.fill("h4", path((123, 90), (129, 87), (135, 84), (133, 90), (127, 97), (124, 99), (124, 94)))
    c.fill("h2", path((149, 74), (146, 82), (138, 90), (130, 95), (126, 99), (130, 100),
                      (146, 92), (153, 80)))
    # The edge of the jaw against the neck.
    stroke(c, "f1", (127, 100), (134, 97), (145, 89), (150, 81))
    c.within(None)
    # Nose.
    form(c, "f6", path((117, 56), (114, 62), (110, 69), (107, 73), (108, 76), (112, 78),
                       (119, 77), (121, 74), (119, 66), (121, 57)),
         ("f7", path((115, 61), (110, 69), (108, 73), (111, 74), (114, 68), (117, 61))),
         ("f4", path((120, 57), (118, 66), (118, 71), (122, 77), (123, 60))),
         ("f3", [(108, 76), (113, 76), (120, 77), (119, 79), (111, 79)]))
    c.line("f1", (113, 77), (115, 77))
    stroke(c, "f3", (118, 72), (120, 74), (119, 76))
    # Ear: rim, hollow and lobe.
    form(c, "f4", path((149, 60), (153, 57), (157, 60), (157, 67), (153, 76), (149, 74)),
         ("f2", path((151, 61), (154, 61), (155, 66), (152, 71), (150, 68))),
         ("f5", [(149, 59), (155, 57), (155, 60), (149, 61)]))
    c.line("f3", (152, 63), (153, 67))
    c.line("f1", (150, 66), (150, 69))
    c.line("f5", (150, 72), (152, 74))
    # The side-whisker in front of it.
    form(c, "h1", [(143, 54), (149, 54), (149, 70), (147, 72), (145, 66)],
         ("h2", [(143, 54), (145, 54), (147, 68), (145, 66)]))
    mouth_and_eyes(c)
    cap(c)


def mouth_and_eyes(c):
    key = {"0": "f0", "1": "f1", "2": "f2", "3": "f3", "4": "f4", "5": "f5", "6": "f6",
           "w": "s2", "W": "s3", "L": "s4", "h": "h1", "m": "m1", "M": "m2", "k": "ink"}
    # Near eye, from the brow (y = 54) to the fold below it (y = 67).
    rows(c, 119, 54, key,
         "      hhhhhhh     ",
         "   hhhhhhhhhhhh   ",
         "  hhhh      hhhh  ",
         "  h            hh ",
         "      44444       ",
         "    44111111      ",
         "   4110000000114  ",
         "   000kk00www001  ",
         "    WLkk0wwww20   ",
         "    WW000www22    ",
         "    3444443333    ",
         "     3333333      ",
         "       4444       ")
    # Far eye.
    rows(c, 108, 55, key,
         "  hhhhh ",
         " hhhhhhh",
         "        ",
         "        ",
         "   444  ",
         "  00000 ",
         "  LkkW3 ",
         "  Wk0W3 ",
         "   333  ")
    # The mouth is shut, with its corner down.
    rows(c, 110, 82, key,
         "   mm mmmm      ",
         " mmmmmmmmmmm    ",
         " 111111111111   ",
         "  MMMMMMMM  11  ",
         "   MMMMMM    34 ",
         "    33333       ",
         "     333        ")
    # The fold from the nose to the mouth, and one under the eye.
    stroke(c, "f3", (122, 77), (126, 81), (127, 85))
    stroke(c, "f3", (138, 62), (140, 64))


def cap(c):
    form(c, "h2", path((107, 45), (112, 35), (126, 26), (144, 24), (158, 30), (165, 42),
                       (165, 52), (160, 57), (152, 54), (136, 48), (118, 48)),
         ("h3", path((107, 45), (112, 35), (126, 26), (142, 24), (152, 27), (146, 36),
                     (134, 43), (112, 46))),
         ("h4", path((108, 43), (112, 36), (126, 27), (142, 25), (136, 32), (126, 39),
                     (114, 43))),
         ("h5", path((113, 37), (120, 32), (130, 27), (136, 27), (128, 33), (118, 38))),
         ("h1", path((146, 49), (156, 45), (166, 38), (166, 58), (152, 56))),
         ("h1", path((112, 45), (124, 42), (138, 43), (150, 42), (142, 46), (130, 47))))
    # Seams of the crown, and its soft fold over the peak.
    stroke(c, "h2", (139, 25), (131, 32), (125, 41))
    stroke(c, "h1", (146, 25), (154, 34), (156, 44))
    stroke(c, "h3", (112, 41), (119, 41), (125, 39))
    form(c, "h1", path((101, 53), (107, 44), (120, 41), (140, 46), (146, 51), (130, 50),
                       (114, 54)),
         ("h3", path((103, 51), (108, 45), (120, 42), (138, 46), (124, 48), (110, 51))),
         ("h5", path((104, 49), (109, 45), (119, 43), (126, 44), (116, 46), (108, 49))))


def fist(c, x, y, way):
    """Four fingers round a bar, seen from the front and a little from above.

    x is the bar's left edge, y the top finger's top. way is 1 when the
    knuckles are on the left of the bar and -1 when they are on the right.
    """
    key = {str(n): "f%d" % n for n in range(8)}
    c.fill("ink", [(x + 1, y - 2), (x + 7, y - 2), (x + 7, y + 31), (x + 1, y + 30)])
    left = x - 8 if way == 1 else x - 9
    c.fill("f2", [(left + 3, y + 3), (left + 21, y + 3), (left + 21, y + 26), (left + 3, y + 26)])
    # Each finger: place of its left end, columns left out of its middle, and
    # the rows left out of it.
    if way == 1:
        fingers = ((1, 3, ()), (-1, 0, ()), (0, 1, ()), (2, 4, (2,)))
    else:
        fingers = ((2, 2, ()), (0, 0, ()), (1, 1, ()), (4, 4, (2,)))
    top = y
    for dx, short, gone in fingers:
        lines = [t[:11] + t[11 + short:] for i, t in enumerate(FINGER) if i not in gone]
        n = len(lines[0])
        if way == -1:
            # The joint shows at the other end.
            lines = [t.replace("4745", "7745").replace("7476", "7766").replace("6456", "6666")
                     .replace("5445", "5555") for t in lines]
        for j, text in enumerate(lines):
            for i, ch in enumerate(text):
                if ch != " ":
                    dip = 0 if i < 4 or i >= n - 4 else 1
                    c.dot(left + dx + i, top + j + dip, key[ch])
        if way == -1:
            c.line("f2", (left + dx + n - 7, top + 2), (left + dx + n - 7, top + 4))
            c.line("f4", (left + dx + n - 6, top + 2), (left + dx + n - 6, top + 4))
        top += len(lines)


def front(c, x):
    """One bar of the door, brightest where the shaft of light passes."""
    c.fill("b2", [(x, 0), (x + 8, 0), (x + 8, 192), (x, 192)])
    c.line("ink", (x, 0), (x, 192))
    c.fill("b3", [(x + 1, 0), (x + 4, 0), (x + 4, 192), (x + 1, 192)])
    c.fill("b4", [(x + 1, 12), (x + 3, 6), (x + 3, 170), (x + 1, 164)])
    lo = 14 + (x - 28) * .3
    c.fill("b5", [(x + 1, lo), (x + 3, lo - 6), (x + 3, lo + 78), (x + 1, lo + 70)])
    c.line("b6", (x + 2, lo + 8), (x + 2, lo + 56))
    c.line("b1", (x + 6, 0), (x + 6, 192))
    c.line("ink", (x + 7, 0), (x + 7, 192))


def arms(c):
    # The arm on the left: the forearm comes up at us to the hand.
    form(c, "j3", path((88, 164, 0), (100, 167), (114, 164, 0), (116, 176), (110, 192, 0),
                       (68, 192, 0), (78, 178)),
         ("j4", path((88, 164), (94, 167), (90, 178), (80, 192), (70, 192), (78, 178))),
         ("j2", path((106, 164), (116, 162), (118, 192), (98, 192), (106, 178))),
         ("j1", path((112, 168), (118, 166), (118, 192), (106, 192))))
    stroke(c, "ink", (87, 165), (78, 178), (67, 192))
    stroke(c, "ink", (115, 166), (116, 176), (111, 192))
    stroke(c, "j1", (90, 176), (98, 181), (108, 180))
    stroke(c, "j1", (82, 186), (90, 188), (96, 187))
    # Cuff.
    form(c, "j3", path((86, 160), (100, 164), (115, 160), (116, 167), (101, 171), (87, 168)),
         ("j4", path((86, 160), (98, 164), (98, 170), (87, 168))),
         ("j2", path((106, 160), (116, 159), (117, 170), (106, 171))))
    stroke(c, "ink", (87, 169), (101, 172), (116, 168))
    stroke(c, "j1", (86, 160), (100, 164), (115, 160))
    # The arm on the right, mostly in his own shade.
    form(c, "j2", path((152, 154, 0), (164, 157), (178, 152, 0), (192, 166), (204, 192, 0),
                       (164, 192, 0), (156, 174)),
         ("j3", path((152, 154), (160, 157), (164, 172), (172, 192), (164, 192), (156, 174))),
         ("j1", path((172, 154), (180, 152), (194, 168), (206, 192), (188, 192), (182, 172))))
    stroke(c, "ink", (178, 154), (192, 167), (204, 192))
    stroke(c, "ink", (152, 156), (156, 174), (164, 192))
    stroke(c, "j1", (160, 168), (168, 172), (180, 168))
    stroke(c, "j1", (166, 182), (176, 184), (186, 180))
    form(c, "j2", path((150, 148), (164, 152), (179, 147), (181, 154), (165, 159), (151, 156)),
         ("j3", path((150, 148), (160, 151), (160, 158), (151, 156))),
         ("j1", path((172, 148), (180, 146), (182, 155), (171, 159))))
    stroke(c, "ink", (151, 157), (165, 160), (181, 155))


def collar(c):
    # The seam of the sleeve, and the pull of the raised arm.
    stroke(c, "j1", (96, 116), (92, 126), (93, 138), (89, 152))
    c.fill("j2", path((92, 142, 0), (86, 150), (77, 155, 0), (76, 160, 0), (87, 156)))
    c.fill("j2", path((90, 154, 0), (83, 163), (71, 169, 0), (69, 175, 0), (83, 170)))
    c.fill("j4", path((84, 146, 0), (80, 150), (78, 154, 0), (83, 151)))
    stroke(c, "ink", (196, 122), (199, 134), (197, 146), (199, 156))
    c.fill("j2", path((204, 142, 0), (209, 150), (217, 156, 0), (219, 162, 0), (208, 158)))
    c.fill("j2", path((202, 158, 0), (210, 168), (222, 174, 0), (223, 180, 0), (208, 174)))
    # Jacket collar: the side in the light.
    form(c, "j3", path((128, 101, 0), (121, 107), (117, 115, 0), (123, 126), (133, 138, 0),
                       (139, 127, 0), (131, 113)),
         ("j4", path((128, 101), (120, 108), (117, 115), (123, 126), (132, 136), (134, 132),
                     (127, 120), (127, 108))),
         ("j5", path((126, 103), (120, 109), (118, 115), (121, 120), (124, 116), (124, 108))))
    stroke(c, "j1", (117, 116), (123, 127), (133, 139), (140, 128))
    # The side in shade.
    form(c, "j2", path((164, 97, 0), (172, 106), (176, 114, 0), (170, 126), (158, 140, 0),
                       (154, 128, 0), (162, 112)),
         ("j3", path((165, 100), (171, 107), (174, 114), (168, 122), (166, 110))),
         ("j1", [(162, 112), (154, 128), (158, 140), (162, 126)]))
    stroke(c, "ink", (177, 115), (170, 127), (158, 141), (153, 129))
    # Shirt collar points.
    form(c, "s4", [(130, 101), (134, 104), (144, 119), (139, 127), (131, 114)],
         ("s3", [(135, 106), (144, 119), (139, 127), (137, 118)]))
    form(c, "s2", [(164, 98), (165, 104), (158, 122), (152, 128), (147, 120), (156, 114)],
         ("s1", [(160, 110), (166, 98), (166, 106), (158, 124), (152, 128)]))
    c.line("s1", (147, 121), (152, 128), (158, 123))
    c.line("s2", (140, 128), (144, 121))


def sleeve(c, outline, light, dark):
    form(c, "j2", outline, *[("j3", m) for m in light], *[("j1", m) for m in dark])


def rail(c):
    """The flat cross-bar of the door, with the rivets that hold the bars."""
    c.fill("b2", [(0, 180), (256, 180), (256, 192), (0, 192)])
    c.line("b4", (0, 181), (256, 181))
    c.line("b3", (0, 182), (256, 182))
    c.line("ink", (0, 180), (256, 180))
    for x in BARS:
        c.fill("b1", oval(x + 4.5, 187.5, 3, 3))
        c.fill("b3", oval(x + 4, 187, 2.4, 2.4))
        c.dots("b5", (x + 3, 185), (x + 2, 186), (x + 3, 186))


def heel(c, x, y, way):
    """The palm and wrist behind the bar. x, y and way are as for fist()."""
    mid = x + 4

    def at(*pts):
        return [(mid + (px - 4) * way, y + py, *r) for px, py, *r in pts]

    form(c, "f3", path(*at((-8, 4), (4, 0), (12, 4), (16, 18), (14, 30), (13, 40), (-4, 40),
                           (-5, 32), (-9, 22))),
         ("f4", [(mid - 14, y + 22), (mid - 7, y + 22), (mid - 5, y + 40), (mid - 14, y + 40)]),
         ("f2", [(mid + 4, y + 20), (mid + 20, y + 20), (mid + 20, y + 42), (mid + 4, y + 42)]),
         ("f2", [(mid - 20, y + 24), (mid + 20, y + 24), (mid + 20, y + 28), (mid - 20, y + 27)]),
         ("f1", [(mid + 9, y + 24), (mid + 20, y + 24), (mid + 20, y + 42), (mid + 9, y + 42)]))
    # Thumb, laid along the far side of the bar.
    form(c, "f5", path(*at((6, 6), (8, -1), (12, -5), (16, -6), (18.5, -3), (17, 2), (12, 8))),
         ("f6", path(*at((8, 1), (12, -4), (16, -5), (15, -2), (11, 2)))),
         ("f3", path(*at((9, 6), (15, 2), (19, -2), (20, 8), (9, 10)))))
    c.dots("f7", *at((14, -4), (15, -4)))


FINGER = ("  677777666655554444333  ",
          " 67777476666555544443332 ",
          " 66666456666555544443332 ",
          " 56666456555554444333322 ",
          " 45555445555544443333221 ",
          "  344444444443333332221  ",
          "  1111111111111111111111 ")


def moustache(c):
    """Full and dark, uncombed: loose ends hang over the lip."""
    rows(c, 109, 79, {"h": "h1", "H": "h2"},
         "    hhhhhhhh       ",
         "   hhHHhHHHHhh     ",
         "  hhHHhhhhhHHHhh   ",
         "  hHHhhhHHhhhHHhh  ",
         "  hHhhhhhHHhhhhHhh ",
         "  hhhhhhhhhhhhhHhh ",
         "  h hh hhh hhhhhhh ",
         "     h    h h hhhh ",
         "              h hh ")


def draw():
    c = Canvas(PALETTE)
    cell(c)
    window(c)
    tally(c)
    bunk(c)
    torso(c)
    head(c)
    collar(c)
    hands = ((94, 134, 1), (160, 122, -1))
    for hand in hands:
        heel(c, *hand)
    arms(c)
    for x in BARS:
        front(c, x)
    for hand in hands:
        fist(c, *hand)
    rail(c)
    settle(c, keep=[(108, 54, 140, 90), (172, 16, 220, 40)])
    moustache(c)
    return c


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, PREVIEW)
    print(*check(OUT))
