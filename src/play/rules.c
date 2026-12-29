/* The rules: random numbers, contracts, hazards, the clock and the road.
 * docs/map.md has the formulas. */
#include <stdint.h>
#include <string.h>

#include "rules.h"

#define T_VALUE      ORIG(0xA387)   /* for each item: 1 to 5 */
#define T_WEIGHT     ORIG(0xA3E7)
#define T_LOAD       ORIG(0xA4CF)   /* for each vehicle */
#define T_TANK       ORIG(0xA4D3)
#define T_FUEL       ORIG(0xA4D7)
#define T_TOP        ORIG(0xA4EB)
#define T_COST       ORIG(0xA4EF)
#define T_BURN       ORIG(0xA4F3)   /* 32 speeds for each vehicle */
#define T_TOWN_XY    ORIG(0xA6BD)
#define T_TOWN_ROADS ORIG(0xA6DB)
#define T_KM         ORIG(0xA726)   /* 15 x 15 words */
#define T_MONTH      ORIG(0xA954)   /* days in a month, plus 1 */
#define T_ROAD       ORIG(0xA9DB)   /* the two towns */
#define T_HAZARD     ORIG(0xAD23)   /* 7 bytes for each kind */

#define DAY_START 7
#define DAY_END   19

game_t g;

void chance_start(uint16_t seed)
{
    g.seed = seed;
}

uint8_t chance(uint8_t from, uint8_t to)
{
    uint8_t r;

    do {
        g.seed = g.seed * 75 - 1;
        r = (uint8_t)(g.seed >> 8) ^ (uint8_t)g.seed;
    } while (r >= to || r < from);
    return r;
}

/* --- the clock --------------------------------------------------------------*/

typedef struct {
    when_t t;
    uint8_t weekday;
} moment_t;

static moment_t m;

static void moment_now(void)
{
    m.t.month = g.month;
    m.t.date = g.date;
    m.t.hour = g.hour;
    m.t.minute = g.minute;
    m.weekday = g.weekday;
}

/* The next day of a week with that many days: 7, or 5 with no weekend. */
static void day_add(uint8_t week)
{
    uint8_t days;

    ++m.t.date;
    if (++m.weekday >= week) {
        m.weekday = 0;
        if (week == 5)
            m.t.date += 2;
    }
    days = T_MONTH[m.t.month];
    if (m.t.date >= days) {
        m.t.date = m.t.date - days + 1;
        ++m.t.month;
    }
}

/* An hour later in a working day. */
static void work_hour_add(void)
{
    if (++m.t.hour >= DAY_END) {
        m.t.hour = DAY_START;
        day_add(5);
    }
}

uint8_t clock_minute(void)
{
    if (++g.minute < 60)
        return 0;
    moment_now();
    m.t.minute = 0;
    if (++m.t.hour >= 24) {
        m.t.hour = 0;
        day_add(g.contracts ? 7 : 5);           /* no weekends without contracts */
        if (m.t.month == 12) {
            g.minute = 59;
            return CLOCK_YEAR;
        }
    }
    g.month = m.t.month;
    g.date = m.t.date;
    g.hour = m.t.hour;
    g.minute = 0;
    g.weekday = m.weekday;
    return CLOCK_HOUR;
}

/* --- contracts --------------------------------------------------------------*/

static job_t job;

static uint8_t earlier(const when_t *a, const when_t *b)
{
    uint8_t n = 4;
    const uint8_t *p = (const uint8_t *)a, *q = (const uint8_t *)b;

    do {
        if (*p != *q)
            return *p < *q;
        ++p;
        ++q;
    } while (--n);
    return 1;           /* the same: the new one goes first */
}

/* Puts `job` in a list, in the order of the time to collect. */
static void job_insert(job_t *list, uint8_t count)
{
    job_t *p = list;
    uint8_t n = count;

    while (n && !earlier(&job.collect, &p->collect)) {
        ++p;
        --n;
    }
    if (n)
        memmove(p + 1, p, n * sizeof(job_t));
    memcpy(p, &job, sizeof(job_t));
}

void job_make(uint8_t vehicle, uint8_t flags)
{
    uint8_t r, i, value, hours, half, wait, left;
    uint8_t load = T_LOAD[vehicle];
    uint16_t km, start, span;

    g.later = flags;
    job.flags = flags;
    job.vehicle = vehicle;
    for (;;) {
        if (chance(0, 30) < 16) {
            /* One of the things that fill the vehicle. */
            i = chance(0, 32) + 64;
            r = T_WEIGHT[i];
            if (load < r)
                continue;
            job.count = load / r;
            job.weight = job.count * r;
        } else {
            i = chance(0, 16) + (vehicle << 4);
            job.count = 1;
            job.weight = T_WEIGHT[i];
        }
        break;
    }
    job.item = i;
    do {
        job.from = chance(0, 15);
        job.to = chance(0, 15);
    } while (job.to == job.from);

    km = T_KM[2 * (job.to * 15 + job.from)] | (T_KM[2 * (job.to * 15 + job.from) + 1] << 8);
    value = T_VALUE[i];
    r = value * 12;
    hours = (uint8_t)(km / r);
    left = (uint8_t)(km % r);
    if (!hours) {
        hours = 1;
        left = 0;
    }
    half = (r >> 1) < left ? 30 : 0;
    job.fee = value * 5 + (hours < 7 ? 25 : hours < 13 ? 15 : 5);

    r = chance(0, 13);
    wait = (r < value ? r : r - value) + 1;
    moment_now();
    i = wait;
    do {
        work_hour_add();
    } while (--i);
    if (flags) {
        day_add(5);
        wait += 12;
    }
    if (m.t.month == 12)
        return;                     /* no contract goes into the next year */
    m.t.minute = 0;
    job.collect = m.t;
    start = (uint16_t)(wait - 1) * 60 + (60 - g.minute);
    i = hours;
    do {
        work_hour_add();
    } while (--i);
    if (m.t.month == 12)
        return;
    m.t.minute = m.t.month;         /* a fault of the original: not `half` */
    job.deliver = m.t;
    span = (uint16_t)hours * 60 + half;
    job.to_collect = start;
    job.to_deliver = start + span;
    job_insert(g.open, g.opens);
    ++g.opens;
}

void jobs_start(void)
{
    uint8_t n, v;

    g.opens = g.bookeds = 0;
    for (n = 0; n < 3; ++n)
        for (v = 0; v < 4; ++v)
            job_make(v, n == 2 ? JOB_LATER : 0);
}

void job_book(uint8_t n)
{
    job_t *p = g.open + n;

    memcpy(&job, p, sizeof(job_t));
    job.flags = n;
    job_insert(g.booked, g.bookeds);
    ++g.bookeds;
    p->flags |= JOB_TAKEN;
    ++g.takens;
}

void job_drop(uint8_t n)
{
    --g.bookeds;
    if (n < g.bookeds)
        memmove(g.booked + n, g.booked + n + 1, (g.bookeds - n) * sizeof(job_t));
}

/* --- hazards ---------------------------------------------------------------*/

/* A range can go over the end of the year or of the day. Kind 7 never fits:
 * a fault of the original, which so has no holiday traffic. */
static uint8_t fits(uint8_t kind, uint8_t v, const uint8_t *range)
{
    return kind != 7 && (v >= range[0] || v <= range[1]);
}

static void hazard_make(hazard_t *h)
{
    uint8_t r, i;
    const uint8_t *t;

again:
    r = chance(0, 20);
    for (i = 0; i < 4; ++i)
        if (g.hazard[i].road == r)
            goto again;
    h->road = r;
    do {
        r = chance(0, 10);
        t = T_HAZARD + r * 7;
    } while (!fits(r, g.month, t) || !fits(r, g.hour, t + 2));
    h->kind = r;
    h->minutes = chance(30, t[4]);
    h->limit = chance(t[5], t[6]);
}

void hazards_start(void)
{
    uint8_t i;

    for (i = 0; i < 4; ++i)
        hazard_make(g.hazard + i);
}

void hazards_minute(void)
{
    uint8_t i;

    for (i = 0; i < 4; ++i)
        if (!--g.hazard[i].minutes)
            hazard_make(g.hazard + i);
}

/* --- the road ---------------------------------------------------------------*/

void slack_set(void)
{
    g.slack = chance(0, 2);
    if (g.later)
        g.slack = -g.slack;
}

const uint8_t *town_roads(uint8_t town)
{
    return T_TOWN_ROADS + town * 5;
}

uint8_t vehicle_load(uint8_t v) { return T_LOAD[v]; }
uint8_t vehicle_tank(uint8_t v) { return T_TANK[v]; }
uint8_t vehicle_top(uint8_t v) { return T_TOP[v]; }
uint8_t vehicle_cost(uint8_t v) { return T_COST[v]; }
const uint8_t *vehicle_fuel(uint8_t v) { return T_FUEL + v * 5; }

static uint8_t span(uint8_t from, uint8_t to)
{
    return to >= from ? to - from : (from - to) | 0x80;
}

void road_take(uint8_t road)
{
    const uint8_t *r = T_ROAD + road * 2, *a, *b;

    g.road = road;
    g.dest = g.town == r[1] ? r[0] : r[1];
    b = T_KM + 2 * (r[1] * 15 + r[0]);
    g.length = b[0] | (b[1] << 8);
    g.left = g.length;
    a = T_TOWN_XY + g.town * 2;
    b = T_TOWN_XY + g.dest * 2;
    g.x = a[0];
    g.y = a[1];
    g.dx = span(a[0], b[0]);
    g.dy = span(a[1], b[1]);
    g.part_x = g.part_y = 0;
    g.in_town = g.may_hire = 0;
}

void road_limit(void)
{
    uint8_t i;

    g.kind = NONE;
    g.limit = LIMIT_ROAD;
    if (g.hazards)
        for (i = 0; i < 4; ++i)
            if (g.hazard[i].road == g.road) {
                g.kind = g.hazard[i].kind;
                g.limit = g.hazard[i].limit;
                break;
            }
}

static void count_add(uint8_t *digits, uint8_t n, uint8_t add)
{
    do {
        add += *digits;
        *digits++ = add % 10;
        add /= 10;
    } while (--n);
}

/* The pixels for km of a road, with the rest kept in *part. */
static uint8_t pixels(uint8_t d, uint8_t km, uint16_t *part)
{
    uint8_t n = 0;

    *part += (uint16_t)(d & 0x7F) * km;
    while (*part >= g.length) {
        *part -= g.length;
        ++n;
    }
    return n;
}

void move_minute(void)
{
    uint8_t km, t;
    uint16_t burn;

    if (!g.speed)
        return;
    t = g.speed + g.twelfths;
    km = t / 12;
    g.twelfths = t % 12;
    /* No farther than the town. A car can already be past it, when the player
     * looked at another screen in the minute of its arrival. */
    if ((uint16_t)g.left <= km) {
        burn = g.left;
        g.left -= km;
        km = burn;
        g.twelfths = 0;
    } else {
        g.left -= km;
    }
    count_add(g.digits, 6, km);
    burn = (uint16_t)g.fuel_part + T_BURN[g.vehicle * 32 + g.speed - 1];
    g.fuel_part = (uint8_t)burn;
    t = burn >> 8;
    if (t) {
        g.fuel -= t;
        count_add(g.litres, 4, t);
    }
    if (km) {
        t = pixels(g.dx, km, &g.part_x);
        g.x = g.dx & 0x80 ? g.x - t : g.x + t;
        t = pixels(g.dy, km, &g.part_y);
        g.y = g.dy & 0x80 ? g.y - t : g.y + t;
    }
}
