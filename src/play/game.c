/* The course of the game: which screen comes when, what each key does, and
 * the money. docs/map.md has the rules. */
#include <stdint.h>
#include <string.h>
#include <setjmp.h>

#include "rules.h"
#include "view.h"

/* The pace of the original, in milliseconds. */
#define MS_MINUTE   345     /* a minute of the game */
#define MS_QUICK    32      /* after key 7, and while a delay goes by */
#define MS_FILL     200     /* a minute at the pump */
#define MS_SPEED    105     /* 5 km/h more or less */
#define MS_NIGHT    13      /* a minute of the night */
#define MS_PAY      290     /* 10 pounds */
#define MS_FULL     400
#define MS_ACCOUNT  490

/* A balance in 10 pounds: the end of the game when it goes past one of these. */
#define RICH        10110
#define JAIL        (-610)

/* Why the account opens. */
#define FOR_VIEW      0
#define FOR_NIGHT     1
#define FOR_PETROL    2
#define FOR_DELIVERY  3
#define FOR_PENALTY   4

#define PACE_NORMAL  0
#define PACE_FILL    1
#define PACE_DELAY   2

#ifdef HOST
void replay_minute(void);
#endif

static jmp_buf desk;            /* back to the choice of a screen, with a key */
static uint8_t pace;
static uint8_t held_key;        /* the last answer: the choice of a road takes it too */
static uint8_t last_kind;       /* the hazard that the sign shows */

static uint8_t ask(void)
{
    do {
        held_key = key_wait();
    } while (held_key == '2' || held_key == '3');   /* the speed: no answer */
    return held_key;
}

static void go(uint8_t key)
{
    longjmp(desk, key);
}

static void game_over(void)
{
    g.over = 1;
    for (;;)
        ask();
}

static uint8_t is_desk_key(uint8_t k)
{
    return g.contracts && (k == '0' || k == '9');
}

/* --- money ------------------------------------------------------------------*/

static void pay_step(int8_t by)
{
    /* The balance keeps its distance from 0 as coins, so both ends count by
     * what is on the table. */
    if (by > 0 && g.balance == RICH) {
        view_end(END_RICH);
        game_over();
    }
    if (by < 0 && g.balance == JAIL) {
        view_end(END_JAIL);
        game_over();
    }
    g.balance += by;
    view_balance();
    view_wait(MS_PAY);
}

static void pay(uint8_t what, uint8_t *amount, int8_t by)
{
    view_pay(what, *amount);
    while (*amount) {
        pay_step(by);
        --*amount;
        view_pay(what, *amount);
    }
}

/* --- the account ------------------------------------------------------------*/

static void night(void)
{
    uint8_t one;

    if (g.petrol) {
        pay(PAY_PETROL, &g.petrol, -1);
        g.fuel = vehicle_tank(g.vehicle);
    }
    if (g.hire) {
        pay(PAY_HIRE, &g.hire, -1);
        g.hire += vehicle_cost(g.vehicle);      /* for the new day */
    }
    if (g.fines)
        pay(PAY_FINES, &g.fines, -1);
    if (g.repairs)
        pay(PAY_REPAIRS, &g.repairs, -1);
    if (g.over)
        game_over();
    do {
        do {
            one = clock_minute();
            if (one == CLOCK_YEAR) {
                view_end(g.contracts ? END_YEAR : END_YEAR_PLAIN);
                game_over();
            }
            view_clock();
            if (one && !g.hour)
                view_date();
            view_wait(MS_NIGHT);
        } while (g.hour != 7 || g.minute);
        g.night = !(g.in_town && g.town == g.home);
        if (g.night)
            pay(PAY_NIGHT, &g.night, -1);
    } while (g.weekday >= 5);                   /* no work on a weekend */
}

/* Returns when the player goes on with key 8. Other keys go to the desk. */
static void account(uint8_t why)
{
    uint8_t k, n;

    view_account();
    if (!g.contracts || why == FOR_PETROL) {
        if (g.contracts) {
            view_wait(MS_ACCOUNT);
            pay(PAY_PETROL, &g.petrol, -1);
        }
        if (g.over)
            game_over();
        while (ask() != '1')
            ;
        go('1');
    }
    view_wait(MS_ACCOUNT);
    switch (why) {
    case FOR_NIGHT:
        night();
        break;
    case FOR_DELIVERY:
        pay(PAY_FEE, &g.fee, 1);
        if (g.bonus > 0) {
            n = g.bonus;
            pay(PAY_BONUS, &n, 1);
            g.bonus = 0;
            break;
        }
        /* a late delivery */
    case FOR_PENALTY:
        n = -g.bonus;
        if (n)
            pay(PAY_PENALTY, &n, -1);
        g.bonus = 0;
        break;
    }
    for (;;) {
        k = ask();
        if (k == '1' || k == '0' || k == '9')
            go(k);
        if (g.may_hire && k == '8')
            return;
    }
}

/* --- time -------------------------------------------------------------------*/

static void delay(void)
{
    view_wait(pace == PACE_FILL ? MS_FILL : pace == PACE_DELAY || g.quick ? MS_QUICK : MS_MINUTE);
}

/* A message that waits for SPACE, or for any key. */
static void news(uint8_t what, uint8_t arg, uint8_t any)
{
    uint8_t k;

    view_news(what, arg);
    do {
        k = ask();
    } while (!any && k != KEY_SPACE);
    view_news(NEWS_NONE, 0);
}

static void stop(void);

static void lost(uint8_t n, uint8_t what, int8_t penalty)
{
    view_news(what, n);
    while (ask() != KEY_SPACE)
        ;
    view_news(NEWS_NONE, 0);
    job_drop(n);
    g.bonus += penalty;
}

/* A minute goes by. It can end at the account, and then does not return
 * before key 8. */
static void minute(void)
{
    uint8_t n, flags, v;
    job_t *p;

#ifdef HOST
    replay_minute();
#endif
    n = clock_minute();
    if (n == CLOCK_YEAR) {
        view_end(g.contracts ? END_YEAR : END_YEAR_PLAIN);
        if (g.contracts)
            game_over();
        while (ask() != KEY_SPACE)
            ;
        g.over = 1;
        account(FOR_NIGHT);
        return;
    }
    view_clock();
    if (g.hour == 19 && g.minute == 1 && g.contracts) {
        stop();
        account(FOR_NIGHT);
        return;
    }
    if (g.hazards)
        hazards_minute();
    if (g.contracts) {
        for (n = g.opens, p = g.open; n; --n, ++p) {
            --p->to_collect;
            --p->to_deliver;
        }
        for (n = g.bookeds, p = g.booked; n; --n, ++p) {
            --p->to_collect;
            --p->to_deliver;
        }
        /* New contracts for those that nobody collected in time. */
        while (g.opens && g.open[0].to_collect < 0) {
            flags = g.open[0].flags;
            v = g.open[0].vehicle;
            if (flags & JOB_TAKEN)
                --g.takens;
            if (!--g.opens)
                break;
            memmove(g.open, g.open + 1, g.opens * sizeof(job_t));
            job_make(v, flags & JOB_LATER);
        }
        for (n = 0; n < g.bookeds && g.booked[n].to_collect < 0; ++n)
            if (!(g.booked[n].flags & JOB_ABOARD)) {
                lost(n, NEWS_LATE_COLLECT, -10);
                account(FOR_PENALTY);
                return;
            }
        for (n = 0; n < g.bookeds; ++n)
            if (g.booked[n].to_deliver < -720 && g.booked[n].to_deliver > -768) {
                g.load -= g.booked[n].weight;
                lost(n, NEWS_LATE_DELIVER, -5);
                account(FOR_PENALTY);
                return;
            }
    }
    delay();
}

/* A number of minutes that go by at once. */
static void minutes(uint8_t n)
{
    uint8_t old = pace;

    pace = PACE_DELAY;
    do {
        minute();
    } while (--n);
    pace = old;
}

/* --- speed ------------------------------------------------------------------*/

/* Changes the speed, and goes on while key 2 or 3 is down. */
static void speed_add(int8_t by)
{
    uint8_t s, k;

    for (;;) {
        s = g.speed + by;
        if (s >= vehicle_top(g.vehicle))        /* also below 0 */
            return;
        g.speed = s;
        view_speed();
        view_wait(MS_SPEED);
        k = key_down();
        if (k == '2')
            by = 1;
        else if (k == '3')
            by = -1;
        else
            return;
    }
}

static void stop(void)
{
    do {
        speed_add(-1);
    } while (g.speed);
}

/* --- on the road ------------------------------------------------------------*/

static void out_of_business(void)
{
    view_news(NEWS_TOO_DANGEROUS, 0);
    game_over();
}

static void crash(void)
{
    uint8_t hours, cost;

    stop();
    hours = chance(1, 5);
    news(NEWS_CRASH, 0, 0);
    cost = chance(5, 41);
    if (g.repairs + cost >= 100)
        out_of_business();
    g.repairs += cost;
    view_news(NEWS_DELAY, hours);
    minutes(hours * 60);
    view_news(NEWS_NONE, 0);
    slack_set();
}

static void police(uint8_t excess)
{
    stop();
    news(NEWS_POLICE, 0, 0);
    if (g.fines + excess >= 100)
        out_of_business();
    g.fines += excess;
    g.excess = g.excess_sum = 0;
    minutes(20);
}

static void speed_check(void)
{
    uint8_t over;

    if (g.speed <= g.limit)
        return;
    if (g.speed > (uint8_t)(2 * g.limit + g.slack)) {
        if (!g.hot)
            g.hot = 8;
        else if (!--g.hot)
            crash();
        return;
    }
    over = g.speed - g.limit;
    if (over < g.excess) {
        g.excess = g.excess_sum = 0;            /* the driver slows down */
        return;
    }
    g.excess = over;
    g.excess_sum += over;
    if (g.excess_sum >= (g.kind == NONE ? 0x20 : 0x80))
        police(over);
}

static void refuel(void)
{
    const uint8_t *f = vehicle_fuel(g.vehicle);
    uint8_t tank = vehicle_tank(g.vehicle);

    stop();
    news(NEWS_PETROL, 0, 0);
    g.petrol = f[3];
    view_news(NEWS_PETROL, 1);
    pace = PACE_FILL;
    while (g.fuel + f[4] <= tank) {
        g.fuel += f[4];
        view_fuel();
        minute();
    }
    pace = PACE_NORMAL;
    view_news(NEWS_FULL, 0);
    view_wait(MS_FULL);
    view_news(NEWS_NONE, 0);
    g.quick = 0;
    last_kind = 0xFE;
    if (g.contracts)
        account(FOR_PETROL);
}

static void traffic(void)
{
    uint8_t n;

    for (n = 0; n < 4; ++n) {
        /* A fault of the original: for the rest of this minute, the limit of
         * the last one is that of the car's road too. */
        g.limit = g.hazard[n].limit;
        view_news(NEWS_TRAFFIC, n);
        while (ask() != KEY_SPACE)
            ;
    }
    view_news(NEWS_NONE, 0);
}

/* Drives until the town, or until a key for the desk. */
static uint8_t drive(void)
{
    uint8_t k;

    do {
        if (g.fuel <= vehicle_fuel(g.vehicle)[2])
            refuel();
        road_limit();
        if (g.kind != last_kind) {
            view_limit();
            last_kind = g.kind;
            if (g.kind != NONE)
                g.quick = 0;
        }
        if (g.speed) {
            move_minute();
            view_car();
        }
        minute();
        for (;;) {
            k = key_get();
            if (k == '2')
                speed_add(1);
            else if (k == '3')
                speed_add(-1);
            else if (k == '4' && g.hazards)
                traffic();
            else
                break;
        }
        if (k == '5' || k == '6' || is_desk_key(k))
            return k;
        if (k == '7')
            g.quick ^= 1;
        speed_check();
    } while (g.left > 0);
    g.in_town = 1;
    stop();
    g.town = g.dest;
    return 0;
}

/* --- in a town --------------------------------------------------------------*/

/* What the player delivers and collects here. */
static void arrive(void)
{
    uint8_t n;
    job_t *p;
    int16_t left;

    g.may_hire = 1;
    if (!g.contracts || !g.bookeds)
        return;
    for (n = 0; n < g.bookeds; ++n) {
        p = g.booked + n;
        if (p->to != g.town || !(p->flags & JOB_ABOARD))
            continue;
        left = p->to_deliver;
        if (left >= 256)
            g.bonus = 0;
        else if (left >= 30)
            g.bonus = 2;
        else if (left >= 0)
            g.bonus = 10;
        else if (left > -30)
            g.bonus = 0;
        else if (left > -256)
            g.bonus = -2;
        else if (left > -512)
            g.bonus = -4;
        else
            g.bonus = -8;
        news(NEWS_DELIVERED, n, 0);
        g.load -= p->weight;
        g.fee = p->fee;
        job_drop(n);
        account(FOR_DELIVERY);
        return;
    }
    for (n = 0; n < g.bookeds; ++n) {
        p = g.booked + n;
        if (p->from != g.town || (p->flags & JOB_ABOARD))
            continue;
        left = p->to_collect;
        if (left < 0) {
            ask();
            left = -left;
        }
        if (left > 720)
            continue;
        if (g.load + p->weight > vehicle_load(g.vehicle)) {
            news(NEWS_NO_ROOM, n, 1);
            continue;
        }
        g.load += p->weight;
        news(NEWS_COLLECTED, n, 0);
        p->flags |= JOB_ABOARD;
    }
}

/* The choice of a road. Returns 0 when the player takes one. */
static uint8_t town(void)
{
    const uint8_t *roads;
    uint8_t n = 0, k, more;

    held_key = 0;
    g.quick = 0;
    view_town();
    arrive();
    roads = town_roads(g.town);
    more = roads[1] != NONE;
    view_sign(roads[0], more);
    for (;;) {
        k = held_key;
        if (!k)
            k = key_get();
        held_key = 0;
        if (k == KEY_SPACE) {
            if (more) {
                if (roads[++n] == NONE)
                    n = 0;
                view_sign(roads[n], more);
            }
            continue;
        }
        if (k == KEY_ENTER) {
            road_take(roads[n]);
            last_kind = 0xFE;
            view_leave();
            return 0;
        }
        if (k == '6' || k == '5' || (g.may_hire && k == '8') || is_desk_key(k))
            return k;
        if (k == '4' && g.hazards) {
            traffic();
            continue;
        }
        if (k == '7')
            g.quick ^= 1;
        minute();
        arrive();
    }
}

static uint8_t dash(void)
{
    uint8_t k;

    view_drive();
    last_kind = 0xFE;
    for (;;) {
        if (g.in_town) {
            k = town();
            if (k)
                return k;
        }
        k = drive();
        if (k)
            return k;
    }
}

/* --- vehicles ---------------------------------------------------------------*/

static uint8_t hire(void)
{
    uint8_t v = g.vehicle == NONE ? 0 : g.vehicle, k, booked = 0;

    view_vehicle(v);
    view_vehicle_say(SAY_CHOOSE);
    for (;;) {
        k = key_get();
        if (k == KEY_NONE) {
            view_wait(20);
        } else if (k == KEY_SPACE) {
            if (!booked) {
                v = (v + 1) & 3;
                view_vehicle(v);
            }
        } else if (k == KEY_ENTER) {
            if (booked)
                continue;
            if (g.hire >= 91) {
                view_vehicle_say(SAY_NO_MORE);
                continue;
            }
            if (vehicle_load(v) < g.load) {
                view_vehicle_say(SAY_SMALL);
                while (ask() != KEY_SPACE)
                    ;
                view_vehicle_say(SAY_CHOOSE);
                continue;
            }
            g.vehicle = v;
            g.hire += vehicle_cost(v);
            g.fuel = vehicle_fuel(v)[2];
            booked = 1;
            view_vehicle_say(SAY_BOOKED);
        } else if (g.vehicle != NONE && (k == '6' || k == '1' || is_desk_key(k))) {
            return k;
        }
    }
}

static uint8_t vehicle(void)
{
    uint8_t k;

    view_vehicle(g.vehicle);
    view_vehicle_say(SAY_NOTHING);
    do {
        k = ask();
    } while (!(k == '6' || k == '1' || (g.may_hire && k == '8') || is_desk_key(k)));
    return k;
}

/* --- contracts --------------------------------------------------------------*/

static uint8_t open_first;

static void open_page(uint8_t first)
{
    uint8_t n = g.opens - first;

    open_first = first;
    view_open(first, n > 6 ? 6 : n);
}

/* The next one that the player can book. */
static uint8_t open_next(uint8_t n)
{
    do {
        if (++n >= g.opens)
            n = 0;
        if (g.opens > 6 && (n < 6) != (open_first < 6))
            open_page(n < 6 ? 0 : 6);
    } while (g.open[n].flags & JOB_TAKEN);
    return n;
}

static uint8_t contracts_open(void)
{
    uint8_t n = 0, k, any;

    open_page(0);
    any = g.takens != g.opens;
    if (any) {
        if (g.open[0].flags & JOB_TAKEN)
            n = open_next(0);
        view_open_mark(n, 1);
    }
    for (;;) {
        k = ask();
        any = g.takens != g.opens;
        if (k == KEY_SPACE) {
            if (any) {
                view_open_mark(n, 0);
                n = open_next(n);
                view_open_mark(n, 1);
            }
        } else if (k == KEY_ENTER) {
            if (any && g.bookeds < BOOKED_MAX && !(g.open[n].flags & JOB_TAKEN)) {
                job_book(n);
                view_open_taken(n);
            }
        } else if ((g.may_hire && k == '8') || (g.vehicle != NONE && (k == '6' || k == '1' || k == '9'))) {
            return k;
        }
    }
}

static uint8_t contracts_booked(void)
{
    uint8_t k;

    view_booked();
    do {
        k = ask();
    } while (!(k == '0' || k == '6' || k == '1' || (g.may_hire && k == '8')));
    return k;
}

/* --- from the title on ------------------------------------------------------*/

static void title(void)
{
    uint8_t n = 0, k;

    view_title();
    for (;;) {
        view_level(n);
        do {
            k = ask();
        } while (k != KEY_SPACE && k != KEY_ENTER);
        if (k == KEY_ENTER)
            break;
        n = (n + 1) & 3;
    }
    g.level = n;
    g.contracts = n >= 2;
    g.hazards = n & 1;
    if (g.hazards)
        hazards_start();
    if (g.contracts)
        jobs_start();
    n = 0;
    for (;;) {
        view_home(n, 0);
        do {
            k = ask();
        } while (k != KEY_SPACE && k != KEY_ENTER);
        if (k == KEY_ENTER)
            break;
        if (++n == TOWNS)
            n = 0;
    }
    view_home(n, 1);
    g.home = g.town = n;
}

void game_run(uint16_t seed)
{
    uint8_t k;

    memset(&g, 0, sizeof g);
    chance_start(seed);
    g.date = 1;
    g.hour = 7;
    g.in_town = g.may_hire = 1;
    g.vehicle = NONE;
    g.balance = 20;
    pace = PACE_NORMAL;
    slack_set();
    title();
    k = setjmp(desk);
    if (!k)
        k = '8';
    pace = PACE_NORMAL;
    for (;;) {
        switch (k) {
        case '1':
            k = dash();
            break;
        case '6':
            account(FOR_VIEW);
            k = '8';
            break;
        case '5':
            k = vehicle();
            break;
        case '0':
            k = contracts_open();
            break;
        case '9':
            k = contracts_booked();
            break;
        default:
            k = hire();
        }
    }
}
