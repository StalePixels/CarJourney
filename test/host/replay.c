/* Plays the log of a game of the original, and compares the state of the game
 * after each key and each few minutes.
 *
 *     replay MEMORY LOG [year|rich]      MEMORY: the decoded original from 0x4000
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "rules.h"
#include "view.h"

uint8_t orig_mem[0x10000];
void game_run(uint16_t seed);

static FILE *in;
static char line[4096];
static int number, zeros, keys, minutes, compared;
static char kind;

static void next(void)
{
    if (!fgets(line, sizeof line, in) || !strchr(line, '\n')) {
        printf("the log ends: %d keys, %d minutes, %d states the same\n", keys, minutes, compared);
        exit(0);
    }
    ++number;
    kind = line[0];
}

static char *put(char *p, const void *d, int n)
{
    const uint8_t *b = d;
    while (n--) p += sprintf(p, "%02x", *b++);
    return p;
}
#define B(v) do { uint8_t b_ = (uint8_t)(v); p = put(p, &b_, 1); } while (0)
#define W(v) do { uint16_t w_ = (uint16_t)(v); B(w_); B(w_ >> 8); } while (0)
#define SP *p++ = ' '

static void compare(int all)
{
    static char mine[4096];
    char *p = mine, *q = strchr(line + 2, ' ');
    int n = abs(g.balance), i, c[4];

    if (kind != 'K') q = line + 1;
    /* the coins on the table: 1 to 10 of a kind before one of the next */
    for (i = 0; i < 3; ++i) { c[i] = n ? (n - 1) % 10 + 1 : 0; n = (n - c[i]) / 10; }
    c[3] = n;
    B(g.month); B(g.date); B(g.hour); B(g.minute); B(g.weekday); SP;
    B(g.may_hire); SP;
    /* the title has choices that are not made yet */
    if (g.vehicle == NONE) p += sprintf(p, ".. ..%02x ..", g.load);
    else { B(g.home); SP; B(g.vehicle); B(g.load); SP; B(g.town); }
    SP;
    B(g.opens); B(g.bookeds); SP;
    B(g.in_town); SP;
    B(g.speed); p = put(p, g.digits, 6); p = put(p, g.litres, 4); SP;
    B(g.fuel); SP;
    B(g.bonus); B(g.hire); B(g.fines); B(g.repairs); SP;
    W(g.left); SP;
    B(g.fuel_part); B(g.twelfths); SP;
    B(g.slack); SP;
    B(g.excess_sum); B(g.excess); SP;
    B(g.x); B(g.y); SP;
    B(c[0]); B(c[1]); B(c[2]); *p++ = '.'; *p++ = '.'; SP;
    B(c[3]); SP;
    B(g.takens); SP;
    B(g.hot); SP;
    W(g.seed); SP;
    p = put(p, g.hazard, 16);
    if (all) {
        SP; p = put(p, g.open, g.opens * 20);
        SP; p = put(p, g.booked, g.bookeds * 20);
    }
    *p = 0;
    ++q;
    /* only the sign of the byte after the coins is the game's */
    char *theirs = q;
    int bad = -1;
    for (i = 0; mine[i]; ++i)
        if (mine[i] != theirs[i] && mine[i] != '.') {
            /* At the end the original is in the middle of a payment. */
            int f = 0, j;
            for (j = 0; j < i; ++j) f += mine[j] == ' ';
            if (kind == 'O' && (f == 9 || f == 15)) continue;
            bad = i;
            break;
        }
    if (bad >= 0) {
        int f = 0;
        for (i = 0; i < bad; ++i) f += mine[i] == ' ';
        printf("line %d: field %d differs after %d keys, %d minutes\n mine   %s\n theirs %s", number, f, keys, minutes, mine, theirs);
        exit(1);
    }
    ++compared;
}

uint8_t key_get(void)
{
    if (zeros) { --zeros; return 0; }
    next();
    if (kind == 'O') { printf("the original is over at line %d, this is not\n", number); exit(1); }
    if (kind == 'Z') { zeros = atoi(line + 2) - 1; return 0; }
    if (kind != 'K') { printf("line %d: a key is asked for, the log has %c\n", number, kind); exit(1); }
    ++keys;
    compare(1);
    return atoi(line + 2);
}
uint8_t key_wait(void)
{
    uint8_t k;
    if (g.over) {
        next();
        if (kind != 'O') { printf("line %d: over too early\n", number); exit(1); }
        compare(1);
        printf("the same end: %d keys, %d minutes, %d states the same\n", keys, minutes, compared);
        exit(0);
    }
    do k = key_get(); while (!k);
    return k;
}
uint8_t key_down(void)
{
    next();
    if (kind != 'D') { printf("line %d: a held key is asked for, the log has %c\n", number, kind); exit(1); }
    return atoi(line + 2);
}
static const char *late;        /* the scene to start in, as CAR_SCENE */
void replay_minute(void)
{
    if (!minutes && late) {
        if (*late == 'y') { g.month = 11; g.date = 30; g.hour = 18; }
        if (*late == 'r') g.balance = 10105;
    }
    if (++minutes % 7 == 0) {
        next();
        if (kind != 'M') { printf("line %d: a minute here, the log has %c\n", number, kind); exit(1); }
        compare(0);
    }
}
#define NOTHING(name, args) void name args {}
NOTHING(view_title, (void)) NOTHING(view_level, (uint8_t a)) NOTHING(view_home, (uint8_t a, uint8_t b))
NOTHING(view_vehicle, (uint8_t a)) NOTHING(view_vehicle_say, (uint8_t a)) NOTHING(view_drive, (void))
NOTHING(view_town, (void)) NOTHING(view_sign, (uint8_t a, uint8_t b)) NOTHING(view_leave, (void))
NOTHING(view_limit, (void)) NOTHING(view_clock, (void)) NOTHING(view_speed, (void)) NOTHING(view_fuel, (void))
NOTHING(view_car, (void)) NOTHING(view_news, (uint8_t a, uint8_t b)) NOTHING(view_open, (uint8_t a, uint8_t b))
NOTHING(view_open_mark, (uint8_t a, uint8_t b)) NOTHING(view_open_taken, (uint8_t a)) NOTHING(view_booked, (void))
NOTHING(view_account, (void)) NOTHING(view_pay, (uint8_t a, uint8_t b)) NOTHING(view_balance, (void))
NOTHING(view_date, (void)) NOTHING(view_end, (uint8_t a))
void view_wait(uint16_t ms) { (void)ms; }

int main(int argc, char **argv)
{
    FILE *f = fopen(argv[1], "rb");
    fread(orig_mem + 0x4000, 1, 0xC000, f);
    fclose(f);
    in = fopen(argv[2], "r");
    late = argc > 3 ? argv[3] : 0;
    game_run(1234);
}
