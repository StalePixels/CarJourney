/* The drawing. It reads the state and changes nothing in it. The words come
 * from the player's file (texts.h), the pictures are the program's (own.h).
 *
 * Text on the canvas stands on the line y. Coordinates count from the top. */
#include <stdint.h>
#include <string.h>

#include "play/rules.h"
#include "play/view.h"
#include "play/low.h"
#include "play/texts.h"

#define NOWHERE  0
#define TITLE    1
#define HIRE     2
#define DRIVE    3
#define LIST     4
#define ACCOUNT  5
#define HOME     7
#define SCENE    6                      /* a full picture for an event */

static uint8_t screen;
static uint8_t shown;                   /* the screen came out of the dark */
static uint8_t stale;                   /* the driving screen has to be drawn first */

/* What the instruments show now; frame_draw brings them to the state. */
static uint8_t late;                    /* LATE_* */
#define LATE_CLOCK  1
#define LATE_SPEED  2
#define LATE_FUEL   4
#define LATE_KM     8

#define MAP_X 120

/* The old screen goes dark. */
static void leave(void)
{
    dark();
    shown = 0;
}

/* Fills a flat part of the picture with its own colour. */
static void wipe(uint8_t x, uint8_t y, uint8_t w, uint8_t h)
{
    fill(x, y, w, h, *canvas_at(x, y));
}

/* --- numbers ------------------------------------------------------------------*/


/* n with `size` figures at figures, and `lead` for those in front. */
static uint8_t *number(uint16_t n, uint8_t size, uint8_t lead)
{
    uint8_t i = size;

    figures[--i] = '0' + n % 10;
    while (i) {
        n /= 10;
        figures[--i] = n ? '0' + n % 10 : lead;
    }
    return figures;
}

static void ink1(uint8_t c)
{
    ink(c, c, c);
}

static void gold(void)
{
    ink(C_GOLD0, C_GOLD1, C_GOLD2);
}

/* Text with a shadow, for a picture behind it. */
static void bold(uint8_t font, uint8_t x, uint8_t y, const uint8_t *s, uint8_t n, uint8_t a, uint8_t b, uint8_t c)
{
    ink1(C_BLACK);
    text(font, x + 1, y + 1, s, n);
    ink(a, b, c);
    text(font, x, y, s, n);
}

static void small(uint8_t x, uint8_t y, const uint8_t *s, uint8_t n)
{
    gap = 3;
    text(FONT_SMALL, x, y, s, n);
}

/* 10 pounds each: a pound sign, the number and a 0. */
static uint8_t money(uint8_t x, uint8_t y, uint8_t n)
{
    gap = 3;
    x = text(FONT_SMALL, x, y, W(POUND));
    if (n)
        x = text(FONT_SMALL, x, y, number(n, 3, 0), 3);
    return text(FONT_SMALL, x, y, W(X_0));
}

/* 07:00 */
static uint8_t time(uint8_t font, uint8_t x, uint8_t y, uint8_t hour, uint8_t minute)
{
    x = text(font, x, y, number(hour, 2, '0'), 2);
    x = text(font, x, y, W(COLON));
    return text(font, x, y, number(minute, 2, '0'), 2);
}

/* --- the time that goes by ------------------------------------------------------*/

static int16_t debt;                    /* ms that the picture has to show yet */

/* The car goes from one minute to the next in steps of 1/16 pixel. */
static uint16_t car_x, car_y;

static void car_step(void)
{
    uint16_t to;
    int16_t d;
    uint8_t n;
    sprite_t *s = sprites;

    if (screen != DRIVE || !shown || g.in_town)
        return;
    n = debt > 0 ? (uint8_t)(debt / (frame_ms ? frame_ms : 20)) + 1 : 1;
    to = (uint16_t)g.x << 4;
    d = to - car_x;
    car_x += d / n;
    to = (uint16_t)(191 - g.y) << 4;
    d = to - car_y;
    car_y += d / n;
    s->x = car_x >> 4;
    s->y = (uint8_t)(car_y >> 4) - 4;
    s->icon = g.vehicle;
    s->mirror = g.dx & 0x80;
    s->on = 1;
}

static void beat(void)
{
    if (sprites[1].on)
        sprites[1].icon = frames & 32 ? ICON_BEAT : ICON_TOWN;
}

static uint8_t scene_clock;             /* where a scene shows the time: its x, or 0 */
static uint8_t scene_ground;            /* 1: its text is dark on light */

static void clock_draw(void);
static void needle_draw(void);
static void fuel_draw(void);
static void km_draw(void);
static void drive_draw(void);

/* A frame, with what changed since the last one. */
static void frame_draw(void)
{
    uint8_t what;

    if (screen == DRIVE && stale)
        drive_draw();
    what = late;
    late = 0;
    if (what & LATE_CLOCK)
        clock_draw();
    if (screen == DRIVE) {
        if (what & LATE_SPEED)
            needle_draw();
        if (what & LATE_FUEL)
            fuel_draw();
        if (what & LATE_KM)
            km_draw();
    }
    car_step();
    beat();
    frame();
}

void view_wait(uint16_t ms)
{
    debt += ms;
    while (debt > 0) {
        frame_draw();
        debt -= frame_ms;
    }
}

uint8_t key_get(void)
{
    uint8_t k = key_last;

    key_last = KEY_NONE;
    return k;
}

uint8_t key_wait(void)
{
    uint8_t k;

    debt = 0;
    do {
        frame_draw();
        k = key_get();
    } while (!k);
    return k;
}

uint8_t key_down(void)
{
    return key_now;
}

/* --- the map --------------------------------------------------------------------*/

static uint8_t lit_road = NONE;

static void road_line(uint8_t road, uint8_t c, uint8_t edge)
{
    const uint8_t *r = ROAD_TOWNS(road), *a = TOWN_XY(r[0]), *b = TOWN_XY(r[1]);

    line(a[0], 191 - a[1], b[0], 191 - b[1], c, edge);
}

static void letter(uint8_t n, uint8_t c)
{
    const uint8_t *p = LETTER_XY(n), *s = TOWN_LETTER(n);
    uint8_t x = p[0], y = 191 - p[1];

    gap = 2;
    ink1(C_BLACK);
    text(FONT_SMALL, x + 1, y + 1, s, 2);
    text(FONT_SMALL, x - 1, y, s, 2);
    ink1(c);
    text(FONT_SMALL, x, y, s, 2);
}

static void map_make(void)
{
    uint8_t n;
    const uint8_t *p;

    picture(OWN_DRIVE_SCREEN, 0, 0);
    for (n = 0; n < ROADS; ++n)
        if (*ROAD_NAME(n) == 'M')
            road_line(n, C_ROAD, C_ROAD_EDGE);
        else
            road_line(n, C_LANE, C_LANE_EDGE);
    for (n = 0; n < TOWNS; ++n) {
        p = TOWN_XY(n);
        fill(p[0] - 2, 189 - p[1], 5, 5, C_BLACK);
        fill(p[0] - 1, 190 - p[1], 3, 3, C_WHITE);
        letter(n, C_WHITE);
    }
    part_save(PAGE_MAP, MAP_X, 0, 136, 192, 60);
}

static void map_load(void)
{
    part_load(PAGE_MAP, MAP_X, 0, 136, 192, 60);
}

/* The town that is meant: its ring, its letter and its name. */
static void town_light(uint8_t n)
{
    const uint8_t *p = TOWN_XY(n);
    sprite_t *s = sprites + 1;

    s->on = 1;
    s->x = p[0];
    s->y = 191 - p[1];
    s->icon = ICON_TOWN;
    letter(n, C_CHOICE);
    fill(178, 0, 78, 13, C_INK);
    fill(178, 12, 78, 1, C_GOLD2);
    gold();
    small(182, 9, TOWN_NAME(n), 10);
}

static void home_light(void)
{
    const uint8_t *p = TOWN_XY(g.home);
    sprite_t *s = sprites + 2;

    s->on = screen == DRIVE && (!g.in_town || g.town != g.home);
    s->x = p[0];
    s->y = 191 - p[1];
    s->icon = ICON_HOME;
}

static void map_show(void)
{
    if (!shown)
        return;
    map_load();
    if (lit_road != NONE)
        road_line(lit_road, C_CHOICE, C_CHOICE_EDGE);
    if (g.in_town)
        town_light(g.town);
    else
        sprites[1].on = 0;
    home_light();
    show(MAP_X, 0, 136, 192);
}

/* --- the title --------------------------------------------------------------------*/

void view_title(void)
{
    screen = TITLE;
    lit_road = NONE;
    late = 0;
    leave();
    map_make();
    picture(OWN_TITLE, 0, 0);
    gap = 7;
    bold(FONT_BIG, 46, 30, W(CAR), C_GOLD0, C_GOLD1, C_GOLD2);
    bold(FONT_BIG, 102, 30, W(JOURNEY), C_GOLD0, C_GOLD1, C_GOLD2);
}

static void choose(uint8_t x, uint8_t y, const uint8_t *s, uint8_t n)
{
    ink1(C_WHITE);
    gap = 3;
    x = text(FONT_SMALL, x, y, W(CHOOSE));
    text(FONT_SMALL, x, y, s, n);
}

void view_level(uint8_t level)
{
    static const uint8_t place[4][2] = { { 14, 168 }, { 72, 168 }, { 14, 184 }, { 72, 184 } };
    uint8_t n, x, y;

    wipe(0, 140, 128, 52);
    choose(12, 151, W(LEVEL));
    for (n = 0; n < 4; ++n) {
        x = place[n][0];
        y = place[n][1];
        if (n == level) {
            fill(x - 5, y - 10, 50, 13, C_GOLD1);
            ink1(C_BLACK);
        } else {
            ink1(C_PALE);
        }
        switch (n) {
        case 0: small(x, y, W(LEVEL_1)); break;
        case 1: small(x, y, W(LEVEL_2)); break;
        case 2: small(x, y, W(LEVEL_3)); break;
        default: small(x, y, W(LEVEL_4));
        }
    }
    if (shown) {
        show(0, 140, 128, 52);
    } else {
        show_all();
        shown = 1;
    }
}

void view_home(uint8_t town, uint8_t chosen)
{
    if (screen == TITLE) {
        leave();
        screen = HOME;
        picture(OWN_DRIVE_HOME, 0, 0);
    }
    wipe(0, 128, 120, 64);
    choose(12, 146, W(HOME));
    fill(12, 156, 96, 17, chosen ? C_GREEN1 : C_GOLD1);
    ink1(C_BLACK);
    small(26, 168, TOWN_NAME(town), 10);
    map_load();
    if (!shown) {
        show_all();
        shown = 1;
    }
    town_light(town);
    show(0, 128, 120, 64);
    show(MAP_X, 0, 136, 192);
}

/* --- vehicles ---------------------------------------------------------------------*/

static void coat(uint8_t v)
{
    if (v == 0)
        ink(C_RED0, C_RED1, C_RED1);
    else if (v == 1)
        ink(C_GREEN0, C_GREEN1, C_GREEN1);
    else if (v == 2)
        ink(C_BLUE0, C_BLUE1, C_BLUE1);
    else
        gold();
}

#define CHART_X 152
#define CHART_Y 166

static void chart(uint8_t v)
{
    const uint8_t *h = CHART(v);
    uint8_t n, x = CHART_X, y = CHART_Y, t;

    wipe(131, 7, 118, 175);
    gold();
    gap = 2;
    text(FONT_SMALL, 138, 15, W(CONSUMPTION));
    for (n = 0; n <= 4; ++n)
        fill(149, y - (uint8_t)(n * 35), 99, 1, C_BLUE2);
    for (n = 0; n < 14; ++n, x += 7) {
        t = *h - (*h >> 3);                         /* 7 pixels for a km/l */
        fill(x, y - t, 6, t, C_RED1);
        fill(x, y - t, 1, t, C_RED0);
        fill(x + 5, y - t, 1, t, C_RED2);
        fill(x, y - t, 6, 2, C_GOLD1);
        ++h;
    }
    ink1(C_PALE);
    gap = 2;
    text(FONT_TINY, 142, y + 2, W(Y_0));
    text(FONT_TINY, 142, y - 33, W(Y_5));
    text(FONT_TINY, 138, y - 68, W(Y_10));
    text(FONT_TINY, 138, y - 103, W(Y_15));
    text(FONT_TINY, 138, y - 138, W(Y_20));
    text(FONT_TINY, 148, y + 8, W(X_0));
    text(FONT_TINY, 182, y + 8, W(X_50));
    text(FONT_TINY, 215, y + 8, W(X_100));
    text(FONT_SMALL, 166, 181, W(AXIS));
    /* km/litre, one letter under the other: 8 bytes from one to the next */
    for (n = 0; n < 7; ++n)
        text(FONT_SMALL, 131, 66 + n * 10, ORIG(0x82F4 + n * 8), 1);
    text(FONT_SMALL, 131, 136, ORIG(0x832B), 1);
}

void view_vehicle(uint8_t v)
{
    if (screen != HIRE) {
        leave();
        screen = HIRE;
        picture(OWN_HIRE_SCREEN, 0, 0);
        gold();
        gap = 5;
        text(FONT_BIG, 4, 187, W(TIME));
        clock_draw();
    }
    wipe(4, 23, 118, 78);
    picture(OWN_HIRE_CAR + v, 0, 101);
    gap = 3;
    ink1(C_BLACK);
    text(FONT_BIG, 8, 37, VEHICLE_NAME(v), 10);
    coat(v);
    text(FONT_BIG, 7, 36, VEHICLE_NAME(v), 10);
    ink1(C_WHITE);
    small(6, 50, W(MAXIMUM));
    small(6, 59, W(SPEED));
    small(90, 59, W(KM_H));
    small(6, 70, W(TANK));
    small(6, 79, W(CAPACITY));
    small(82, 79, W(LITRES));
    if (g.contracts) {
        small(6, 90, W(HIRE_COST));
        small(6, 99, W(PER_DAY));
    }
    gold();
    small(66, 59, VEHICLE_SPEED(v), 3);
    small(66, 79, VEHICLE_TANK(v), 2);
    if (g.contracts) {
        small(59, 99, W(POUND));
        small(66, 99, VEHICLE_HIRE(v), 2);
    }
    chart(v);
    if (shown) {
        show(0, 21, 124, 148);
        show(129, 5, 122, 180);
    }
}

void view_vehicle_say(uint8_t what)
{
    wipe(0, 0, 124, 19);
    ink1(C_WHITE);
    switch (what) {
    case SAY_CHOOSE:
        small(22, 8, W(YOUR_1));
        small(40, 17, W(YOUR_2));
        break;
    case SAY_NO_MORE:
        ink1(C_RED0);
        gap = 2;
        text(FONT_SMALL, 6, 8, W(NO_MORE_1));
        text(FONT_SMALL, 18, 17, W(NO_MORE_2));
        break;
    case SAY_SMALL:
        ink1(C_RED0);
        gap = 2;
        text(FONT_SMALL, 4, 13, W(SMALL));
        break;
    case SAY_BOOKED:
        ink(C_GREEN0, C_GREEN0, C_GREEN1);
        gap = 4;
        text(FONT_BIG, 22, 15, W(BOOKED));
    }
    if (shown) {
        show(0, 0, 124, 19);
    } else {
        show_all();
        shown = 1;
    }
}

/* --- the instruments ----------------------------------------------------------------*/

/* Where the needle and the numbers of the dial are, for a speed of 5 km/h each:
 * 32 steps of an arc. 40 pixels from the middle. */
static const int8_t needle_x[33] = { -37, -36, -34, -32, -30, -28, -25, -22, -19, -16, -14, -11, -8, -5, -3, -1, 0, 1, 3, 5,
                                     8, 11, 14, 16, 19, 22, 25, 28, 30, 32, 34, 36, 37 };
static const uint8_t needle_y[33] = { 15, 18, 20, 23, 26, 28, 31, 33, 35, 36, 38, 39, 39, 40, 40, 40, 40, 40, 40, 40,
                                      39, 39, 38, 36, 35, 33, 31, 28, 26, 23, 20, 18, 15 };

#define DIAL_X 60
#define DIAL_Y 98

static void needle_draw(void)
{
    uint8_t n = g.speed > 32 ? 32 : g.speed;

    part_load(PAGE_DIAL, 14, 54, 92, 48, 89);
    line(DIAL_X, DIAL_Y, DIAL_X + needle_x[n], DIAL_Y - needle_y[n], C_RED0, C_RED1);
    fill(DIAL_X - 4, DIAL_Y - 3, 9, 7, C_FAINT);
    fill(DIAL_X - 3, DIAL_Y - 4, 7, 7, C_PALE);
    show(14, 54, 92, 48);
}

static void fuel_draw(void)
{
    const uint8_t *f = vehicle_fuel(g.vehicle);
    uint16_t w = (uint16_t)g.fuel * f[0] / f[1];
    uint8_t c = g.fuel <= f[2] ? C_RED1 : C_AMBER1;

    if (w > 96)
        w = 96;
    fill(7, 151, 106, 10, C_BLACK);
    fill(12, 152, 96, 8, C_INK);
    if (w) {
        fill(12, 152, w, 8, c);
        fill(12, 152, w, 2, g.fuel <= f[2] ? C_RED0 : C_AMBER0);
    }
    show(6, 150, 108, 12);
}

static void km_draw(void)
{
    uint8_t n;

    n = 6;
    do {
        --n;
        figures[n] = '0' + g.digits[5 - n];
    } while (n);
    fill(14, 118, 68, 13, C_BLACK);
    ink(C_AMBER0, C_AMBER0, C_AMBER1);
    gap = 4;
    text(FONT_BIG, 16, 129, figures, 6);
    show(14, 118, 68, 13);
}

static void clock_draw(void)
{
    if (screen == DRIVE || screen == HIRE) {
        uint8_t x = screen == HIRE ? 60 : 56, y = screen == HIRE ? 173 : 171;

        fill(x, y, screen == HIRE ? 54 : 58, 16, C_BLACK);
        ink(C_AMBER0, C_AMBER0, C_AMBER1);
        gap = 4;
        time(FONT_BIG, x + 3, y + 13, g.hour, g.minute);
        show(x, y, 58, 16);
    } else if (screen == ACCOUNT) {
        wipe(196, 1, 60, 10);
        gold();
        gap = 3;
        time(FONT_SMALL, 206, 9, g.hour, g.minute);
        show(196, 1, 60, 10);
    } else if (screen == SCENE && scene_clock) {
        /* time goes by at the pump, and while the car is repaired */
        wipe(scene_clock, 3, 42, 12);
        ink1(scene_ground ? C_INK : C_AMBER0);
        gap = 3;
        time(FONT_SMALL, scene_clock + 2, 13, g.hour, g.minute);
        show(scene_clock, 3, 42, 12);
    }
}

void view_clock(void) { late |= LATE_CLOCK; }
void view_speed(void) { late |= LATE_SPEED; }
void view_fuel(void)  { late |= LATE_FUEL; }
void view_car(void)   { late |= LATE_FUEL | LATE_KM; }

/* What is on the view through the windscreen. */
static uint8_t sign_kind;
#define SIGN_NONE   0
#define SIGN_ROAD   1
#define SIGN_LIMIT  2
static uint8_t sign_road, sign_more;

/* The road that the player can take, in a town. */
static void road_draw(void)
{
    const uint8_t *s = ROAD_NAME(sign_road);

    picture(*s == 'M' ? OWN_DRIVE_SIGN_MOTORWAY : OWN_DRIVE_SIGN_ROAD, 6, 7);
    ink1(C_WHITE);
    gap = 3;
    text(FONT_BIG, s[2] == ' ' ? 19 : 14, 26, s, 3);
    if (sign_more) {
        fill(63, 3, 48, 34, C_INK);
        ink1(C_WHITE);
        small(66, 12, W(ROAD_1));
        small(66, 23, W(ROAD_2));
        small(66, 34, W(ROAD_3));
    }
}

/* The limit on this road, and the reason for it. */
static void limit_draw(void)
{
    const uint8_t *s;
    uint8_t n;

    if (g.kind == NONE) {
        picture(OWN_DRIVE_NATIONAL, 8, 8);
        return;
    }
    picture(OWN_DRIVE_LIMIT, 8, 8);
    ink1(C_BLACK);
    gap = 1;
    s = number(g.limit * 5, 3, 0);
    text(FONT_BIG, g.limit >= 20 ? 11 : 14, 27, s, 3);
    n = *HAZARD_SHAPE(g.kind);
    picture(n == 1 ? OWN_DRIVE_DANGER : n == 2 ? OWN_DRIVE_SLIPPERY : OWN_DRIVE_WORKS, 66, 2);
    fill(48, 32, 69, 12, C_INK);
    ink1(C_WHITE);
    gap = 2;
    text(FONT_SMALL, 52, 41, HAZARD_SIGN(g.kind), 9);
}

static void sign_draw(void)
{
    if (sign_kind == SIGN_ROAD)
        road_draw();
    else if (sign_kind == SIGN_LIMIT)
        limit_draw();
}

static void sign_show(void)
{
    if (screen != DRIVE || stale)
        return;
    picture_top(OWN_DRIVE_SCREEN, 0, 0, 48);    /* its map part goes too */
    part_load(PAGE_MAP, MAP_X, 0, 136, 48, 60);
    sign_draw();
    show(0, 0, 120, 48);
}

/* The whole driving screen, as the state is now. */
static void drive_draw(void)
{
    static const uint8_t at[9][2] = { { 25, 86 }, { 27, 77 }, { 33, 70 }, { 43, 65 }, { 55, 62 }, { 66, 65 }, { 76, 71 },
                                      { 81, 78 }, { 84, 87 } };
    uint8_t n;

    leave();
    stale = 0;
    picture(OWN_DRIVE_SCREEN, 0, 0);
    ink1(C_WHITE);
    gap = 1;
    for (n = 0; n < 9; ++n)
        text(FONT_TINY, at[n][0], at[n][1], number(n * 20, 3, 0), 3);
    ink1(C_PALE);
    gap = 3;
    text(FONT_SMALL, 48, 84, W(KM_H));
    part_save(PAGE_DIAL, 14, 54, 92, 48, 89);
    ink1(C_WHITE);
    small(13, 115, W(DISTANCE));
    small(88, 129, W(KM));
    small(18, 146, W(FUEL));
    gold();
    gap = 3;
    text(FONT_BIG, 7, 185, W(TIME));
    sign_draw();
    late = 0;
    clock_draw();
    needle_draw();
    fuel_draw();
    km_draw();
    map_load();
    if (lit_road != NONE)
        road_line(lit_road, C_CHOICE, C_CHOICE_EDGE);
    show_all();
    shown = 1;
    map_show();
}

void view_drive(void)
{
    screen = DRIVE;
    stale = 1;
    shown = 0;
    sign_kind = SIGN_NONE;
    lit_road = g.in_town ? NONE : g.road;
    car_x = (uint16_t)g.x << 4;
    car_y = (uint16_t)(191 - g.y) << 4;
}

/* After an event. The sign and the road are as they were. */
static void view_drive_again(void)
{
    screen = DRIVE;
    stale = 1;
    shown = 0;
}

void view_town(void)
{
    lit_road = NONE;
    sprites[0].on = 0;
    if (screen == DRIVE)
        map_show();
}

void view_sign(uint8_t road, uint8_t more)
{
    lit_road = road;
    sign_kind = SIGN_ROAD;
    sign_road = road;
    sign_more = more;
    sign_show();
    if (screen == DRIVE)
        map_show();
}

void view_leave(void)
{
    car_x = (uint16_t)g.x << 4;
    car_y = (uint16_t)(191 - g.y) << 4;
    lit_road = g.road;
    map_show();
}

void view_limit(void)
{
    sign_kind = SIGN_LIMIT;
    sign_show();
}

/* --- events ---------------------------------------------------------------------*/

/* The pictures, and where their words go: the left end and the first line, the
 * pixels from line to line, 1 for dark words, and where the time goes. */
typedef struct {
    uint8_t picture, x, y, step, ground, clock;
} scene_t;

static const scene_t scenes[] = {
    { OWN_DELIVERED,    8,   14, 13, 1, 0 },
    { OWN_COLLECTED,    8,   14, 13, 0, 0 },
    { OWN_LATE_DELIVER, 92,  74, 13, 0, 0 },
    { OWN_LATE_COLLECT, 8,   12, 12, 0, 0 },
    { OWN_NO_ROOM,      6,   146, 12, 1, 0 },
    { OWN_PETROL,       10,  16, 15, 0, 142 },
    { OWN_PETROL,       10,  16, 15, 0, 142 },
    { OWN_CRASH,        136, 24, 12, 0, 0 },
    { OWN_BREAKDOWN,    8,   14, 13, 1, 118 },
    { OWN_POLICE,       68,  12, 11, 0, 0 },
    { OWN_CLOSED,       116, 20, 18, 0, 0 },
    { OWN_TRAFFIC,      8,   142, 11, 0, 0 },
    { OWN_YEAR,         14,  18, 12, 0, 0 },
    { OWN_RICH,         8,   13, 11, 1, 0 },
    { OWN_JAIL,         0,   0,  0, 0, 0 },
};
#define SCENE_YEAR  12
#define SCENE_RICH  13
#define SCENE_JAIL  14

static const scene_t *scene;
static uint8_t scene_y;                 /* the next line */

static void scene_ink(uint8_t strong)
{
    if (scene->ground)
        ink1(strong ? C_RED2 : C_INK);
    else if (strong)
        gold();
    else
        ink1(C_WHITE);
}

static void scene_open(uint8_t n)
{
    const scene_t *old = screen == SCENE ? scene : 0;

    scene = scenes + n;
    if (!old || old->picture != scene->picture) {
        leave();
        screen = SCENE;
        picture(scene->picture, 0, 0);
    } else {
        /* the next words on the same picture */
        wipe(scene->x - 4, scene->y - 11, n == NEWS_TRAFFIC ? 132 : 110, n == NEWS_TRAFFIC ? 60 : 34);
    }
    scene_y = scene->y;
    scene_ground = scene->ground;
    scene_clock = 0;
    scene_ink(0);
    gap = 3;
}

static void scene_show(void)
{
    if (shown) {
        show(scene->x - 4, scene->y - 11, 132, 60);
    } else {
        show_all();
        shown = 1;
    }
}

static void say(const uint8_t *s, uint8_t n)
{
    text(FONT_SMALL, scene->x, scene_y, s, n);
    scene_y += scene->step;
}

static const uint8_t *item_line(const job_t *j, uint8_t line)
{
    static uint8_t name[22];

    if (!line) {
        memcpy(name, ITEM_NAME(j->item), 22);
        if (j->count != 1) {
            number(j->count, 2, ' ');
            name[0] = figures[0];
            name[1] = figures[1];
        }
        return name;
    }
    return name + 11;
}

/* A line of an item without the spaces in front. Returns 0 for an empty one. */
static uint8_t item_text(uint8_t x, uint8_t y, const job_t *j, uint8_t line)
{
    const uint8_t *s = item_line(j, line);
    uint8_t n = 11;

    while (n && *s == ' ') {
        ++s;
        --n;
    }
    if (n)
        text(FONT_SMALL, x, y, s, n);
    return n;
}

static void say_item(const job_t *j)
{
    uint8_t n;

    scene_ink(1);
    for (n = 0; n < 2; ++n)
        if (item_text(scene->x, scene_y, j, n))
            scene_y += scene->step;
    scene_ink(0);
}

static void say_town(const uint8_t *s, uint8_t n, uint8_t town)
{
    n = text(FONT_SMALL, scene->x, scene_y, s, n);
    text(FONT_SMALL, n + 3, scene_y, TOWN_NAME(town), 10);
}

void view_news(uint8_t what, uint8_t arg)
{
    const job_t *j = g.booked + arg;
    const hazard_t *h = g.hazard + arg;
    uint8_t x, n;

    if (what == NEWS_NONE) {
        view_drive_again();
        return;
    }
    scene_open(what);
    switch (what) {
    case NEWS_DELIVERED:
        say(W(DELIVERED));
        say_item(j);
        say_town(W(AT), j->to);
        break;
    case NEWS_COLLECTED:
        say(W(COLLECTED));
        say_item(j);
        say_town(W(AT), j->from);
        break;
    case NEWS_LATE_DELIVER:
        gap = 2;
        say(W(LATE_1));
        say_item(j);
        say_town(W(TO), j->to);
        break;
    case NEWS_LATE_COLLECT:
        say(W(LATE_2));
        say_item(j);
        say_town(W(FROM), j->from);
        break;
    case NEWS_NO_ROOM:
        say(W(UNABLE));
        say_item(j);
        say(W(OVERLOAD));
        break;
    case NEWS_PETROL:
        gold();
        gap = 4;
        say(W(FILL_1));
        say(W(FILL_2));
        if (arg)
            scene_clock = scene->clock;
        break;
    case NEWS_FULL:
        ink(C_GREEN0, C_GREEN0, C_GREEN1);
        gap = 5;
        text(FONT_BIG, scene->x + 4, scene_y + 9, W(FULL));
        scene_clock = scene->clock;
        break;
    case NEWS_CRASH:
        gap = 5;
        bold(FONT_BIG, scene->x, scene_y, W(CRASHED), C_RED0, C_RED1, C_RED1);
        break;
    case NEWS_DELAY:
        say(W(BROKEN_1));
        say(W(BROKEN_2));
        say(W(BROKEN_3));
        say(W(BROKEN_4));
        scene_clock = scene->clock;
        break;
    case NEWS_POLICE:
        say(W(POLICE_1));
        say(W(POLICE_2));
        say(W(POLICE_3));
        gold();
        x = text(FONT_SMALL, scene->x, scene_y, number(g.limit * 5, 3, 0), 3);
        text(FONT_SMALL, x, scene_y, W(POLICE_4));
        scene_y += scene->step;
        ink1(C_WHITE);
        say(W(POLICE_5));
        break;
    case NEWS_TOO_DANGEROUS:
        ink(C_RED0, C_RED0, C_RED0);
        say(W(BUSINESS));
        say(W(DANGEROUS));
        break;
    case NEWS_TRAFFIC:
        gold();
        say(HAZARD_NAME(h->kind), 15);
        ink1(C_WHITE);
        say(W(REDUCE_1));
        x = text(FONT_SMALL, scene->x, scene_y, W(REDUCE_2));
        x = text(FONT_SMALL, x + 3, scene_y, number(h->limit * 5, 3, 0), 3);
        text(FONT_SMALL, x, scene_y, W(REDUCE_3));
        scene_y += scene->step;
        x = text(FONT_SMALL, scene->x, scene_y, W(ON_THE));
        x = text(FONT_SMALL, x + 3, scene_y, ROAD_NAME(h->road), 3);
        text(FONT_SMALL, x + 3, scene_y, ROAD_PART(h->road), 7);
        scene_y += scene->step;
        x = text(FONT_SMALL, scene->x, scene_y, W(FOR));
        n = h->minutes;
        text(FONT_SMALL, x + 3, scene_y, HAZARD_TIME(n <= 30 ? 0 : n <= 90 ? 1 : n <= 150 ? 2 : n <= 210 ? 3 : 4), 12);
        break;
    }
    if (scene_clock)
        clock_draw();
    scene_show();
}

/* --- contracts --------------------------------------------------------------------*/

static uint8_t list_first;
static uint8_t rows_flat[2];            /* the two tones of the paper */

static void when(uint8_t x, uint8_t y, const when_t *t)
{
    gap = 2;
    x = time(FONT_SMALL, x, y, t->hour, t->minute);
    x = text(FONT_SMALL, x + 4, y, MONTH_NAME(t->month), 3);
    text(FONT_SMALL, 206, y, number(t->date, 2, ' '), 2);
}

/* A contract in row n. lit: the player is at it. */
static void job_row(uint8_t n, const job_t *j, uint8_t lit, uint8_t dim, const uint8_t *mark)
{
    uint8_t y = 24 + n * 28, c;

    fill(4, y, 247, 27, lit ? C_GOLD0 : rows_flat[n & 1]);
    c = j->vehicle;
    fill(4, y, 5, 27, c == 0 ? C_RED1 : c == 1 ? C_GREEN1 : c == 2 ? C_BLUE1 : C_GOLD2);
    c = dim ? C_FAINT : C_INK;
    ink1(c);
    gap = 2;
    item_text(13, y + 11, j, 0);
    item_text(13, y + 22, j, 1);
    text(FONT_SMALL, 85, y + 11, TOWN_NAME(j->from), 10);
    text(FONT_SMALL, 85, y + 22, TOWN_NAME(j->to), 10);
    when(150, y + 11, &j->collect);
    when(150, y + 22, &j->deliver);
    gap = 1;
    c = text(FONT_SMALL, 224, y + 11, W(POUND));
    c = text(FONT_SMALL, c, y + 11, number(j->fee, 2, ' '), 2);
    text(FONT_SMALL, c, y + 11, W(X_0));
    if (mark) {
        ink(C_RED1, C_RED1, C_RED2);
        text(FONT_BIG, 234, y + 25, mark, 1);
    }
}

static void list_open(const uint8_t *s, uint8_t n)
{
    leave();
    screen = LIST;
    late = 0;
    picture(OWN_CONTRACTS_SCREEN, 0, 0);
    rows_flat[0] = *canvas_at(20, 36);
    rows_flat[1] = *canvas_at(20, 64);
    ink1(C_WHITE);
    gap = 2;
    text(FONT_SMALL, 7, 15, s, n);
    gold();
    n = text(FONT_SMALL, 117, 15, MONTH_NAME(g.month), 3);
    text(FONT_SMALL, n, 15, number(g.date, 2, ' '), 2);
    time(FONT_SMALL, 164, 15, g.hour, g.minute);
}

static uint8_t open_count;

/* The mark of a contract that is booked: the first letter of that word. */
static void open_row(uint8_t n, uint8_t lit)
{
    const job_t *j = g.open + n;
    uint8_t taken = j->flags & JOB_TAKEN;

    job_row(n - list_first, j, lit, taken, taken ? ORIG(AT_BOOKED) : 0);
}

void view_open(uint8_t first, uint8_t count)
{
    uint8_t n, x;

    list_open(W(OPEN));
    list_first = first;
    open_count = count;
    ink1(C_WHITE);
    x = text(FONT_SMALL, 210, 15, W(PAGE));
    text(FONT_SMALL, x + 3, 15, number(first ? 2 : 1, 1, '0'), 1);
    for (n = 0; n < count; ++n)
        open_row(first + n, 0);
    show_all();
}

void view_open_mark(uint8_t n, uint8_t on)
{
    if (n < list_first || n >= list_first + open_count)
        return;
    open_row(n, on);
    show(4, 24 + (n - list_first) * 28, 247, 27);
}

void view_open_taken(uint8_t n)
{
    view_open_mark(n, 1);
}

void view_booked(void)
{
    uint8_t n;
    const job_t *j = g.booked;

    list_open(W(YOURS));
    for (n = 0; n < g.bookeds; ++n, ++j)
        /* L: late. C: collected, the first letter of that word */
        job_row(n, j, 0, 0, j->to_deliver < 0 ? ORIG(AT_MARK_LATE) : j->flags & JOB_ABOARD ? ORIG(AT_COLLECTED) : 0);
    show_all();
}

/* --- the account ------------------------------------------------------------------*/

static void money_draw(void)
{
    uint16_t n = g.balance < 0 ? -g.balance : g.balance;
    uint8_t coins, sacks, bars, i;

    /* 1 to 10 of a kind before there is one of the next */
    coins = n ? (n - 1) % 10 + 1 : 0;
    n = (n - coins) / 10;
    sacks = n ? (n - 1) % 10 + 1 : 0;
    n = (n - sacks) / 10;
    bars = n ? (n - 1) % 10 + 1 : 0;
    n = (n - bars) / 10;
    picture(g.balance < 0 ? OWN_ACCOUNT_MAT_DEBT : OWN_ACCOUNT_MAT_CREDIT, 4, 16);
    for (i = 0; i < bars; ++i)
        picture(OWN_ACCOUNT_BAR, i < 5 ? 10 : 43, 101 - (i < 5 ? i : i - 5) * 13);
    for (i = 0; i < sacks; ++i)
        picture(OWN_ACCOUNT_SACK, i < 5 ? 77 : 102, 97 - (i < 5 ? i : i - 5) * 18);
    for (i = 0; i < coins; ++i)
        picture(OWN_ACCOUNT_COIN, 128, 106 - i * 7);
    wipe(163, 122, 86, 11);
    if (n) {
        gold();
        gap = 3;
        i = text(FONT_SMALL, 166, 131, W(PLUS));
        i = text(FONT_SMALL, i, 131, number(n, 1, '0'), 1);
        text(FONT_SMALL, i, 131, W(ZEROS));
    }
}

static void date_draw(void)
{
    uint8_t x;

    wipe(0, 1, 196, 10);
    ink1(C_WHITE);
    small(8, 9, DAY_NAME(g.weekday), 9);
    gap = 3;
    small(84, 9, MONTH_NAME(g.month), 9);
    x = 156;
    text(FONT_SMALL, x, 9, number(g.date, 2, 0), 2);
}

/* The figures of a count, without the zeros in front. */
static uint8_t count_text(uint8_t font, uint8_t x, uint8_t y, const uint8_t *digits, uint8_t n)
{
    uint8_t i, on = 0, left = n, c;

    for (i = 0; left; ++i) {
        c = digits[--left];
        on |= c;
        figures[i] = on || !left ? c + '0' : 0;
    }
    return text(font, x, y, figures, n);
}

void view_account(void)
{
    uint8_t x;

    leave();
    screen = ACCOUNT;
    late = 0;
    if (g.contracts) {
        picture(OWN_ACCOUNT_SCREEN, 0, 0);
        money_draw();
        date_draw();
        clock_draw();
        ink1(C_INK);
        small(16, 138, W(SUM_KM));
        small(16, 169, W(SUM_FUEL));
        ink(C_BLUE1, C_BLUE1, C_BLUE2);
        gap = 3;
        x = count_text(FONT_SMALL, 40, 150, g.digits, 6);
        text(FONT_SMALL, x + 6, 150, W(KM));
        x = count_text(FONT_SMALL, 40, 181, g.litres, 4);
        text(FONT_SMALL, x + 6, 181, W(LITRES));
    } else {
        picture(OWN_TOTALS, 0, 0);
        gap = 4;
        ink(C_BLUE0, C_BLUE0, C_BLUE1);
        text(FONT_BIG, 14, 22, W(SUM_KM));
        ink(C_GREEN0, C_GREEN0, C_GREEN1);
        text(FONT_BIG, 14, 64, W(SUM_FUEL));
        gold();
        x = count_text(FONT_BIG, 60, 42, g.digits, 6);
        text(FONT_BIG, x + 8, 42, W(KM));
        x = count_text(FONT_BIG, 60, 84, g.litres, 4);
        text(FONT_BIG, x + 8, 84, W(LITRES));
    }
    show_all();
}

void view_pay(uint8_t what, uint8_t amount)
{
    static const uint8_t lines[8] = { 0, 1, 1, 0, 1, 2, 4, 5 };
    uint8_t y = 30 + lines[what] * 16;

    if (what == PAY_PETROL && !g.hire)
        y = 30;
    wipe(164, y - 9, 85, 11);
    ink1(C_INK);
    switch (what) {
    case PAY_FEE:     small(166, y, W(FEE)); break;
    case PAY_BONUS:   small(166, y, W(BONUS)); break;
    case PAY_PENALTY: small(166, y, W(PENALTY)); break;
    case PAY_HIRE:    small(166, y, W(HIRE)); break;
    case PAY_FINES:   small(166, y, W(FINES)); break;
    case PAY_REPAIRS: small(166, y, W(REPAIRS)); break;
    case PAY_PETROL:  small(166, y, W(PETROL)); break;
    default:
        wipe(164, y - 18, 85, 9);
        small(166, y - 9, W(NIGHT_1));
        small(166, y, W(NIGHT_2));
        show(164, y - 18, 85, 9);
    }
    if (what == PAY_FEE || what == PAY_BONUS)
        ink1(C_GREEN2);
    else
        ink1(C_RED2);
    money(218, y, amount);
    show(164, y - 9, 85, 11);
}

void view_balance(void)
{
    money_draw();
    show(4, 16, 152, 104);
    show(163, 122, 86, 11);
}

void view_date(void)
{
    date_draw();
    show(0, 1, 196, 10);
}

void view_end(uint8_t what)
{
    if (what == END_YEAR_PLAIN || what == END_YEAR) {
        scene_open(SCENE_YEAR);
        gold();
        say(W(YEAR));
    } else if (what == END_JAIL) {
        scene_open(SCENE_JAIL);
    } else {
        scene_open(SCENE_RICH);
        scene_ink(1);
        say(W(RICH_1));
        scene_ink(0);
        say(W(RICH_2));
        say(W(RICH_3));
        say(W(RICH_4));
        say(W(RICH_5));
    }
    scene_show();
}
