/* Written by tools/art/pack.py. Do not edit. */
#ifndef OWN_H
#define OWN_H

#include <stdint.h>

typedef struct {
    uint8_t w, h;           /* w is 0 for 256 */
    uint8_t rows;           /* in each part but the last */
    uint8_t part;           /* the first */
    uint8_t set;            /* its palette */
    uint8_t masked;         /* index 227 shows what is behind */
} own_t;

typedef struct {
    uint8_t page;
    uint16_t at;            /* from the start of the page */
} part_t;

extern const own_t own_pics[];
extern const part_t own_parts[];
/* The palettes: RRRGGGBB, then the low bit of blue. */

#define OWN_TITLE 0    /* 256 x 192 */
#define OWN_CRASH 1    /* 256 x 192 */
#define OWN_BREAKDOWN 2    /* 256 x 192 */
#define OWN_POLICE 3    /* 256 x 192 */
#define OWN_DELIVERED 4    /* 256 x 192 */
#define OWN_COLLECTED 5    /* 256 x 192 */
#define OWN_LATE_DELIVER 6    /* 256 x 192 */
#define OWN_LATE_COLLECT 7    /* 256 x 192 */
#define OWN_NO_ROOM 8    /* 256 x 192 */
#define OWN_PETROL 9    /* 256 x 192 */
#define OWN_TRAFFIC 10    /* 256 x 192 */
#define OWN_CLOSED 11    /* 256 x 192 */
#define OWN_YEAR 12    /* 256 x 192 */
#define OWN_RICH 13    /* 256 x 192 */
#define OWN_JAIL 14    /* 256 x 192 */
#define OWN_TOTALS 15    /* 256 x 192 */
#define OWN_DRIVE_SCREEN 16    /* 256 x 192 */
#define OWN_DRIVE_HOME 17    /* 120 x 192 */
#define OWN_DRIVE_SIGN_MOTORWAY 18    /* 52 x 28 */
#define OWN_DRIVE_SIGN_ROAD 19    /* 52 x 28 */
#define OWN_DRIVE_LIMIT 20    /* 28 x 28 */
#define OWN_DRIVE_NATIONAL 21    /* 28 x 28 */
#define OWN_DRIVE_DANGER 22    /* 32 x 28 */
#define OWN_DRIVE_SLIPPERY 23    /* 32 x 28 */
#define OWN_DRIVE_WORKS 24    /* 32 x 28 */
#define OWN_DRIVE_ICONS 25    /* 16 x 128 */
#define OWN_HIRE_SCREEN 26    /* 256 x 192 */
#define OWN_HIRE_CAR 27    /* 124 x 68 */
#define OWN_HIRE_ESTATE 28    /* 124 x 68 */
#define OWN_HIRE_VAN 29    /* 124 x 68 */
#define OWN_HIRE_LARGE_VAN 30    /* 124 x 68 */
#define OWN_CONTRACTS_SCREEN 31    /* 256 x 192 */
#define OWN_ACCOUNT_SCREEN 32    /* 256 x 192 */
#define OWN_ACCOUNT_MAT_CREDIT 33    /* 152 x 104 */
#define OWN_ACCOUNT_MAT_DEBT 34    /* 152 x 104 */
#define OWN_ACCOUNT_COIN 35    /* 24 x 9 */
#define OWN_ACCOUNT_SACK 36    /* 24 x 18 */
#define OWN_ACCOUNT_BAR 37    /* 32 x 14 */

/* The colours of the program, in every palette. */
#define C_BLACK 228
#define C_WHITE 229
#define C_PALE 230
#define C_FAINT 231
#define C_INK 232
#define C_NIGHT 233
#define C_GOLD0 234
#define C_GOLD1 235
#define C_GOLD2 236
#define C_AMBER0 237
#define C_AMBER1 238
#define C_GREEN0 239
#define C_GREEN1 240
#define C_GREEN2 241
#define C_RED0 242
#define C_RED1 243
#define C_RED2 244
#define C_BLUE0 245
#define C_BLUE1 246
#define C_BLUE2 247
#define C_ROAD 248
#define C_ROAD_EDGE 249
#define C_LANE 250
#define C_LANE_EDGE 251
#define C_CHOICE 252
#define C_CHOICE_EDGE 253
#define C_ROW 254

#endif
