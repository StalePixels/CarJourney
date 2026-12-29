/* The state of the game, and the rules of docs/map.md. The rules change the
 * state and call the functions of view.h; they draw nothing themselves. */
#ifndef RULES_H
#define RULES_H

#include <stdint.h>

/* A byte of the player's file, by its address in the original: 0x8000 to
 * 0xBFFF. In play, those two pages are at 0x4000. */
#ifdef HOST
extern uint8_t orig_mem[0x10000];
#define ORIG(a) (orig_mem + (a))
#else
#define ORIG(a) ((const uint8_t *)((a) - 0x4000))
#endif

#define KEY_NONE   0
#define KEY_ENTER  13
#define KEY_SPACE  ' '

#define TOWNS      15
#define ROADS      20
#define NONE       0xFF

#define OPEN_MAX   12
#define BOOKED_MAX 6

/* A date and time: the month and hour from 0, the date from 1. */
typedef struct {
    uint8_t month, date, hour, minute;
} when_t;

/* A contract. The order of its fields is that of the original's record. */
typedef struct {
    uint8_t flags;          /* open: JOB_LATER, JOB_TAKEN. booked: JOB_ABOARD */
    uint8_t vehicle;        /* the smallest vehicle for it */
    uint8_t item;
    uint8_t count;
    uint8_t weight;         /* of all of it */
    uint8_t from, to;
    uint8_t fee;            /* in 10 pounds, as all money */
    when_t collect, deliver;
    int16_t to_collect;     /* minutes that are left. Below 0: late */
    int16_t to_deliver;
} job_t;

#define JOB_LATER   0x80    /* open: starts a day later than others */
#define JOB_TAKEN   0x40    /* open: the player has booked it */
#define JOB_ABOARD  0x80    /* booked: the player has collected it */

typedef struct {
    uint8_t road, kind;
    uint8_t minutes;        /* until it is over */
    uint8_t limit;          /* a speed, in 5 km/h */
} hazard_t;

#define LIMIT_ROAD  22      /* 110 km/h */

typedef struct {
    uint16_t seed;
    uint8_t month, date, hour, minute, weekday;     /* weekday 0 is Monday */
    uint8_t level;          /* 0 to 3 */
    uint8_t contracts;      /* levels three and four */
    uint8_t hazards;        /* levels two and four */
    uint8_t home;
    uint8_t town;           /* the last town */
    uint8_t dest;
    uint8_t in_town;        /* 0: on a road */
    uint8_t may_hire;       /* the player can go to the vehicles */
    uint8_t road;
    uint8_t vehicle;        /* NONE before the first hire */
    uint8_t speed;          /* in 5 km/h */
    uint8_t fuel, fuel_part;
    uint8_t load;
    uint8_t digits[6];      /* total distance, the lowest digit first */
    uint8_t litres[4];      /* total fuel */
    int16_t left;           /* km to dest */
    uint16_t length;        /* km of this road */
    uint8_t twelfths;       /* of a km */
    uint8_t x, y;           /* on the map, y from the bottom */
    uint8_t dx, dy;         /* bit 7: down or left */
    uint16_t part_x, part_y;
    uint8_t limit;
    uint8_t kind;           /* of the hazard on this road, or NONE */
    uint8_t slack;          /* 0, 1 or 0xFF: added to twice the limit */
    uint8_t excess, excess_sum;
    uint8_t hot;            /* minutes until a crash */
    uint8_t later;          /* JOB_LATER while the last contract was made */
    int16_t balance;        /* in 10 pounds */
    uint8_t fee, hire, fines, repairs, night, petrol;
    int8_t bonus;
    uint8_t over;
    uint8_t quick;          /* key 7 */
    uint8_t opens, bookeds, takens;
    job_t open[OPEN_MAX + 1];
    job_t booked[BOOKED_MAX + 1];
    hazard_t hazard[4];
} game_t;

extern game_t g;

/* The whole program after the start-up. It never returns. */
void *play_run(void);

/* rules.c */
void chance_start(uint16_t seed);
uint8_t chance(uint8_t from, uint8_t to);       /* from to to - 1 */
void jobs_start(void);
void job_make(uint8_t vehicle, uint8_t flags);
void job_book(uint8_t n);
void job_drop(uint8_t n);                       /* a booked one */
void hazards_start(void);
void hazards_minute(void);
uint8_t clock_minute(void);                     /* CLOCK_* */
#define CLOCK_HOUR  1       /* a new hour */
#define CLOCK_YEAR  2       /* the end of the year; the clock stays */
void slack_set(void);
void road_take(uint8_t road);
void road_limit(void);
void move_minute(void);
const uint8_t *town_roads(uint8_t town);        /* they end with NONE */
uint8_t vehicle_load(uint8_t v);
uint8_t vehicle_tank(uint8_t v);
uint8_t vehicle_top(uint8_t v);
uint8_t vehicle_cost(uint8_t v);
const uint8_t *vehicle_fuel(uint8_t v);         /* gauge up, gauge down, reserve,
                                                   cost of a fill, litres a minute */
#endif
