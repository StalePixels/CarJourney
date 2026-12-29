"""Draws the collection: the driver carries a crate from a dock into a van.

The view is from inside the dark warehouse, low, towards the open door. The
morning sun comes from outside, on the right. The horizon is y = 104 and the
lines of the floor, the crates and the van run to VP.

Run it from any folder. It writes art/scenes/collected.png and a x4 preview.
"""
from pathlib import Path

from pencil import Canvas, check, curve, oval, toward
from pencil_day import cells, form, limb

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "scenes" / "collected.png"
PREVIEW = TOP / "build" / "art" / "collected-x4.png"

VP = (196, 104)

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0),
    # The dark of the warehouse.
    "d1": (1, 0, 2), "d2": (1, 1, 2), "d3": (2, 1, 3), "d4": (2, 2, 3),
    "d5": (3, 2, 3), "d6": (4, 3, 4), "d7": (5, 4, 4),
    # Morning sky and sunlight.
    "s1": (7, 7, 5), "s2": (7, 6, 3), "s3": (7, 5, 2), "s4": (6, 4, 2),
    "s5": (5, 3, 2), "s6": (4, 2, 2), "s7": (7, 7, 7),
    # Yellow van, from deep shade to full sun.
    "q0": (2, 1, 0), "q1": (3, 2, 0), "q2": (4, 3, 0), "q3": (5, 4, 0),
    "q4": (6, 5, 1), "q5": (7, 6, 1), "q6": (7, 7, 3),
    # Its lining, and white paint in the shade.
    "l1": (2, 1, 1), "l2": (3, 2, 2), "l3": (4, 3, 2), "l4": (5, 4, 3),
    "l5": (6, 5, 4), "l6": (4, 4, 5),
    # Crate wood.
    "w0": (1, 0, 1), "w1": (2, 0, 1), "w2": (3, 1, 1), "w3": (4, 2, 1),
    "w4": (5, 3, 1), "w5": (6, 4, 2), "w6": (7, 6, 4),
    # Skin.
    "k1": (3, 1, 1), "k2": (4, 2, 2), "k3": (5, 3, 2), "k4": (6, 4, 3),
    "k5": (7, 5, 4), "k6": (7, 6, 5),
    # The driver's jacket.
    "n0": (0, 0, 2), "n1": (1, 1, 3), "n2": (1, 2, 4), "n3": (2, 3, 5),
    "n4": (4, 4, 5), "n5": (6, 5, 4),
    # Tweed and trousers.
    "t1": (1, 1, 1), "t2": (2, 1, 1), "t3": (3, 2, 1), "t4": (4, 3, 2),
    "t5": (5, 4, 2), "t6": (6, 5, 3),
    # Fire buckets.
    "r1": (2, 0, 1), "r2": (4, 0, 1), "r3": (6, 1, 1), "r4": (7, 3, 2),
}


def outside(c):
    c.fill("s2", [(148, 0), (256, 0), (256, 170), (148, 170)])
    c.fill("s1", curve((148, 56), (170, 42), (200, 32), (232, 29), (258, 26)) + [(258, 170), (148, 170)])
    c.fill("s3", curve((148, 14), (170, 12), (190, 8), (214, 8), (236, 4), (258, 5)) + [(258, -2), (148, -2)])
    c.fill("s1", curve((176, 21), (192, 17), (204, 19), (196, 22), (184, 23), closed=True))
    # A shed across the yard, thin against the light.
    c.fill("s3", [(148, 98), (156, 92), (166, 97), (166, 142), (148, 142)])
    c.fill("s4", [(148, 104), (166, 104), (166, 142), (148, 142)])
    c.fill("s5", [(153, 116), (160, 116), (160, 142), (153, 142)])
    c.fill("s2", [(148, 142), (170, 142), (170, 170), (148, 170)])
    # A dock crane.
    for pts in ([(228, 36), (229, 18), (238, 18), (239, 36)], [(229, 27), (238, 27)],
                [(229, 27), (238, 18)], [(230, 36), (238, 27)]):
        c.line("s4", *pts)
    c.fill("s5", [(227, 11), (240, 11), (240, 19), (227, 19)])
    c.fill("s4", [(229, 13), (233, 13), (233, 16), (229, 16)])
    c.line("s5", (227, 12), (208, 2), (204, 0))
    c.line("s5", (227, 16), (206, 4))
    c.line("s4", (234, 11), (234, 6), (212, 4))
    c.line("s5", (240, 14), (248, 14))
    c.fill("s5", [(245, 13), (250, 13), (250, 18), (245, 18)])
    c.line("s4", (208, 3), (208, 24))
    c.dots("s5", (207, 25), (208, 25), (209, 26), (208, 27))


def wall(c):
    c.fill("d2", [(0, 0), (150, 0), (150, 192), (0, 192)])
    # Under the plain part: brick, only here and there clear in the gloom.
    for row, xs in ((0, (52, 68, 84, 124)), (1, (60, 76, 132)), (2, (68, 84, 100, 124)), (3, (76, 132)),
                    (4, (68, 84)), (5, (76, 132)), (6, (84, 124)), (7, (76, 132)), (8, (68, 84, 124)),
                    (9, (76, 132)), (10, (84, 124)), (11, (132,))):
        y = 67 + row * 8
        for x in xs:
            col = "d4" if x > 110 else "d3"
            c.fill(col, [(x, y), (x + 14, y), (x + 14, y + 6), (x, y + 6)])
            if x > 110:
                c.line("d5", (x, y), (x + 13, y))
    # The end of the wall: brick in the sun.
    c.fill("s6", [(145, 0), (151, 0), (151, 168), (145, 168)])
    c.fill("s4", [(148, 0), (151, 0), (151, 168), (148, 168)])
    c.line("s2", (150, 0), (150, 166))
    for y in range(3, 166, 8):
        c.line("d5", (145, y), (147, y))
        c.line("s5", (148, y), (149, y))


def buckets(c):
    """Fire buckets of sand on their hooks."""
    for x, y in ((62, 82), (80, 82)):
        c.line("d6", (x + 1, y), (x + 6, y - 7), (x + 11, y))
        c.dot(x + 6, y - 8, "d6")
        form(c, "r2", [(x, y), (x + 13, y), (x + 11, y + 13), (x + 2, y + 13)],
             ("r1", [(x, y), (x + 5, y), (x + 5, y + 13), (x + 2, y + 13)]),
             ("r3", [(x + 9, y), (x + 13, y), (x + 11, y + 13), (x + 8, y + 13)]),
             ("r4", [(x + 11, y + 1), (x + 10, y + 11)], "line"))
        c.line("r3", (x, y), (x + 12, y))


def floor(c):
    area = [(0, 166), (256, 166), (256, 192), (0, 192)]
    c.fill("d3", area)
    c.fill("d4", [(96, 166), (150, 166), (60, 192), (0, 192), (0, 186)])
    c.line("d1", (0, 166), (145, 166))
    # Joints in the concrete.
    c.within(c.region(area))
    for x in (-60, 60, 130, 300):
        c.line("d1", (x, 192), toward((x, 192), VP, 196 + (x - 196) * .7))
    c.line("d1", (0, 175), (256, 175))
    # The steel edge of the dock, with its warning stripes.
    c.fill("d1", [(150, 172), (258, 172), (258, 180), (146, 180)])
    c.fill("d5", [(150, 170), (258, 170), (258, 173), (149, 173)])
    c.line("d6", (150, 170), (256, 170))
    for x in range(140, 262, 14):
        c.fill("q2", [(x + 6, 173), (x + 13, 173), (x + 6, 180), (x - 1, 180)])
    c.line("ink", (146, 180), (256, 180))
    # The shaft of light through the gap beside the van.
    c.fill("s5", [(147, 166), (168, 166), (142, 192), (24, 192)])
    c.fill("s4", [(150, 166), (165, 166), (128, 192), (38, 192)])
    c.fill("s3", [(151, 166), (163, 166), (118, 192), (52, 192)])
    c.fill("s2", [(152, 166), (161, 166), (134, 178), (118, 178)])
    c.within(None)


def cast(c):
    """The driver's shadow, thrown back into the warehouse."""
    c.fill("d3", curve((132, 184), (116, 183), (100, 186), (84, 194)) + [(112, 194), (124, 188)])
    c.fill("d3", curve((102, 183), (88, 184), (70, 188), (56, 194)) + [(80, 194), (94, 187)])


def van(c):
    """The open back of the large van, tight against the dock."""
    # Rear frame in the shade, with a hard rim of sun.
    form(c, "q2", [(163, 42), (165, 37), (169, 34), (258, 34), (258, 170), (163, 170)],
         ("q3", [(163, 34), (258, 34), (258, 38), (169, 38), (166, 44), (166, 170), (163, 170)]),
         ("q1", [(169, 42), (258, 42), (258, 46), (173, 46), (173, 170), (169, 170)]))
    c.line("q6", (165, 37), (169, 34), (255, 34))
    c.line("q6", (163, 42), (163, 168))
    c.line("q5", (164, 40), (164, 168))
    c.line("q5", (170, 35), (255, 35))
    # The white band goes round the corner of the body.
    c.fill("l6", [(165, 108), (171, 108), (171, 122), (165, 122)])
    c.line("s7", (163, 108), (163, 121))
    c.line("s1", (164, 108), (164, 121))
    # Hinges and marker lamps.
    for y in (54, 92, 146):
        c.fill("q0", [(165, y), (170, y), (170, y + 5), (165, y + 5)])
        c.line("q4", (165, y), (169, y))
    for x in (186, 214, 242):
        c.fill("r2", [(x, 38), (x + 6, 38), (x + 6, 41), (x, 41)])
        c.line("r4", (x + 1, 38), (x + 3, 38))
    # Inside: a clear roof lets the sun in on the plywood.
    hole = [(171, 44), (258, 44), (258, 168), (171, 168)]
    c.within(c.region(hole))
    c.fill("l2", hole)
    c.fill("l5", [(171, 44), (290, 44), (238, 77), (185, 77)])
    c.fill("s2", [(178, 44), (258, 44), (258, 62), (234, 74), (190, 74)])
    c.fill("s1", [(196, 44), (246, 44), (226, 73), (196, 73)])
    for y, x0, x1 in ((49, 173, 258), (56, 176, 258), (62, 178, 258), (67, 181, 255), (71, 182, 248), (74, 184, 243)):
        c.line("l4", (x0, y), (x1, y))
    # Far end and the wall on the right.
    c.fill("l3", [(185, 77), (238, 77), (238, 133), (185, 133)])
    c.fill("l4", [(238, 77), (258, 64), (258, 147), (238, 133)])
    c.fill("l5", [(238, 77), (258, 64), (258, 78), (238, 87)])
    c.line("l2", (238, 77), (238, 133))
    c.line("l3", (247, 71), (247, 138))
    c.line("l3", (238, 104), (258, 104))
    c.line("l2", (238, 105), (258, 105))
    # The wall on the left, away from the light.
    c.fill("l1", [(171, 44), (185, 77), (185, 133), (171, 168)])
    c.fill("l2", [(171, 44), (185, 77), (185, 92), (171, 74)])
    c.line("l3", (171, 104), (184, 104))
    c.line("l2", (178, 62), (178, 150))
    # Floor.
    c.fill("l3", [(171, 168), (185, 133), (238, 133), (290, 168)])
    c.fill("l4", [(184, 168), (194, 133), (232, 133), (270, 168)])
    c.fill("l5", [(196, 168), (202, 142), (230, 142), (246, 168)])
    for x in (178, 188, 208, 222, 240, 262):
        c.line("l3", (x, 168), toward((x, 168), VP, 196 + (x - 196) * .46))
    c.within(None)


def crate(c, x, y, w, h, deep, front, side):
    """A slatted crate: its front, and its right end towards VP.

    deep is how far the end runs to VP, from 0 to 1. front and side are each
    (gap, dark, wood, light).
    """
    def back(px, py):
        return toward((px, py), VP, px + (VP[0] - px) * deep)

    gap, dark, wood, light = side
    r = x + w
    end = [(r, y), back(r, y), back(r, y + h), (r, y + h)]
    keep = c.clip
    c.within(c.region(end) if keep is None else c.region(end) & keep)
    c.fill(dark, end)
    n = 3
    each = h / n
    for i in range(n):
        t, b = y + i * each, y + (i + 1) * each - 1
        c.fill(wood, [(r, t), back(r, t), back(r, b), (r, b)])
        c.line(light, (r, t), back(r, t))
        c.line(gap, (r, b), back(r, b))
    c.within(keep)
    gap, dark, wood, light = front
    c.fill(wood, [(x, y), (r, y), (r, y + h), (x, y + h)])
    for i in range(n):
        t, b = y + i * each, y + (i + 1) * each - 1
        c.line(light, (x, t), (r - 1, t))
        c.line(dark, (x, b - 1), (r - 1, b - 1))
        c.line(gap, (x, b), (r - 1, b))
    # Corner posts, nailed.
    for px in (x, r - 4):
        c.fill(wood, [(px, y), (px + 4, y), (px + 4, y + h), (px, y + h)])
        c.line(light, (px + 3, y), (px + 3, y + h - 1))
        c.line(dark, (px, y), (px, y + h - 1))
        for i in range(n):
            c.dot(px + 1, y + i * each + 3, gap)
    c.line(gap, (x, y + h - 1), (r - 1, y + h - 1))


DIM = ("w0", "w1", "w2", "w3")
SUN = ("w1", "w3", "w5", "w6")
MID = ("w1", "w2", "w3", "w4")


def stacks(c):
    c.fill("ink", [(0, 176), (46, 172), (60, 176), (30, 184), (0, 186)])
    c.fill("ink", [(48, 164), (90, 164), (98, 168), (80, 172), (48, 172)])
    for y in (112, 138):
        crate(c, 52, y, 30, 25, .13, DIM, SUN)
    for y in (82, 113, 144):
        crate(c, -10, y, 38, 31, .15, DIM, SUN)
    # The pallet.
    c.fill("w2", [(0, 176), (28, 176), (28, 181), (0, 181)])
    c.fill("w5", [(28, 176), (52, 171), (52, 174), (28, 181)])
    c.fill("ink", [(4, 178), (22, 178), (22, 181), (4, 181)])


def load(c):
    """What is in the van already."""
    c.fill("l1", [(187, 134), (236, 134), (232, 138), (184, 138)])
    crate(c, 188, 112, 23, 21, .06, MID, SUN)
    crate(c, 212, 112, 23, 21, .06, MID, SUN)
    crate(c, 196, 91, 23, 20, .06, MID, SUN)
    c.fill("l1", [(224, 158), (256, 158), (256, 163), (218, 163)])
    crate(c, 225, 127, 40, 32, .06, MID, SUN)


def carried(c):
    # Apples, heaped over the edge.
    for x, y in ((133, 97), (140, 96), (147, 97), (154, 96), (161, 97), (137, 94), (151, 93), (158, 94), (144, 93)):
        form(c, "r2", oval(x, y, 4, 4, steps=16),
             ("r3", oval(x + 1, y - .5, 3, 3, steps=16)),
             ("r4", oval(x + 1.8, y - 1.6, 1.4, 1.2, steps=12)))
    crate(c, 128, 98, 39, 27, .1, MID, SUN)
    c.line("w6", (129, 98), (166, 98))


def driver_body(c):
    # Rear leg, pushing off.
    form(c, "t2", curve((95, 130), (93, 142), (93, 153), (88, 164), (83, 173), (91, 178), (99, 168), (107, 155), (113, 140), (114, 130), steps=5, closed=True),
         ("t1", curve((94, 128), (92, 142), (92, 154), (82, 174), (88, 176), (96, 160), (98, 142), closed=True)),
         ("t3", [(104, 146), (110, 140), (106, 156), (98, 169), (93, 175), (100, 160)]),
         ("t1", [(96, 150), (106, 152), (98, 156)]),
         ("t1", [(88, 164), (97, 170), (88, 169)]))
    form(c, "ink", curve((82, 172), (91, 176), (94, 180), (101, 182), (103, 185), (100, 186.6), (93, 185), (86, 180), (81, 177), steps=4, closed=True),
         ("t2", [(86, 175), (92, 178), (99, 182), (98, 184), (90, 180)]),
         ("t4", [(92, 177), (95, 180), (100, 182)], "line"))
    form(c, "t1", [(84, 169), (97, 169), (94, 177), (90, 178), (82, 174)],
         ("t2", [(89, 171), (99, 168), (94, 178), (90, 178)]),
         ("t3", [(94, 170), (98, 168), (94, 177), (92, 177)]))
    # Front leg, taking the weight.
    form(c, "t3", curve((99, 128), (102, 142), (110, 152), (113, 164), (113, 178), (126, 178), (127, 164), (129, 152), (125, 138), (121, 128), steps=5, closed=True),
         ("t2", curve((98, 128), (101, 143), (109, 153), (112, 178), (117, 178), (117, 160), (112, 146), (108, 130), closed=True)),
         ("t4", curve((117, 128), (122, 142), (125, 154), (123, 178), (128, 178), (131, 152), (123, 128), closed=True)),
         ("t5", curve((122, 134), (127, 146), (127.6, 156), (125, 168), (125, 178), (129, 178), (131, 150), closed=True)),
         ("t2", [(110, 151), (124, 154), (116, 156)]),
         ("t1", [(103, 140), (116, 137), (106, 143)]),
         ("t2", [(114, 172), (125, 175), (114, 176)]))
    # The turn-up breaks over a stout shoe.
    form(c, "ink", curve((112, 181), (112, 187), (137, 187), (137.6, 184), (134, 181.4), (128, 179), steps=4, closed=True),
         ("t2", [(114, 181), (128, 179), (134, 182), (130, 184), (114, 184)]),
         ("t4", [(127, 180), (131, 181), (135, 183)], "line"),
         ("s4", [(133, 182), (136, 184)], "line"),
         ("black", [(110, 186), (140, 186), (140, 187), (110, 187)]))
    form(c, "t3", [(112, 174), (127, 174), (128, 180), (124, 182), (117, 182.6), (111.6, 181)],
         ("t2", [(111, 174), (117, 174), (117, 184), (111, 184)]),
         ("t5", [(125, 174), (129, 174), (129, 181), (125, 182)]),
         ("t2", [(114, 176), (123, 177), (118, 178)]))
    # Far arm, seen over the crate.
    form(c, "n1", limb((121, 93, 9), (127, 100, 10), (134, 104, 9)),
         ("n4", limb((123, 89, 3), (129, 96, 3), (134, 99, 2))))
    # Jacket.
    form(c, "n1", curve((109, 83), (100, 89), (94.6, 99), (93, 112), (94, 124), (93, 134), (107, 138), (122, 135),
                        (123, 124), (125, 112), (126, 100), (124, 91), (119, 85), steps=5, closed=True),
         ("n0", curve((104, 84), (94, 96), (92, 116), (92, 136), (104, 139), (102, 124), (100, 108), closed=True)),
         ("n2", curve((118, 86), (122, 96), (121, 112), (119, 124), (118, 136), (123, 136), (127, 112), (127, 98), (123, 88), closed=True)),
         ("n4", curve((121, 87), (125, 95), (125, 104), (123, 106), (123, 96), closed=True)),
         ("n4", [(121, 124), (124, 122), (123, 135), (121, 135)]),
         ("n0", [(108, 124), (122, 122), (120, 127), (110, 129)]),
         ("n0", [(96, 126), (110, 130), (102, 131)]))
    c.line("n0", (94, 131), (108, 134), (122, 131))
    c.line("n4", (118, 134), (122, 133))


def driver_arm(c):
    # Far hand on the end of the crate.
    form(c, "k4", curve((165, 108), (169, 106), (172, 108), (172.6, 113), (171, 118), (167, 118), steps=4, closed=True),
         ("k6", [(169, 106), (174, 107), (173, 118), (171, 118)]))
    c.line("k2", (166, 111), (170, 111))
    c.line("k2", (166, 114), (170, 114))
    # Near hand, fingers up round the bottom slat.
    form(c, "k3", curve((126, 117), (131, 116), (136, 117.6), (141, 118), (142, 120.4), (141, 124.6), (137, 127), (130, 127), (126, 125), steps=4, closed=True),
         ("k4", [(128, 116), (143, 117), (143, 121), (128, 120)]),
         ("k5", [(134, 117), (142, 118), (142, 119), (134, 119)]),
         ("k2", [(126, 123), (138, 125), (138, 128), (126, 128)]))
    c.line("k1", (135, 120), (140, 121))
    c.line("k1", (134, 123), (139, 123))
    # Sleeve.
    form(c, "n1", curve((100, 93), (106, 89.6), (112, 92), (115, 99), (114, 107), (117, 112), (129, 113.6), (130, 126), (118, 127.6), (107, 126),
                        (100, 120), (97, 110), (97, 100), steps=5, closed=True),
         ("n0", curve((98, 98), (96, 112), (100, 122), (110, 128), (130, 128), (130, 123), (116, 123), (106, 119), (103, 110), (103, 98), closed=True)),
         ("n2", curve((108, 90), (113, 94), (115, 101), (112, 109), (116, 114), (130, 114), (130, 119), (116, 119), (108, 114), (108, 104), closed=True)),
         ("n3", curve((110, 91), (114, 96), (114, 103), (111, 107), (111, 98), closed=True)),
         ("n3", [(117, 112), (130, 113), (130, 116), (118, 115)]),
         ("n4", [(118, 112), (129, 113)], "line"),
         ("n4", curve((112, 92), (115, 97), (115, 103), (113, 103), (113, 97), closed=True)),
         ("n0", curve((114, 106), (111, 112), (104, 116), (110, 116), (115, 112), closed=True)),
         ("n0", [(106, 103), (113, 100), (108, 106)]))
    c.line("n0", (127, 114), (128, 126))
    c.line("n3", (129, 114), (129, 119))


# The driver's head, pixel by pixel, in the light of the door.
HEAD = ["      ddddddd         ",
        "    ddddmmmmmlm       ",
        "   dddddmmmmmlll      ",
        "  dddddddmmmmmllll    ",
        "  ddddddddmmmmmllhl   ",
        "  dddddddddmmmmmllhl  ",
        "  dddddddddddddmmmllhh",
        "  bbbeddddddddddddddd ",
        "  bbbbbbbe22334334    ",
        "  bbbb233e2334bbb     ",
        "  bbb23421333wi45     ",
        "  bbb2342133334445    ",
        "  bbb123123334433445  ",
        "   bb122123334334444  ",
        "   b1112222334ebb5    ",
        "    1112222223bbbbb   ",
        "    11112222233114    ",
        "    111112222233345   ",
        "    1111111222223445  ",
        "    111111111222234   ",
        "    1111111111122     ",
        "    1111111111        ",
        "    11111111          "]
HEAD_KEY = {"d": "t3", "m": "t4", "l": "t5", "h": "t6", "b": "t2", "e": "t3", "i": "ink", "w": "s1",
            "1": "k1", "2": "k2", "3": "k3", "4": "k4", "5": "k5"}


def driver_head(c):
    cells(c, 107, 63, HEAD, HEAD_KEY)
    # Collar and shirt.
    form(c, "n1", [(108, 82), (113, 84), (121, 91), (119, 94), (106, 88)],
         ("n3", [(116, 86), (121, 91), (120, 93)]),
         ("n0", [(107, 86), (119, 94)], "line"))
    c.fill("s4", [(119, 85), (122, 86), (123, 91), (121, 91)])


def touch_up(c):
    """Single pixels set by hand where two shapes leave a speck between them."""
    c.dots("d2", (121, 64), (126, 75))
    c.dots("ink", (52, 164), (82, 171))
    c.dots("n0", (97, 98), (92, 133))
    c.dots("n1", (118, 93), (113, 104))
    c.dots("n4", (123, 90), (124, 92))
    c.dots("r2", (132, 92))
    c.dots("r3", (162, 93))
    c.dots("s2", (163, 41))
    c.dots("s3", (144, 167), (99, 181))
    c.dots("s4", (122, 88), (123, 188))
    c.dots("t1", (90, 158))
    c.dots("t2", (121, 77), (124, 77), (92, 177))
    c.dots("t3", (100, 165), (98, 168), (96, 171))
    c.dots("w1", (201, 133), (207, 133), (216, 133), (90, 134))
    c.dots("w5", (34, 141), (30, 142), (29, 173))
    c.dots("w6", (165, 97))


def draw():
    c = Canvas(PALETTE)
    outside(c)
    wall(c)
    buckets(c)
    floor(c)
    van(c)
    load(c)
    stacks(c)
    cast(c)
    driver_body(c)
    carried(c)
    driver_arm(c)
    driver_head(c)
    touch_up(c)
    return c


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, PREVIEW)
    print(*check(OUT))
