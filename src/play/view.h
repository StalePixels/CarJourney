/* What the player sees and presses, for game.c. view.c has the drawing, and
 * test/host has another set that has no screen. */
#ifndef VIEW_H
#define VIEW_H

#include <stdint.h>

/* The key that went down since the last call, or KEY_NONE. '0' to '9',
 * KEY_ENTER or KEY_SPACE. A held key repeats. */
uint8_t key_get(void);
uint8_t key_wait(void);
/* The key that is down now. */
uint8_t key_down(void);
/* Shows ms milliseconds of the game: the picture moves on. */
void view_wait(uint16_t ms);

/* The title. */
void view_title(void);
void view_level(uint8_t level);
void view_home(uint8_t town, uint8_t chosen);

/* The vehicles. */
void view_vehicle(uint8_t v);
#define SAY_CHOOSE   0
#define SAY_NO_MORE  1
#define SAY_SMALL    2
#define SAY_BOOKED   3
#define SAY_NOTHING  4
void view_vehicle_say(uint8_t what);

/* The road. */
void view_drive(void);
void view_town(void);                   /* the car is in g.town */
void view_sign(uint8_t road, uint8_t more);
void view_leave(void);                  /* on g.road */
void view_limit(void);
void view_clock(void);
void view_speed(void);
void view_fuel(void);
void view_car(void);                    /* a minute of driving */
#define NEWS_DELIVERED     0
#define NEWS_COLLECTED     1
#define NEWS_LATE_DELIVER  2
#define NEWS_LATE_COLLECT  3
#define NEWS_NO_ROOM       4
#define NEWS_PETROL        5
#define NEWS_FULL          6
#define NEWS_CRASH         7
#define NEWS_DELAY         8            /* the hour or more after a crash */
#define NEWS_POLICE        9
#define NEWS_TOO_DANGEROUS 10
#define NEWS_TRAFFIC       11           /* arg: number of the hazard */
#define NEWS_NONE          12
void view_news(uint8_t what, uint8_t arg);

/* Contracts. */
void view_open(uint8_t first, uint8_t count);
void view_open_mark(uint8_t n, uint8_t on);
void view_open_taken(uint8_t n);
void view_booked(void);

/* The account. */
void view_account(void);
#define PAY_FEE      0
#define PAY_BONUS    1
#define PAY_PENALTY  2
#define PAY_HIRE     3
#define PAY_FINES    4
#define PAY_REPAIRS  5
#define PAY_NIGHT    6
#define PAY_PETROL   7
void view_pay(uint8_t what, uint8_t amount);    /* the line of a payment */
void view_balance(void);                        /* after 10 pounds more or less */
void view_date(void);
#define END_YEAR     0
#define END_RICH     1
#define END_JAIL     2
#define END_YEAR_PLAIN 3        /* the year without contracts */
void view_end(uint8_t what);

#endif
