"""Draws the hall of the hire company and its four vehicles.

It is evening. Three enamel lamps hang from a steel beam and throw warm light
down the brick wall and on a polished floor. The wall over the beam is dark,
and the program writes on it.

A vehicle is drawn in a window of 124 x 68 pixels, which has its place at
(0, 101) in the screen. The hall behind it is the same drawing in every file.
Coordinates in a vehicle's functions are those of the window. The faces of a
vehicle are measured in tenths of a metre: u goes back from the front, w goes
across from the near side, z goes up from the floor.

Run it from any folder. It writes art/hire/*.png and x4 previews.
"""
from pathlib import Path

from pencil import Canvas, check, curve, oval
from pencil_office import on, ring, ruler, stamp, streaks, stroke

TOP = Path(__file__).resolve().parents[2]
OUT = TOP / "art" / "hire"
PREVIEW = TOP / "build" / "art"

WINDOW = (0, 101, 124, 68)

PALETTE = {
    "ink": (0, 0, 1), "black": (0, 0, 0),
    # Night on the wall, and the slate of the board.
    "n1": (1, 1, 2), "n2": (1, 1, 3), "n3": (0, 1, 1),
    # Brick, from shadow to lamp light.
    "t1": (1, 0, 1), "t2": (2, 1, 2), "t3": (3, 2, 3), "t4": (4, 3, 3),
    "t5": (5, 4, 3), "t6": (6, 5, 3), "t7": (7, 6, 4),
    # Steel, chrome and white paint.
    "d1": (1, 1, 1), "d2": (2, 2, 3), "d3": (3, 3, 4), "d4": (4, 4, 5),
    "d5": (5, 5, 6), "d6": (6, 6, 7), "w": (7, 7, 7),
    # Lamp light.
    "l1": (5, 3, 1), "l2": (7, 5, 1), "l3": (7, 6, 2), "l4": (7, 7, 4),
    # Glass.
    "a1": (0, 1, 2), "a2": (1, 2, 3), "a3": (2, 4, 5), "a4": (4, 5, 6),
    "a5": (6, 7, 7),
    # Wood of the frame.
    "o1": (1, 0, 0), "o2": (2, 1, 1), "o3": (3, 2, 1), "o4": (4, 3, 2),
    "o5": (6, 4, 3),
    # Red paint.
    "r1": (2, 0, 1), "r2": (3, 0, 1), "r3": (4, 0, 1), "r4": (5, 1, 1),
    "r5": (6, 1, 1), "r6": (7, 3, 2), "r7": (7, 5, 4),
    # Dark green paint.
    "g1": (0, 1, 0), "g2": (0, 2, 1), "g3": (0, 3, 2), "g4": (1, 4, 2),
    "g5": (2, 5, 3), "g6": (4, 6, 4), "g7": (6, 7, 5),
    # Mid blue paint.
    "b1": (0, 0, 2), "b2": (0, 1, 3), "b3": (0, 1, 4), "b4": (0, 2, 5),
    "b5": (1, 3, 6), "b6": (3, 5, 7), "b7": (5, 6, 7),
    # Yellow paint.
    "y1": (2, 1, 0), "y2": (3, 2, 0), "y3": (5, 3, 0), "y4": (6, 4, 0),
    "y5": (7, 5, 0), "y6": (7, 6, 1), "y7": (7, 7, 3),
}

RED = ["ink", "r1", "r2", "r3", "r4", "r5", "r6", "r7"]
GREEN = ["ink", "g1", "g2", "g3", "g4", "g5", "g6", "g7"]
BLUE = ["ink", "b1", "b2", "b3", "b4", "b5", "b6", "b7"]
YELLOW = ["ink", "y1", "y2", "y3", "y4", "y5", "y6", "y7"]


# ---- the hall ------------------------------------------------------------

FLOOR = 41
LAMPS = (21, 62, 103)


def bricks(c, brick, joint, odd):
    """Courses of brick over the whole wall; the clip decides what shows."""
    c.fill(joint, [(0, 0), (124, 0), (124, FLOOR), (0, FLOOR)])
    for n, y in enumerate(range(2, FLOOR, 4)):
        for k in range(-1, 14):
            x = k * 10 + (5 if n % 2 else 0)
            col = odd if (k * 5 + n * 3) % 7 == 0 else brick
            c.fill(col, [(x, y), (x + 9, y), (x + 9, y + 3), (x, y + 3)])


def pool(x, w, top, foot):
    """The edge of a lamp's light on the wall."""
    return curve((x - 4, top), (x - w * .55, top + 5), (x - w * .85, top + 13), (x - w, foot)) + \
        curve((x + w, foot), (x + w * .85, top + 13), (x + w * .55, top + 5), (x + 4, top))


def hall(c):
    # Brick, step by step nearer to the lamps.
    bricks(c, "t2", "n1", "t1")
    for w, foot, cols in ((23, 44, ("t3", "t2", "t2")), (17, 38, ("t4", "t3", "t3")),
                          (11, 29, ("t5", "t4", "t4")), (6, 19, ("t6", "t5", "t5"))):
        c.within(c.region(*[pool(x, w, 7, foot) for x in LAMPS]))
        bricks(c, *cols)
        c.within(None)
    # Gloss paint on the foot of the wall, with the lamps in it.
    c.fill("n3", [(0, 28), (124, 28), (124, FLOOR), (0, FLOOR)])
    c.line("a2", (0, 28), (123, 28))
    for x in LAMPS:
        c.line("a3", (x - 9, 28), (x + 9, 28))
        for y, a, b in ((30, -5, 4), (31, -4, 5), (33, -3, 3), (35, -4, 2)):
            c.line("a1", (x + a, y), (x + b, y))
    stroke(c, "ink", [(38, 40, 0, 123)])
    c.line("d2", (0, 38), (123, 38))
    floor(c)
    beam(c)
    things(c)


def floor(c):
    c.fill("n1", [(0, FLOOR), (124, FLOOR), (124, 68), (0, 68)])
    c.within(c.region([(0, FLOOR), (124, FLOOR), (124, 68), (0, 68)]))
    # Broad light under the lamps, then the joints of the concrete.
    c.fill("d2", curve((-6, 46), (30, 44), (62, 44), (100, 44), (130, 46),
                       (130, 60), (96, 63), (62, 64), (26, 63), (-6, 60)))
    for x0, x1 in ((40, -30), (52, 26), (72, 98), (86, 160)):
        c.line("n1", (x0, FLOOR), (x1, 68))
    c.line("n1", (0, 48), (123, 48))
    c.line("n1", (0, 58), (123, 58))
    # The lamps stand in the polish as broken columns of light.
    for x in LAMPS:
        for y, a, b, col in (
                (42, -9, 8, "t3"), (43, -7, 9, "t4"), (44, -6, 5, "t5"), (45, -8, 7, "t4"),
                (46, -4, 6, "l1"), (47, -6, 4, "t5"), (49, -5, 5, "l1"), (50, -3, 4, "l2"),
                (51, -6, 3, "t4"), (52, -4, 6, "l1"), (54, -5, 4, "t4"), (56, -3, 5, "t3"),
                (60, -4, 3, "t3"), (63, -2, 4, "t2")):
            c.line(col, (x + a, y), (x + b, y))
    c.within(None)


def beam(c):
    # A rolled steel beam from wall to wall, and what hangs on it.
    stroke(c, "d1", [(0, 2, 0, 123)])
    c.line("d3", (0, 0), (123, 0))
    c.line("ink", (0, 2), (123, 2))
    for x in LAMPS:
        stamp(c, x - 8, 1, {"k": "ink", "1": "d2", "2": "d3", "3": "d5", "y": "l2",
                            "Y": "l3", "W": "w", "o": "l1"},
              "......k1112k.....",
              ".......k13k......",
              ".....kk1123kk....",
              "...kk11112233k...",
              "..k1111112222 3k..".replace(" ", ""),
              ".koooyyYYYYyyook.",
              "....yYYWWWWYYy...",
              "......lWWWWl.....".replace("l", "Y"))


def things(c):
    # Tyres in a pile, by the left wall.
    for x, y in ((0, 25), (1, 30), (-1, 35)):
        c.fill("ink", [(0, y - 1), (9 + x, y - 1), (11 + x, y + 1), (11 + x, y + 4), (9 + x, y + 5), (0, y + 5)])
        stamp(c, x - 2, y, {"3": "d3", "2": "d2", "1": "d1"},
              "33333333333.",
              "222222222221",
              "121212121212",
              "121212121211",
              "11111111111.")
    # The board with the keys, by the right wall.
    c.fill("o1", [(107, 10), (122, 10), (122, 23), (107, 23)])
    c.fill("o3", [(107, 9), (121, 9), (121, 22), (107, 22)])
    c.line("o5", (107, 9), (120, 9))
    c.line("o4", (107, 10), (107, 21))
    for x, y, tag in ((109, 11, "r5"), (113, 11, "g5"), (117, 11, "b5"),
                      (109, 16, "y5"), (117, 16, "r5")):
        c.dot(x, y, "w")
        c.line("d5", (x, y + 1), (x, y + 2))
        c.dot(x + 1, y + 2, "ink")
        c.dot(x + 1, y + 1, tag)
        c.dot(x, y + 3, "d4")


# ---- parts that every vehicle has ----------------------------------------

def tyre(c, at, u, r, back):
    """The rubber: tread on the side of the front, then the wall of the tyre."""
    c.fill("ink", ring(at, u - back, r - .15, r * .97), ring(at, u, r, r))
    c.fill("black", ring(at, u, r, r * .98))
    c.line("d2", *ring(at, u, r, r * .84, 50, 150, 12))


def arch(c, at, u, z, r, lip, foot):
    """The black hole of a wheel arch, with a lit lip at its top."""
    c.fill("black", ring(at, u, z, r, 0, 180, 20) + on(at, (u - r, foot), (u + r, foot)))
    c.line(lip, *ring(at, u, z, r + .15, 48, 150, 12))


def wheel_steel(c, at, u, r, face, dark, lit, hub, holes=8):
    """A pressed steel wheel: rim, dish, a ring of holes and a hub cap."""
    c.fill("ink", ring(at, u, r, r * .68))
    c.fill(face, ring(at, u, r, r * .62))
    c.fill(dark, ring(at, u - .12, r - .15, r * .47))
    c.line(lit, *ring(at, u, r, r * .58, 60, 170, 12))
    for k in range(holes):
        x, y = ring(at, u - .05, r - .05, r * .43, k * 360 / holes + 20, 360, 1)[0]
        c.dot(x, y, "black")
        c.dot(x, y + 1, "black")
    c.fill(hub, ring(at, u, r, r * .2))
    x, y = at(u, r)
    c.dot(x, y - 1, "w")


def pillar(c, top, foot, wide, body, lit):
    """The post beside the windscreen, with the light down its front edge."""
    (x0, y0), (x1, y1) = top, foot
    c.line("ink", (x0 + 1, y0), (x1 + 1, y1))
    c.line("ink", (x0 + 1, y0 + 1), (x1, y1))
    for k in range(wide, 0, -1):
        c.line(body, (x0 - k, y0), (x1 - k, y1))
        c.line(body, (x0 - k, y0 + 1), (x1 - k, y1 + 1))
    c.line(lit, (x0, y0), (x1, y1))


def mirror(c, x, y):
    stamp(c, x, y, {"5": "d5", "3": "d3", "2": "d2", "k": "ink"},
          ".555.k",
          "33322k",
          "3222kk",
          ".kkkk.")


def plate(c, x, y, wide, high, rise):
    """A number plate that climbs rise pixels over its width."""
    c.within(None)
    for i in range(-1, wide + 1):
        up = int(rise * i / wide + .5)
        c.line("ink", (x + i, y - 1 - up), (x + i, y + high - up))
        if 0 <= i < wide:
            c.line("w", (x + i, y - up), (x + i, y + high - 1 - up))
            if i % 2 and i < wide - 1:
                c.dot(x + i, y + high // 2 - up, "d3")


# ---- the small red hatchback ---------------------------------------------

def car(c):
    side = ruler((0, 0, 37, 10), (85.0, 62.9), (7.6, 48.6), (7.6, 21.3), (85.0, 24.0))
    nose = ruler((0, 0, 16, 10), (82.1, 62.3), (115.1, 53.9), (115.1, 22.3), (82.1, 23.9))
    bump = ruler((0, 0, 16, 10), (85.0, 62.9), (117.8, 54.3), (117.8, 22.3), (85.0, 24.0))
    car_floor(c, side, bump)
    car_side(c, side)
    c.dot(82, 65, "n1")
    car_cabin(c)
    car_bonnet(c)
    car_nose(c, nose)
    car_wheels(c, side)
    car_bumper(c, side, bump)


def car_floor(c, side, bump):
    c.fill("ink", on(side, (-.6, -.5), (20, -.7), (38, -.3), (37, 3.9), (1, 3.9)),
           on(bump, (0, 4), (16, 4), (17, 0), (12, -.6), (4, -.8), (-1, -.5)),
           on(bump, (-1.6, 4), (3, 4), (3, -.4), (-1.6, -.4)))
    # The far front wheel under the nose.
    c.fill("d1", on(bump, (12.4, 0), (14.6, 0), (14.8, 3), (12.4, 3)))
    c.line("d2", *on(bump, (12.6, .2), (12.6, 2.6)))
    # The flank again, upside down in the polish.
    streaks(c, "r1", [(57, 5, 24), (58, 3, 31), (59, 6, 29), (60, 2, 38), (61, 5, 44),
                      (62, 3, 40), (63, 7, 48), (64, 4, 52), (65, 9, 47), (66, 6, 55), (67, 12, 50)])
    streaks(c, "r2", [(58, 8, 22), (60, 6, 30), (61, 11, 26), (62, 9, 34), (64, 12, 41),
                      (65, 18, 36), (66, 15, 45)])
    streaks(c, "r4", [(60, 12, 20), (62, 15, 25), (64, 19, 30), (66, 24, 34)])
    streaks(c, "ink", [(55, 12, 27), (56, 15, 24), (59, 14, 22), (63, 16, 23)])


def car_side(c, s):
    body = on(s, (1, 3), (1, 8.8), (6, 9.3), (11.5, 9.6), (36, 9.7), (36.8, 8.6), (37, 6), (36.6, 3.2))
    c.fill("r4", body)
    c.within(c.region(body))
    # The flank turns under below its shoulder and shows the dark floor.
    c.fill("r5", on(s, (0, 7.9), (12, 8.2), (37, 8.0), (37, 10), (0, 10)))
    c.fill("r3", on(s, (0, 6), (10, 6.1), (24, 5.9), (37, 6.2), (37, 2), (0, 2)))
    c.fill("r2", on(s, (0, 4.2), (12, 4.6), (22, 4.9), (30, 4.7), (37, 5.2), (37, 2), (0, 2)))
    c.fill("r1", on(s, (0, 3.3), (37, 3.7), (37, 2), (0, 2)))
    # Shoulder, bright where a lamp stands over it.
    c.line("r6", *on(s, (1.2, 8.8), (11.5, 9.35), (36, 9.4)))
    c.line("r7", *on(s, (3, 8.9), (9, 9.25)))
    c.line("r7", *on(s, (14, 9.4), (21, 9.45)))
    c.line("r7", *on(s, (27, 9.45), (31, 9.45)))
    # Black strip.
    c.fill("ink", on(s, (3.4, 6.7), (36.6, 6.8), (36.6, 5.9), (3.4, 5.9)))
    c.line("d3", *on(s, (11, 6.65), (21.6, 6.7)))
    c.line("d2", *on(s, (24, 6.7), (28, 6.7)))
    # Door and wing gaps.
    for u in (11.8, 22.8):
        c.line("r1", *on(s, (u, 3.6), (u, 9.4)))
        c.line("r6", *on(s, (u + .55, 7.2), (u + .55, 9.0)))
    c.line("ink", *on(s, (11.8, 3.4), (22.8, 3.4)))
    # Handle.
    c.line("ink", *on(s, (19.6, 8.2), (21.8, 8.2)))
    c.line("d6", *on(s, (19.7, 8.5), (21.6, 8.5)))
    # Tail lamp round the corner.
    c.fill("r2", on(s, (35.6, 7), (37, 7), (37, 9.2), (35.6, 9.2)))
    c.fill("l1", on(s, (36, 8.4), (37, 8.4), (37, 9), (36, 9)))
    c.within(None)
    # End of the rear bumper.
    c.fill("ink", on(s, (34.4, 3.9), (37.7, 3.9), (37.7, 5.6), (34.4, 5.6)))
    c.line("d5", *on(s, (34.6, 5.3), (37.6, 5.3)))
    c.line("d3", *on(s, (34.6, 4.8), (37.6, 4.8)))


def car_cabin(c):
    cab = ruler((0, 9.4, 37, 13.6), (85.5, 26.3), (8.1, 22.9), (11.5, 11.5), (88.9, 10.0))
    glass = ruler((0, 0, 16, 10), (54.7, 24.3), (89.3, 22.8), (76.4, 11.4), (41.5, 10.8))
    shell = on(cab, (11.2, 9.3), (17.3, 13.5), (18.5, 13.8), (31, 13.8), (32.4, 13.4), (36.2, 9.3))
    c.fill("r3", shell)
    # Windscreen in its rubber.
    c.fill("ink", on(glass, (-.2, -.2), (16.2, -.2), (15.9, 10.4), (.1, 10.6)))
    inside = c.region(on(glass, (.9, .4), (15.3, .4), (15, 9.4), (1, 9.4)))
    c.within(inside)
    c.paint(inside, "a1")
    # Through it: the lit wall in the far window, seats, wheel, mirror.
    c.fill("t3", on(glass, (3, 5), (13, 5), (12.6, 8.6), (3.4, 8.6)))
    c.fill("t4", on(glass, (7.6, 5.6), (12, 5.6), (11.8, 8.2), (7.8, 8.2)))
    c.fill("ink", curve(*on(glass, (2.6, 0), (2.8, 5), (3.6, 7), (5.4, 7), (6.2, 5), (6.6, 0))))
    c.fill("ink", curve(*on(glass, (9, 0), (9.2, 5), (10, 7), (11.8, 7), (12.6, 5), (13, 0))))
    c.fill("ink", on(glass, (0, 0), (16, 0), (16, 1.6), (0, 1.8)))
    c.line("ink", *on(glass, (6.8, 8.6), (9, 8.6)))
    # The lamps and the night lie over the glass in hard slabs.
    c.fill("a2", on(glass, (0, 0), (2.6, 0), (6, 10), (2.4, 10), (0, 4)))
    c.fill("a3", on(glass, (.6, 1), (1.6, 1), (4.6, 10), (3.4, 10)))
    c.fill("a2", on(glass, (13, 0), (14.8, 0), (16, 5), (16, 10), (15.4, 10)))
    c.line("a4", *on(glass, (14.6, 3), (15.2, 7)))
    c.within(None)
    c.line("d3", *on(glass, (3, .4), (7.4, 1.5)))
    c.line("d3", *on(glass, (9, .4), (13, 1.5)))
    # Side glass.
    for frame, pane in (
            (((13.0, 9.5), (18.4, 13.2), (23.3, 13.3), (23.5, 9.5)),
             ((14.3, 9.9), (18.7, 12.8), (22.8, 12.9), (22.9, 9.9))),
            (((24.2, 9.5), (24.0, 13.3), (30.4, 13.3), (33.6, 9.5)),
             ((24.8, 9.9), (24.7, 12.9), (30.1, 12.9), (32.7, 9.9)))):
        c.fill("ink", on(cab, *frame))
        area = c.region(on(cab, *pane))
        c.paint(area, "a1")
        c.within(area)
        c.fill("t3", on(cab, (12, 10.6), (34, 10.6), (34, 12.2), (12, 12.2)))
        c.fill("t4", on(cab, (19, 10.6), (29, 10.6), (29, 11.8), (19, 11.8)))
        c.fill("ink", curve(*on(cab, (17.2, 9.4), (17.4, 11.6), (18.4, 12.3), (19.6, 11.6), (20, 9.4))))
        c.fill("ink", curve(*on(cab, (28, 9.4), (28.2, 11), (29.4, 11.4), (31, 10.8), (31.4, 9.4))))
        c.fill("a3", on(cab, (20.4, 9.4), (21.4, 9.4), (20.2, 13.4), (19.2, 13.4)))
        c.line("a5", *on(cab, (20.9, 10), (20.1, 12.8)))
        c.fill("a3", on(cab, (26.4, 9.4), (27.2, 9.4), (26.2, 13.4), (25.4, 13.4)))
        c.within(None)
    # Pillars and roof edge take the lamps.
    pillar(c, (43, 11), (57, 24), 2, "r3", "r6")
    c.line("r5", *on(cab, (23.7, 9.6), (23.6, 13.2)))
    c.fill("r4", on(cab, (31.0, 13.4), (32.4, 13.4), (36.2, 9.4), (34.2, 9.4)))
    c.line("r6", *on(cab, (32.4, 13.2), (35.6, 9.8)))
    c.line("r5", *on(cab, (17.6, 13.8), (32, 13.8)))
    c.line("r7", *on(cab, (19, 13.8), (25, 13.8)))
    c.line("r5", *on(glass, (.2, 10.4), (15.8, 10.4)))
    c.line("r7", *on(glass, (5, 10.4), (12, 10.4)))
    for w in (15.9, 16.3):
        c.line("r2", *on(glass, (w, 10), (w + .5, 0)))
    mirror(c, 50, 21)


def car_bonnet(c):
    lid = ruler((1.2, 0, 11.5, 16), (81.5, 28.8), (54.7, 24.3), (89.3, 22.8), (114.6, 26.4))
    skin = on(lid, (.8, 0), (4, -.1), (11.5, .2), (11.7, 8), (11.5, 15.8), (4, 16), (.8, 15.8), (.4, 8))
    c.fill("r4", skin)
    c.within(c.region(skin))
    c.fill("r3", on(lid, (0, 12), (12, 11.4), (12, 17), (0, 17)))
    # Two lamps in the wax.
    c.fill("r5", on(lid, (0, 1), (12, 2), (12, 8), (0, 10)))
    c.fill("r6", on(lid, (1.6, 3), (9.5, 3.4), (10, 6), (1.6, 7.6)))
    c.fill("r7", on(lid, (2.6, 4), (7, 4.2), (7, 5.4), (2.6, 6.4)))
    c.fill("r5", on(lid, (1.4, 12.4), (7, 12), (7, 13.4), (1.4, 14.4)))
    c.line("r2", *on(lid, (1, .7), (11.5, 1.1)))
    c.within(None)
    c.line("r2", *on(lid, (11.6, .6), (11.7, 15.6)))


def car_nose(c, n):
    face = on(n, (0, 3), (-.1, 8.6), (8, 8.9), (16, 8.7), (16.1, 3))
    c.fill("r3", face)
    c.within(c.region(face))
    c.fill("r2", on(n, (0, 3), (16, 3), (16, 5.8), (0, 5.8)))
    c.line("r6", *on(n, (0, 8.75), (10, 8.8)))
    c.line("r5", *on(n, (10, 8.8), (16, 8.7)))
    c.within(None)
    # Grille with its bars.
    c.fill("black", on(n, (.2, 5.9), (15.8, 5.9), (15.8, 8.3), (.2, 8.3)))
    for z in (6.4, 7.1, 7.8):
        c.line("d3", *on(n, (5, z), (11, z)))
    c.line("d5", *on(n, (5, 8.3), (11, 8.3)))
    # Square lamps in chrome.
    for w0, w1 in ((1.3, 4.6), (11.4, 14.6)):
        c.fill("d5", on(n, (w0, 5.9), (w1, 5.9), (w1, 8.35), (w0, 8.35)))
        lens = on(n, (w0 + .3, 6.15), (w1 - .3, 6.15), (w1 - .3, 8.1), (w0 + .3, 8.1))
        c.fill("a3", lens)
        c.within(c.region(lens))
        c.fill("a4", on(n, (w0, 7), (w1, 7), (w1, 9), (w0, 9)))
        c.fill("a5", on(n, (w0, 7.5), (w0 + 1.8, 7.5), (w0 + 1.8, 9), (w0, 9)))
        c.within(None)
    # Indicators.
    for w0, w1 in ((.1, 1.1), (14.8, 15.8)):
        c.fill("l1", on(n, (w0, 5.9), (w1, 5.9), (w1, 8.3), (w0, 8.3)))
        c.fill("l2", on(n, (w0, 7), (w1, 7), (w1, 8.3), (w0, 8.3)))


def car_wheels(c, s):
    for u, back in ((30.3, .9), (6.8, 1.2)):
        arch(c, s, u, 3.1, 3.55, "r5", 2.2)
        tyre(c, s, u, 3, back)
        wheel_steel(c, s, u, 3, "d4", "d3", "d6", "d5", 8 if u < 20 else 4)


def car_bumper(c, s, b):
    c.fill("r1", on(b, (0, 2.4), (15.8, 2.4), (15.8, 4.2), (0, 4.2)))
    for at, a, z in ((s, -.2, 3.6), (b, -.2, 16.2)):
        c.fill("ink", on(at, (a, 3.7), (z, 3.7), (z, 5.6), (a, 5.6)))
        c.fill("d3", on(at, (a, 3.9), (z, 3.9), (z, 5.4), (a, 5.4)))
        c.fill("d5", on(at, (a, 4.7), (z, 4.7), (z, 5.4), (a, 5.4)))
    c.line("w", *on(b, (.4, 5.1), (13, 5.1)))
    c.line("d2", *on(b, (0, 4.6), (16, 4.6)))
    c.line("w", *on(s, (.4, 5.1), (2.6, 5.1)))
    plate(c, 97, 45, 11, 3, 2)


# ---- the dark green estate car --------------------------------------------

def estate(c):
    side = ruler((0, 0, 44, 10), (91.0, 60.2), (2.8, 47.7), (2.8, 23.8), (91.0, 26.4))
    nose = ruler((0, 0, 17, 10), (88.2, 59.8), (113.7, 51.5), (113.7, 24.6), (88.2, 26.3))
    bump = ruler((0, 0, 17, 10), (91.0, 60.2), (116.1, 51.8), (116.1, 24.7), (91.0, 26.4))
    estate_floor(c, side, bump)
    estate_side(c, side)
    estate_cabin(c)
    estate_bonnet(c)
    estate_nose(c, nose)
    for u, back in ((34.5, .9), (8, 1.1)):
        arch(c, side, u, 3.2, 3.7, "g6", 2.2)
        tyre(c, side, u, 3.1, back)
        estate_wheel(c, side, u, 3.1)
    estate_bumper(c, side, bump)


def estate_floor(c, side, bump):
    c.fill("ink", on(side, (-.6, -.5), (20, -.7), (45, -.3), (44, 3.9), (1, 3.9)),
           on(bump, (0, 4), (17, 4), (18, 0), (12, -.6), (4, -.8), (-1, -.5)),
           on(bump, (-1.6, 4), (3, 4), (3, -.4), (-1.6, -.4)))
    c.fill("d1", on(bump, (13.4, 0), (15.6, 0), (15.8, 3), (13.4, 3)))
    c.line("d2", *on(bump, (13.6, .2), (13.6, 2.6)))
    streaks(c, "g1", [(55, 3, 17), (56, 0, 26), (57, 2, 33), (58, 0, 41), (59, 4, 46), (60, 1, 54),
                      (61, 6, 50), (62, 2, 55), (63, 8, 52), (64, 5, 57), (65, 14, 60), (66, 10, 56), (67, 20, 62)])
    streaks(c, "g2", [(57, 5, 24), (59, 9, 32), (60, 14, 40), (62, 10, 44), (63, 22, 50), (65, 24, 55), (67, 32, 58)])
    streaks(c, "g3", [(59, 14, 22), (62, 20, 33), (65, 32, 44)])
    streaks(c, "g4", [(62, 24, 28), (65, 36, 40)])
    streaks(c, "ink", [(54, 11, 20), (56, 9, 18), (58, 11, 16)])


def estate_side(c, s):
    body = on(s, (1, 3), (1, 9), (7, 9.5), (14, 9.8), (43.4, 9.9), (44, 8.8), (44, 6), (43.6, 3.2))
    c.fill("g3", body)
    c.within(c.region(body))
    c.fill("g4", on(s, (0, 8), (14, 8.3), (44, 8.1), (44, 10), (0, 10)))
    c.fill("g2", on(s, (0, 6.2), (12, 6.4), (30, 6.0), (44, 6.4), (44, 2), (0, 2)))
    c.fill("g1", on(s, (0, 4.1), (14, 4.6), (28, 4.9), (36, 4.7), (44, 5.2), (44, 2), (0, 2)))
    c.line("g5", *on(s, (1.2, 8.9), (14, 9.45), (43.5, 9.5)))
    c.line("g7", *on(s, (4, 9.0), (11, 9.35)))
    c.line("g7", *on(s, (16.5, 9.5), (22, 9.5)))
    c.line("g7", *on(s, (31, 9.5), (37, 9.5)))
    # A crease that runs the whole length, and a chrome strip under it.
    c.line("g5", *on(s, (3, 7.5), (22, 7.7)))
    c.line("d5", *on(s, (12.2, 5.6), (30, 5.6)))
    c.line("d3", *on(s, (3, 5.5), (4.2, 5.5)))
    c.line("d3", *on(s, (39, 5.6), (43.6, 5.6)))
    for u in (14.4, 24, 33.2):
        low = 3.6 if u < 30 else 7
        c.line("ink", *on(s, (u, low), (u, 9.5)))
        c.line("g6", *on(s, (u + .55, 7.6), (u + .55, 9.0)))
    c.line("ink", *on(s, (14.4, 3.4), (30.4, 3.4)))
    for u in (21.4, 31):
        c.line("ink", *on(s, (u, 8.1), (u + 2, 8.1)))
        c.line("d6", *on(s, (u, 8.45), (u + 1.8, 8.45)))
    c.fill("r3", on(s, (42.6, 6.6), (44, 6.6), (44, 9.2), (42.6, 9.2)))
    c.line("l1", *on(s, (43.4, 8.8), (43.9, 8.8)))
    c.within(None)
    c.fill("ink", on(s, (41.4, 3.9), (44.7, 3.9), (44.7, 5.4), (41.4, 5.4)))
    c.line("d6", *on(s, (41.4, 5.2), (44.6, 5.2)))
    c.line("d3", *on(s, (41.4, 4.7), (44.6, 4.7)))


def estate_cabin(c):
    cab = ruler((0, 9.6, 44, 14), (91.4, 27.7), (3.2, 24.8), (6.0, 14.3), (93.7, 13.0))
    glass = ruler((0, 0, 17, 10), (55.9, 26.0), (84.9, 24.5), (74.2, 14.3), (44.3, 13.6))
    c.fill("g3", on(cab, (13.8, 9.5), (19.2, 13.9), (20.5, 14.2), (41, 14.2), (42, 13.8), (43.6, 9.5)))
    c.fill("ink", on(glass, (-.2, -.2), (17.2, -.2), (16.9, 10.4), (.1, 10.6)))
    inside = c.region(on(glass, (.9, .4), (16.3, .4), (16, 9.4), (1, 9.4)))
    c.within(inside)
    c.paint(inside, "a1")
    c.fill("t3", on(glass, (3, 5), (14, 5), (13.6, 8.8), (3.4, 8.8)))
    c.fill("t5", on(glass, (8, 6), (12.6, 6), (12.4, 8.2), (8.2, 8.2)))
    c.fill("ink", curve(*on(glass, (2.8, 0), (3, 5), (3.8, 7), (5.8, 7), (6.6, 5), (7, 0))))
    c.fill("ink", curve(*on(glass, (9.6, 0), (9.8, 5), (10.6, 7), (12.6, 7), (13.4, 5), (13.8, 0))))
    c.fill("ink", on(glass, (0, 0), (17, 0), (17, 1.6), (0, 1.8)))
    c.line("ink", *on(glass, (7.4, 8.6), (9.6, 8.6)))
    c.fill("a2", on(glass, (0, 0), (3, 0), (6.4, 10), (2, 10), (0, 4)))
    c.fill("a3", on(glass, (.8, 1), (2, 1), (5, 10), (3.6, 10)))
    c.fill("a2", on(glass, (13.6, 0), (15.6, 0), (17, 5), (17, 10), (16.2, 10)))
    c.within(None)
    c.line("d3", *on(glass, (3, .4), (7.6, 1.5)))
    c.line("d3", *on(glass, (9.6, .4), (14, 1.5)))
    # Six lights: three on this side, each in a thin chrome frame.
    for frame, pane, slab in (
            (((15.4, 9.7), (20.4, 13.6), (23.7, 13.6), (23.7, 9.7)),
             ((16.6, 10.1), (20.6, 13.2), (23.2, 13.2), (23.2, 10.1)), 21.2),
            (((24.4, 9.7), (24.4, 13.6), (32.8, 13.6), (32.8, 9.7)),
             ((24.9, 10.1), (24.9, 13.2), (32.3, 13.2), (32.3, 10.1)), 27.4),
            (((33.7, 9.7), (33.7, 13.6), (41, 13.6), (42.4, 9.7)),
             ((34.2, 10.1), (34.2, 13.2), (40.5, 13.2), (41.6, 10.1)), 37.6)):
        c.fill("ink", on(cab, *frame))
        area = c.region(on(cab, *pane))
        c.paint(area, "a1")
        c.within(area)
        c.fill("t3", on(cab, (14, 10.8), (43, 10.8), (43, 12.5), (14, 12.5)))
        c.fill("t4", on(cab, (21, 10.8), (36, 10.8), (36, 12), (21, 12)))
        for u, z in ((19.4, 12.5), (29.6, 12.2)):
            c.fill("ink", curve(*on(cab, (u - 1.6, 9.4), (u - 1.4, z - .7), (u - .4, z), (u + .8, z - .7), (u + 1.2, 9.4))))
        c.fill("a3", on(cab, (slab, 9.4), (slab + 1.2, 9.4), (slab, 13.6), (slab - 1.2, 13.6)))
        c.line("a5", *on(cab, (slab + .5, 10.2), (slab - .3, 13)))
        c.within(None)
        c.line("d4", *on(cab, frame[0], frame[3]))
    pillar(c, (46, 14), (58, 26), 2, "g3", "g6")
    c.line("g5", *on(cab, (24.0, 9.9), (24.0, 13.6)))
    c.line("g5", *on(cab, (33.2, 9.9), (33.2, 13.6)))
    c.line("g6", *on(cab, (42, 13.2), (43.4, 9.8)))
    # Roof edge, and the rails on their feet.
    c.line("g5", *on(cab, (19.8, 14.1), (41.6, 14.1)))
    c.line("g7", *on(cab, (21, 14.1), (27, 14.1)))
    c.line("g5", *on(glass, (.2, 10.4), (16.8, 10.4)))
    c.line("g7", *on(glass, (6, 10.4), (13, 10.4)))
    for w in (16.8, 17.2):
        c.line("g2", *on(glass, (w, 10), (w + .5, 0)))
    for x, y in ((11, 12), (19, 12), (27, 12), (34, 11), (42, 11)):
        c.line("d4", (x, y), (x, y + 1))
        c.line("ink", (x + 1, y), (x + 1, y + 1))
    c.line("d5", *on(cab, (22, 15.2), (40.6, 15.2)))
    c.line("w", *on(cab, (24, 15.2), (28, 15.2)))
    mirror(c, 51, 22)


def estate_bonnet(c):
    lid = ruler((1.2, 0, 14, 17), (87.6, 30.0), (55.9, 26.0), (84.9, 24.5), (113.2, 27.5))
    skin = on(lid, (.8, 0), (5, -.1), (14, .2), (14.2, 8), (14, 16.8), (5, 17), (.8, 16.8), (.4, 8))
    c.fill("g3", skin)
    c.within(c.region(skin))
    c.fill("g2", on(lid, (0, 13), (15, 12), (15, 18), (0, 18)))
    c.fill("g4", on(lid, (0, 1), (15, 2), (15, 8), (0, 10)))
    c.fill("g6", on(lid, (2, 3), (11, 3.4), (12, 6), (2, 7.6)))
    c.fill("g7", on(lid, (3.4, 4), (8, 4.2), (8, 5.6), (3.4, 6.4)))
    c.fill("g5", on(lid, (1.6, 12.8), (9, 12.4), (9, 14), (1.6, 15)))
    c.line("ink", *on(lid, (1, .7), (14, 1.1)))
    c.within(None)
    c.line("ink", *on(lid, (14.1, .6), (14.2, 16.6)))


def estate_nose(c, n):
    face = on(n, (0, 3), (-.1, 8.8), (8.5, 9.1), (17, 8.9), (17.1, 3))
    c.fill("g2", face)
    c.within(c.region(face))
    c.fill("g1", on(n, (0, 3), (17, 3), (17, 5.8), (0, 5.8)))
    c.line("g6", *on(n, (0, 8.95), (11, 9.0)))
    c.line("g4", *on(n, (11, 9.0), (17, 8.9)))
    c.within(None)
    # One wide chrome frame holds the grille and four round lamps.
    c.fill("d5", on(n, (.2, 5.4), (16.8, 5.4), (16.8, 8.7), (.2, 8.7)))
    c.fill("black", on(n, (.6, 5.8), (16.4, 5.8), (16.4, 8.4), (.6, 8.4)))
    for x in (99, 101, 103):
        y = int(n(9, 8.2)[1])
        c.line("d3", (x, y), (x, y + 7))
    for x, w, big in ((89, 1.4, 1), (94, 4.3, 1), (106, 12.4, 0), (110, 15.2, 0)):
        y = int(n(w, 8.1)[1])
        rows = (".65.", "6554", "6543", "5433", ".43.") if big else (".6.", "654", "543", "543", ".3.")
        stamp(c, x, y, {"6": "w", "5": "a5", "4": "a4", "3": "a3"}, *rows)


def estate_wheel(c, at, u, r):
    """A chrome hub cap over a painted rim."""
    c.fill("d2", ring(at, u, r, r * .64))
    c.fill("d5", ring(at, u, r, r * .54))
    c.fill("d3", ring(at, u - .15, r - .5, r * .4))
    c.fill("d6", ring(at, u + .1, r + .35, r * .3))
    c.line("w", *ring(at, u, r, r * .5, 70, 150, 8))
    c.line("ink", *ring(at, u, r, r * .5, 250, 330, 8))


def estate_bumper(c, s, b):
    c.fill("g1", on(b, (0, 2.4), (16.8, 2.4), (16.8, 4.2), (0, 4.2)))
    for at, a, z in ((s, -.2, 4), (b, -.2, 17.2)):
        c.fill("ink", on(at, (a, 3.7), (z, 3.7), (z, 5.6), (a, 5.6)))
        c.fill("d3", on(at, (a, 3.9), (z, 3.9), (z, 5.4), (a, 5.4)))
        c.fill("d5", on(at, (a, 4.7), (z, 4.7), (z, 5.4), (a, 5.4)))
    c.line("w", *on(b, (.4, 5.1), (14, 5.1)))
    c.line("d2", *on(b, (0, 4.6), (17, 4.6)))
    c.line("w", *on(s, (.4, 5.1), (3, 5.1)))
    # Overriders and the number plate.
    for x, y in ((94, 38), (112, 33)):
        c.fill("ink", [(x - 1, y), (x + 3, y), (x + 3, y + 7), (x - 1, y + 7)])
        c.line("w", (x, y), (x, y + 4))
        c.line("d4", (x + 1, y), (x + 1, y + 6))
        c.line("d3", (x, y + 5), (x, y + 6))
    plate(c, 99, 43, 10, 3, 2)


# ---- the mid blue small van ----------------------------------------------

def van(c):
    side = ruler((0, 0, 40, 18), (86.0, 63.8), (10.5, 50.8), (10.5, 7.6), (86.0, 2.3))
    nose = ruler((0, 0, 16.5, 10), (83.3, 63.3), (111.9, 55.5), (111.9, 27.8), (83.3, 29.6))
    bump = ruler((0, 0, 16.5, 10), (86.0, 63.8), (114.3, 55.8), (114.3, 27.9), (86.0, 29.7))
    van_floor(c, side, bump)
    van_box(c, side)
    van_side(c, side)
    c.dots("b5", (39, 14), (40, 21))
    van_cab(c)
    van_bonnet(c)
    van_nose(c, nose)
    for u, back in ((32, .9), (6.8, 1.2)):
        arch(c, side, u, 3.1, 3.6, "b6", 2.2)
        tyre(c, side, u, 3.05, back)
        wheel_steel(c, side, u, 3.05, "d5", "d4", "w", "d3", 6 if u < 20 else 4)
    van_bumper(c, side, bump)


def van_floor(c, side, bump):
    c.fill("ink", on(side, (-.6, -.5), (20, -.7), (41, -.3), (40, 3.9), (1, 3.9)),
           on(bump, (0, 4), (16.5, 4), (17.5, 0), (12, -.6), (4, -.8), (-1, -.5)),
           on(bump, (-1.6, 4), (3, 4), (3, -.4), (-1.6, -.4)))
    c.fill("d1", on(bump, (13, 0), (15.2, 0), (15.4, 3), (13, 3)))
    c.line("d2", *on(bump, (13.2, .2), (13.2, 2.6)))
    streaks(c, "b1", [(58, 8, 26), (59, 5, 33), (60, 9, 30), (61, 4, 40), (62, 7, 46), (63, 3, 42),
                      (64, 8, 52), (65, 5, 49), (66, 11, 57), (67, 8, 60)])
    streaks(c, "b3", [(59, 11, 22), (61, 10, 29), (62, 16, 33), (64, 14, 38), (65, 21, 35), (67, 18, 45)])
    streaks(c, "b5", [(61, 15, 22), (64, 20, 30), (67, 26, 36)])
    streaks(c, "ink", [(57, 14, 27), (60, 15, 22), (63, 17, 24)])


def van_box(c, s):
    roof = ruler((21.5, 0, 39.5, 16.5), (38.9, 4.8), (11.1, 6.9), (42.4, 8.7), (70.1, 7.2))
    front = ruler((0, 0, 16.5, 10), (42.5, 14.4), (73.6, 15.3), (70.1, 7.2), (38.9, 4.8))
    c.fill("b5", [(38, 5), (40, 5), (44, 15), (49, 30), (42, 30)])
    # The front of the box over the cab: it looks up at the lamps.
    c.fill("b4", on(front, (0, -.6), (16.5, -.6), (16.4, 9.4), (15.6, 10.2), (.4, 10.2), (0, 9)))
    c.within(c.region(on(front, (0, -.6), (16.5, -.6), (16.4, 9.4), (15.6, 10.2), (.4, 10.2), (0, 9))))
    c.fill("b5", on(front, (0, 5), (17, 5.4), (17, 11), (0, 11)))
    c.fill("b6", on(front, (4, 7.4), (13, 7.6), (12, 9.4), (5, 9.4)))
    c.fill("b3", on(front, (0, -1), (17, -1), (17, 1.4), (0, 1.4)))
    c.within(None)
    c.line("b7", *on(front, (.6, 10.2), (13, 10.2)))
    c.line("b6", *on(front, (13, 10.2), (15.6, 10.2)))
    c.line("b2", *on(front, (16.4, 0), (16.2, 9)))


def van_side(c, s):
    body = on(s, (1, 3), (1, 8.8), (6, 9.5), (10, 9.8), (20.2, 9.8), (21.8, 17.8), (22.6, 18.3),
              (39.2, 18.3), (39.8, 17.6), (40.2, 5), (40, 3.2))
    c.fill("b4", body)
    c.within(c.region(body))
    # The tall flat side: light falls from the top, the foot mirrors the floor.
    c.fill("b5", on(s, (20, 13.4), (40.4, 14.2), (40.4, 19), (20, 19)))
    c.fill("b5", on(s, (0, 8.2), (11, 8.6), (21, 8.8), (21, 10), (0, 10)))
    c.fill("b3", on(s, (0, 6), (12, 6.3), (26, 5.8), (40.4, 6.4), (40.4, 2), (0, 2)))
    c.fill("b2", on(s, (0, 4.2), (12, 4.6), (22, 4.8), (30, 4.6), (40.4, 5), (40.4, 2), (0, 2)))
    # Roof edge and corner post.
    c.line("b7", *on(s, (22.4, 18.1), (33, 18.1)))
    c.line("b6", *on(s, (33, 18.1), (39.4, 18.1)))
    c.line("b6", *on(s, (20.7, 11), (22.2, 17.6)))
    c.line("b2", *on(s, (39.7, 5), (39.6, 17.4)))
    # Two pressed panels: a dark top edge and a lit foot each.
    for a, b in ((23.6, 30.4), (31.6, 38.4)):
        c.fill("b4", on(s, (a, 9.6), (b, 9.6), (b, 16.2), (a, 16.2)))
        c.fill("b5", on(s, (a + .6, 13), (b, 13.6), (b, 15.7), (a + .6, 15.7)))
        c.line("b2", *on(s, (a, 9.6), (a, 16.2), (b, 16.2)))
        c.line("b6", *on(s, (a + .3, 9.5), (b, 9.5), (b, 15.6)))
    # Rubbing rail and shoulder.
    c.line("b6", *on(s, (1.2, 8.9), (10, 9.5), (20.4, 9.5)))
    c.line("b7", *on(s, (4, 9.2), (9, 9.5)))
    c.fill("ink", on(s, (3.6, 6.8), (40, 6.9), (40, 6.2), (3.6, 6.2)))
    c.line("d3", *on(s, (12, 6.8), (27, 6.8)))
    # The cab door.
    for u in (10.4, 20.2):
        c.line("ink", *on(s, (u, 3.6), (u, 9.6)))
        c.line("b6", *on(s, (u + .55, 7.4), (u + .55, 9.0)))
    c.line("ink", *on(s, (10.4, 3.5), (20.2, 3.5)))
    c.line("ink", *on(s, (17.2, 8.1), (19.2, 8.1)))
    c.line("d5", *on(s, (17.2, 8.5), (19, 8.5)))
    c.fill("r3", on(s, (39, 7), (40.2, 7), (40.2, 9.4), (39, 9.4)))
    c.within(None)
    c.fill("ink", on(s, (37, 3.8), (40.8, 3.8), (40.8, 5.3), (37, 5.3)))
    c.line("d2", *on(s, (37, 5.1), (40.6, 5.1)))


def van_cab(c):
    cab = ruler((0, 9.6, 40, 14.6), (86.4, 31.0), (10.9, 27.8), (13.5, 15.8), (88.9, 14.1))
    glass = ruler((0, 0, 16.5, 10), (61.7, 29.4), (91.8, 27.8), (81.9, 15.9), (51.2, 15.1))
    c.fill("b4", on(cab, (9.8, 9.5), (14.8, 14.4), (16, 14.8), (20.8, 14.8), (20.6, 9.5)))
    c.fill("ink", on(glass, (-.2, -.2), (16.7, -.2), (16.4, 10.4), (.1, 10.6)))
    inside = c.region(on(glass, (.9, .4), (15.8, .4), (15.5, 9.4), (1, 9.4)))
    c.within(inside)
    c.paint(inside, "a1")
    c.fill("ink", curve(*on(glass, (2.6, 0), (2.8, 5), (3.6, 6.8), (5.4, 6.8), (6.2, 5), (6.6, 0))))
    c.fill("ink", curve(*on(glass, (9.4, 0), (9.6, 5), (10.4, 6.8), (12.2, 6.8), (13, 5), (13.4, 0))))
    c.fill("ink", on(glass, (0, 0), (16.5, 0), (16.5, 1.6), (0, 1.8)))
    c.line("d2", *ring(glass, 11.4, 1.6, 2, 10, 170, 10))
    c.line("ink", *on(glass, (7.2, 8.4), (9.4, 8.4)))
    c.fill("a2", on(glass, (0, 0), (2.8, 0), (6.4, 10), (2.2, 10), (0, 4)))
    c.fill("a3", on(glass, (.8, 1), (2, 1), (5, 10), (3.6, 10)))
    c.fill("a2", on(glass, (13, 0), (15.2, 0), (16.5, 5), (16.5, 10), (15.6, 10)))
    c.line("a4", *on(glass, (15, 3), (15.6, 7)))
    c.within(None)
    c.line("d3", *on(glass, (3, .4), (7.4, 1.5)))
    c.line("d3", *on(glass, (9.2, .4), (13.4, 1.5)))
    c.fill("ink", on(cab, (11.6, 9.7), (16.2, 14.1), (20, 14.2), (20, 9.7)))
    area = c.region(on(cab, (12.8, 10.2), (16.6, 13.7), (19.5, 13.8), (19.5, 10.2)))
    c.paint(area, "a1")
    c.within(area)
    c.fill("t3", on(cab, (17.4, 11), (20, 11), (20, 13), (17.4, 13)))
    c.fill("ink", curve(*on(cab, (15.4, 9.4), (15.6, 12), (16.6, 12.8), (17.6, 12), (18, 9.4))))
    c.fill("a3", on(cab, (18.4, 9.4), (19.4, 9.4), (18.2, 14), (17.2, 14)))
    c.line("a5", *on(cab, (18.8, 10.6), (18, 13.2)))
    c.within(None)
    pillar(c, (53, 15), (64, 29), 2, "b4", "b6")
    c.line("b5", *on(cab, (15, 14.7), (20.6, 14.8)))
    c.line("b6", *on(glass, (.2, 10.5), (16.3, 10.5)))
    c.line("b7", *on(glass, (6, 10.5), (12, 10.5)))
    for w in (16.3, 16.7):
        c.line("b2", *on(glass, (w, 10), (w + .5, 0)))
    mirror(c, 57, 25)


def van_bonnet(c):
    lid = ruler((1.2, 0, 10, 16.5), (82.8, 33.9), (61.7, 29.4), (91.8, 27.8), (111.4, 31.4))
    skin = on(lid, (.8, 0), (4, -.1), (10, .2), (10.2, 8), (10, 16.3), (4, 16.5), (.8, 16.3), (.4, 8))
    c.fill("b4", skin)
    c.within(c.region(skin))
    c.fill("b3", on(lid, (0, 12.4), (11, 12), (11, 17), (0, 17)))
    c.fill("b5", on(lid, (0, 1), (11, 2), (11, 8), (0, 10)))
    c.fill("b6", on(lid, (1.6, 3), (8, 3.4), (8.6, 6), (1.6, 7.6)))
    c.fill("b7", on(lid, (2.6, 4), (6, 4.2), (6, 5.6), (2.6, 6.6)))
    c.fill("b5", on(lid, (1.4, 12.8), (6, 12.4), (6, 14), (1.4, 14.8)))
    c.line("b1", *on(lid, (1, .7), (10, 1.1)))
    c.within(None)
    c.line("b1", *on(lid, (10.1, .6), (10.2, 16)))


def van_nose(c, n):
    face = on(n, (0, 3), (-.1, 8.6), (8, 8.9), (16.5, 8.7), (16.6, 3))
    c.fill("b3", face)
    c.within(c.region(face))
    c.fill("b2", on(n, (0, 3), (17, 3), (17, 5.7), (0, 5.7)))
    c.line("b6", *on(n, (0, 8.75), (11, 8.8)))
    c.line("b5", *on(n, (11, 8.8), (16.5, 8.7)))
    c.within(None)
    # A plain black grille between two round lamps in painted panels.
    c.fill("black", on(n, (4.6, 5.8), (12, 5.8), (12, 8.2), (4.6, 8.2)))
    for z in (6.4, 7.0, 7.6):
        c.line("d2", *on(n, (5, z), (11.6, z)))
    for w in (2.4, 14.2):
        c.fill("ink", ring(n, w, 7.1, 1.65))
        c.fill("d5", ring(n, w, 7.1, 1.4))
        c.fill("a3", ring(n, w, 7.1, 1.1))
        c.fill("a5", ring(n, w - .2, 7.4, .7))
    for w0, w1 in ((.1, .8), (15.8, 16.4)):
        c.fill("l1", on(n, (w0, 5.9), (w1, 5.9), (w1, 7.6), (w0, 7.6)))


def van_bumper(c, s, b):
    c.fill("b1", on(b, (0, 2.4), (16.3, 2.4), (16.3, 4.2), (0, 4.2)))
    for at, a, z in ((s, -.2, 3.6), (b, -.2, 16.7)):
        c.fill("black", on(at, (a, 3.5), (z, 3.5), (z, 5.6), (a, 5.6)))
        c.fill("d1", on(at, (a, 4.4), (z, 4.4), (z, 5.4), (a, 5.4)))
        c.line("d3", *on(at, (a, 5.3), (z, 5.3)))
    c.line("d5", *on(b, (1, 5.3), (7, 5.3)))
    plate(c, 96, 47, 10, 3, 2)


# ---- the yellow large van -------------------------------------------------

def large_van(c):
    side = ruler((0, 0, 50, 23), (83.0, 64.3), (15.5, 52.4), (15.5, 11.2), (83.0, 3.9))
    front = ruler((0, 0, 20, 12), (83.0, 64.3), (111.4, 57.7), (111.4, 31.8), (83.0, 32.8))
    large_floor(c, side, front)
    large_side(c, side)
    large_front(c, front)
    for u, back in ((39, 1), (9, 1.4)):
        arch(c, side, u, 3.4, 4, "y3", 2.4)
        tyre(c, side, u, 3.4, back)
        wheel_steel(c, side, u, 3.4, "d5", "d3", "w", "d6", 6 if u < 20 else 4)
    large_bumper(c, side, front)


def large_floor(c, side, front):
    c.fill("ink", on(side, (-.6, -.5), (20, -.7), (51, -.3), (50, 4.6), (0, 4.6)),
           on(front, (0, 4), (20, 4), (21, 0), (14, -.6), (4, -.8), (-1, -.5)),
           on(front, (-1.6, 4), (3, 4), (3, -.4), (-1.6, -.4)))
    c.fill("d1", on(front, (16, 0), (18.4, 0), (18.6, 3), (16, 3)))
    c.line("d2", *on(front, (16.2, .2), (16.2, 2.6)))
    streaks(c, "y1", [(59, 11, 28), (60, 8, 34), (61, 12, 31), (62, 7, 40), (63, 10, 46), (64, 6, 43),
                      (65, 11, 53), (66, 8, 50), (67, 14, 58)])
    streaks(c, "y2", [(60, 14, 25), (62, 13, 31), (63, 19, 35), (65, 17, 40), (66, 24, 37)])
    streaks(c, "y4", [(62, 18, 25), (65, 23, 33)])
    streaks(c, "ink", [(61, 17, 24), (64, 19, 27)])


def large_side(c, s):
    body = on(s, (0, 4), (0, 11.5), (2.5, 19.5), (3.4, 21.6), (4.6, 22.7), (49, 22.9), (50, 21.8),
              (50.3, 11), (50, 4.4))
    c.fill("y5", body)
    c.within(c.region(body))
    c.fill("y6", on(s, (0, 18.8), (24, 19.6), (51, 19.2), (51, 23.4), (0, 23.4)))
    c.fill("y4", on(s, (0, 8.6), (16, 8.8), (34, 8.3), (51, 9), (51, 2), (0, 2)))
    c.fill("y3", on(s, (0, 5.6), (14, 6.2), (26, 6.6), (36, 6.3), (51, 7), (51, 2), (0, 2)))
    c.fill("y2", on(s, (0, 4.6), (51, 5), (51, 2), (0, 2)))
    # The white band.
    c.fill("d6", on(s, (0, 9.8), (51, 10), (51, 12.8), (0, 12.6)))
    c.fill("w", on(s, (2, 11.2), (30, 11.3), (30, 12.7), (2, 12.6)))
    c.line("y3", *on(s, (0, 9.6), (51, 9.8)))
    # Gutter and roof.
    c.line("y7", *on(s, (4, 22.5), (34, 22.6)))
    c.line("y6", *on(s, (34, 22.6), (49.4, 22.7)))
    c.line("y3", *on(s, (3.4, 21.2), (50, 21.4)))
    # The seams of the body and the sliding door.
    for u, a, b in ((14, 5, 21), (27.5, 5, 21), (49, 6, 21)):
        c.line("y2", *on(s, (u, a), (u, b)))
        c.line("y7", *on(s, (u + .7, 13.6), (u + .7, 20)))
    c.line("y3", *on(s, (15, 13.2), (49, 13.4)))
    c.line("d3", *on(s, (14.4, 14.8), (27, 14.9)))
    for u in (32.5, 38, 43.5):
        c.line("y4", *on(s, (u, 14.6), (u, 20)))
        c.line("y7", *on(s, (u + .6, 14.8), (u + .6, 19.6)))
    c.line("ink", *on(s, (25, 9.2), (25, 12)))
    c.line("d5", *on(s, (24.4, 9.4), (24.4, 11.6)))
    # The cab door: window, gap and handle.
    c.line("y2", *on(s, (3.4, 6.6), (3.4, 12.8), (5.2, 19.8), (13.2, 20)))
    c.fill("ink", on(s, (4.2, 13), (6, 19.2), (12.8, 19.3), (12.8, 13)))
    area = c.region(on(s, (5.2, 13.7), (6.7, 18.6), (12.1, 18.7), (12.1, 13.7)))
    c.paint(area, "a1")
    c.within(area)
    c.fill("t3", on(s, (8.6, 14.6), (13, 14.6), (13, 17.6), (8.6, 17.6)))
    c.fill("ink", curve(*on(s, (7.4, 13), (7.6, 16.4), (8.8, 17.6), (10, 16.4), (10.6, 13))))
    c.fill("a3", on(s, (10.4, 13), (11.8, 13), (9.8, 19), (8.4, 19)))
    c.line("a5", *on(s, (10.8, 14.4), (9.6, 18)))
    c.within(c.region(body))
    c.line("ink", *on(s, (11, 11.2), (13, 11.2)))
    c.line("d3", *on(s, (11, 11.7), (12.8, 11.7)))
    c.fill("r3", on(s, (49.2, 7), (50.4, 7), (50.4, 10), (49.2, 10)))
    c.within(None)


def large_front(c, f):
    glass = ruler((0, 0, 20, 10), (83.0, 34.1), (111.4, 32.8), (106.8, 15.8), (78.2, 13.4))
    brow = ruler((0, 0, 20, 10), (78.2, 13.4), (106.8, 15.8), (104.2, 9.6), (75.4, 6.0))
    # The brow over the windscreen, bent back to the roof.
    skin = on(brow, (0, -.5), (20, -.5), (19.8, 6), (18.6, 9.6), (16, 10.2), (1, 10.2), (0, 8))
    c.fill("y5", skin)
    c.within(c.region(skin))
    c.fill("y6", on(brow, (0, 4), (20, 4.6), (20, 11), (0, 11)))
    c.fill("y7", on(brow, (3, 6.6), (12, 6.8), (11, 8.8), (4, 8.8)))
    c.fill("y3", on(brow, (0, -1), (20, -1), (20, 1), (0, 1)))
    c.within(None)
    c.line("y7", *on(brow, (.8, 10.2), (15, 10.2)))
    # Windscreen.
    c.fill("y4", on(glass, (0, -.6), (19.8, -.6), (20.4, 10.2), (0, 10.2)))
    c.fill("ink", on(glass, (.6, 0), (19.4, 0), (19.2, 9.8), (.8, 9.8)))
    inside = c.region(on(glass, (1.4, .6), (18.6, .6), (18.4, 9.2), (1.6, 9.2)))
    c.within(inside)
    c.paint(inside, "a1")
    c.fill("t2", on(glass, (3, 5), (17, 5), (17, 8), (3, 8)))
    for w in (4.6, 13.4):
        c.fill("ink", curve(*on(glass, (w - 2, 0), (w - 1.8, 4.6), (w - .8, 6), (w + .8, 6), (w + 1.8, 4.6), (w + 2, 0))))
    c.fill("ink", on(glass, (0, 0), (20, 0), (20, 1.4), (0, 1.6)))
    c.line("d2", *ring(glass, 5, 1.2, 2.6, 5, 175, 10))
    c.fill("a2", on(glass, (1, 0), (4.6, 0), (8.6, 10), (3.4, 10), (1, 4)))
    c.fill("a3", on(glass, (2, .6), (3.6, .6), (7.4, 10), (5.6, 10)))
    c.fill("a2", on(glass, (13.6, 0), (17, 0), (19.4, 6), (19.4, 10), (17.4, 10)))
    c.line("a4", *on(glass, (17, 2.6), (18.2, 7.6)))
    c.within(None)
    c.line("d3", *on(glass, (4, .4), (9, 1.7)))
    c.line("d3", *on(glass, (11, .4), (16, 1.7)))
    c.line("y7", *on(glass, (.1, 0), (.1, 10)))
    # The flat face under it.
    c.fill("y4", on(f, (0, 3.6), (20, 3.6), (20, 11.7), (0, 11.7)))
    c.fill("y5", on(f, (0, 9.4), (20, 9.6), (20, 11.7), (0, 11.7)))
    c.fill("d6", on(f, (0, 9.8), (20, 9.8), (20, 11), (0, 11)))
    c.fill("w", on(f, (1, 10.4), (12, 10.4), (12, 11), (1, 11)))
    c.line("y7", *on(f, (.2, 11.6), (14, 11.6)))
    c.fill("y3", on(f, (0, 3.6), (20, 3.6), (20, 5.4), (0, 5.4)))
    # A black panel with two large round lamps and a grille.
    c.fill("black", on(f, (1.2, 5.6), (18.8, 5.6), (18.8, 9.2), (1.2, 9.2)))
    for z in (6.3, 7.1, 7.9, 8.6):
        c.line("d2", *on(f, (6, z), (14, z)))
    for w in (3.5, 16.5):
        c.fill("d5", ring(f, w, 7.4, 1.7))
        c.fill("a3", ring(f, w, 7.4, 1.35))
        c.fill("a4", ring(f, w, 7.7, 1.0))
        c.fill("a5", ring(f, w - .3, 7.9, .6))
    for w0, w1 in ((.2, .9), (19.1, 19.8)):
        c.fill("l1", on(f, (w0, 6), (w1, 6), (w1, 8), (w0, 8)))
    # The tall mirror on its arm.
    c.line("ink", (85, 21), (88, 20))
    c.fill("ink", [(86, 17), (90, 17), (90, 26), (86, 26)])


def large_bumper(c, s, f):
    for at, a, z in ((s, -.4, 4.4), (f, -.4, 20.3)):
        c.fill("ink", on(at, (a, 3), (z, 3), (z, 5.2), (a, 5.2)))
        c.fill("d2", on(at, (a, 3.3), (z, 3.3), (z, 5), (a, 5)))
        c.line("d4", *on(at, (a, 4.9), (z, 4.9)))
    c.line("d6", *on(f, (1, 4.9), (9, 4.9)))
    plate(c, 94, 52, 9, 3, 1)


VEHICLES = {"car": car, "estate": estate, "van": van, "large_van": large_van}


# ---- the screen ----------------------------------------------------------

def window():
    c = Canvas(PALETTE, 124, 68)
    hall(c)
    return c


def posts(c):
    """Steel posts that carry the beam, at both sides of the dark wall."""
    c.line("d3", (0, 20), (123, 20))
    c.line("ink", (0, 21), (123, 21))
    for x, cols in ((0, ("d2", "d3", "d1", "ink")), (122, ("d1", "d2"))):
        for k, col in enumerate(cols):
            c.line(col, (x + k, 22), (x + k, 100))
    # Bolts, and the plate that ties the post to the beam.
    for y in range(28, 96, 12):
        c.dot(1, y, "d5")
        c.dot(1, y + 1, "ink")
    c.line("d4", (0, 97), (2, 97))
    c.line("ink", (0, 96), (3, 96))


def counter(c):
    """The front of the counter, with the window of the clock."""
    c.fill("o1", [(0, 169), (124, 169), (124, 192), (0, 192)])
    c.line("o5", (0, 169), (123, 169))
    c.fill("ink", [(58, 171), (116, 171), (116, 191), (58, 191)])
    for a, b, col in (((59, 172), (114, 172), "d5"), ((59, 172), (59, 189), "d4"),
                      ((114, 173), (114, 189), "d2"), ((60, 189), (114, 189), "d2")):
        c.line(col, a, b)
    c.dot(59, 172, "w")
    c.fill("black", [(60, 173), (114, 173), (114, 189), (60, 189)])


def board(c):
    """A blackboard in a frame of oiled wood, with chalk on its ledge."""
    c.fill("ink", [(124, 0), (256, 0), (256, 192), (124, 192)])
    # The four rails, each lit on the side of the lamps.
    c.fill("o3", [(124, 0), (256, 0), (256, 4), (124, 4)])
    c.line("o5", (124, 0), (255, 0))
    c.line("o4", (124, 1), (255, 1))
    c.line("o2", (126, 3), (253, 3))
    c.fill("o3", [(124, 1), (128, 1), (128, 186), (124, 186)])
    c.line("o5", (124, 1), (124, 185))
    c.line("o4", (125, 2), (125, 185))
    c.line("o2", (127, 4), (127, 185))
    c.fill("o3", [(252, 1), (256, 1), (256, 186), (252, 186)])
    c.line("o4", (252, 4), (252, 185))
    c.line("o1", (255, 1), (255, 185))
    # Long grain, and the pegs of the joints.
    for x, runs in ((126, ((12, 40), (58, 96), (118, 150))), (253, ((20, 62), (84, 110), (130, 172)))):
        for y0, y1 in runs:
            c.line("o2", (x, y0), (x, y1))
    for x0, x1 in ((140, 172), (188, 205), (219, 243)):
        c.line("o2", (x0, 2), (x1, 2))
    for x, y in ((125, 3), (253, 3)):
        c.dot(x, y, "o5")
        c.dot(x + 1, y + 1, "o1")
    c.fill("n3", [(129, 5), (251, 5), (251, 185), (129, 185)])
    # The ledge: a lit lip, chalks, and a felt wiper with its wooden back.
    c.fill("o3", [(124, 186), (256, 186), (256, 192), (124, 192)])
    c.line("o5", (124, 187), (255, 187))
    c.line("o4", (124, 188), (255, 188))
    c.line("o1", (124, 191), (255, 191))
    for x0, x1 in ((130, 151), (166, 180), (207, 238)):
        c.line("o2", (x0, 189), (x1, 189))
    for x, n, lit, body in ((141, 9, "w", "d5"), (154, 5, "l4", "l2"), (162, 7, "w", "d5")):
        c.line(lit, (x, 185), (x + n, 185))
        c.line(body, (x, 186), (x + n, 186))
        c.dot(x + n, 185, body)
        c.line("o1", (x + 1, 187), (x + n + 1, 187))
    c.line("o1", (218, 187), (237, 187))
    c.line("o4", (216, 185), (234, 185))
    c.line("d3", (216, 186), (234, 186))
    c.dots("o5", (217, 185), (218, 185), (219, 185))


def screen():
    c = Canvas(PALETTE)
    c.fill("n1", [(0, 0), (124, 0), (124, 192), (0, 192)])
    c.fill("ink", [(0, 0), (124, 0), (124, 20), (0, 20)])
    posts(c)
    c.px[101:169, 0:124] = window().px
    counter(c)
    board(c)
    return c


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    empty = screen()
    empty.save(OUT / "screen.png")
    x, y, w, h = WINDOW
    for name, draw in VEHICLES.items():
        c = window()
        draw(c)
        c.save(OUT / (name + ".png"))
        whole = screen()
        whole.px[y:y + h, x:x + w] = c.px
        im = whole.image()
        im.resize((1024, 768), 0).save(PREVIEW / ("hire-%s-x4.png" % name))
    for name in ["screen", *VEHICLES]:
        print(name, *check(OUT / (name + ".png")))
