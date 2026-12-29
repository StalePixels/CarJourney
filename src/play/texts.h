/* Where the words of the game are in the player's file, by their address in the
 * original: W(name) gives the place and the length for text(). The file is
 * always the same, so these are constants. */
#ifndef TEXTS_H
#define TEXTS_H

#define W(name) ORIG(AT_##name), LEN_##name

/* the title */
#define AT_CAR          0x81DD
#define LEN_CAR         3
#define AT_JOURNEY      0x81E6
#define LEN_JOURNEY     7
#define AT_CHOOSE       0x8241
#define LEN_CHOOSE      12
#define AT_LEVEL        0x81FC
#define LEN_LEVEL       5
#define AT_HOME         0x8262
#define LEN_HOME        4
#define AT_LEVEL_1      0x820F
#define LEN_LEVEL_1     3
#define AT_LEVEL_2      0x821B
#define LEN_LEVEL_2     3
#define AT_LEVEL_3      0x8227
#define LEN_LEVEL_3     5
#define AT_LEVEL_4      0x8235
#define LEN_LEVEL_4     4

/* the vehicles */
#define AT_MAXIMUM      0x8288
#define LEN_MAXIMUM     7
#define AT_SPEED        0x8296
#define LEN_SPEED       5
#define AT_KM_H         0x82A2
#define LEN_KM_H        4
#define AT_TANK         0x82AD
#define LEN_TANK        9
#define AT_CAPACITY     0x82BC
#define LEN_CAPACITY    8
#define AT_LITRES       0x82C8
#define LEN_LITRES      6
#define AT_CONSUMPTION  0x82D9
#define LEN_CONSUMPTION 16
#define AT_AXIS         0x8332
#define LEN_AXIS        13
#define AT_X_0          0x8473
#define LEN_X_0         1
#define AT_X_50         0x8478
#define LEN_X_50        2
#define AT_X_100        0x847E
#define LEN_X_100       3
#define AT_Y_0          0x8487
#define LEN_Y_0         1
#define AT_Y_5          0x848E
#define LEN_Y_5         1
#define AT_Y_10         0x8495
#define LEN_Y_10        2
#define AT_Y_15         0x849D
#define LEN_Y_15        2
#define AT_Y_20         0x84A5
#define LEN_Y_20        2
#define AT_HIRE_COST    0x858B
#define LEN_HIRE_COST   9
#define AT_PER_DAY      0x859A
#define LEN_PER_DAY     7
#define AT_POUND        0x85A5
#define LEN_POUND       1
#define AT_YOUR_1       0x8FCE
#define LEN_YOUR_1      12
#define AT_YOUR_2       0x8FE0
#define LEN_YOUR_2      7
#define AT_NO_MORE_1    0x8F9C
#define LEN_NO_MORE_1   18
#define AT_NO_MORE_2    0x8FB4
#define LEN_NO_MORE_2   15
#define AT_BOOKED       0x9086
#define LEN_BOOKED      6
#define AT_SMALL        0x90C2
#define LEN_SMALL       19

/* the road */
#define AT_TIME         0x852C
#define LEN_TIME        4
#define AT_COLON        0x8536
#define LEN_COLON       1
#define AT_DISTANCE     0x87E5
#define LEN_DISTANCE    15
#define AT_KM           0x87FA
#define LEN_KM          2
#define AT_FUEL         0x8802
#define LEN_FUEL        14
#define AT_ROAD_1       0x8849
#define LEN_ROAD_1      6
#define AT_ROAD_2       0x8857
#define LEN_ROAD_2      4
#define AT_ROAD_3       0x8862
#define LEN_ROAD_3      4

/* contracts */
#define AT_OPEN         0x85E0
#define LEN_OPEN        19
#define AT_PAGE         0x8601
#define LEN_PAGE        4
#define AT_YOURS        0x86B9
#define LEN_YOURS       19
#define AT_MARK_LATE    0x8F67
#define LEN_MARK_LATE   1

/* messages */
#define AT_DELIVERED    0x891B
#define LEN_DELIVERED   9
#define AT_COLLECTED    0x8948
#define LEN_COLLECTED   9
#define AT_AT           0x8932
#define LEN_AT          3
#define AT_LATE_1       0x8978
#define LEN_LATE_1      19
#define AT_TO           0x8998
#define LEN_TO          3
#define AT_LATE_2       0x89AA
#define LEN_LATE_2      19
#define AT_FROM         0x89CA
#define LEN_FROM        5
#define AT_UNABLE       0x89DE
#define LEN_UNABLE      17
#define AT_OVERLOAD     0x89FC
#define LEN_OVERLOAD    18
#define AT_CRASHED      0x8AF8
#define LEN_CRASHED     7
#define AT_BUSINESS     0x8B0D
#define LEN_BUSINESS    17
#define AT_DANGEROUS    0x8B24
#define LEN_DANGEROUS   16
#define AT_BROKEN_1     0x8B3F
#define LEN_BROKEN_1    13
#define AT_BROKEN_2     0x8B53
#define LEN_BROKEN_2    15
#define AT_BROKEN_3     0x8B69
#define LEN_BROKEN_3    15
#define AT_BROKEN_4     0x8B7E
#define LEN_BROKEN_4    11
#define AT_POLICE_1     0x8B94
#define LEN_POLICE_1    20
#define AT_POLICE_2     0x8BAF
#define LEN_POLICE_2    14
#define AT_POLICE_3     0x8BC4
#define LEN_POLICE_3    13
#define AT_POLICE_4     0x8BDB      /* after the number */
#define LEN_POLICE_4    18
#define AT_POLICE_5     0x8BF3
#define LEN_POLICE_5    18
#define AT_FILL_1       0x8C1E
#define LEN_FILL_1      8
#define AT_FILL_2       0x8C2C
#define LEN_FILL_2      12
#define AT_FULL         0x90A0
#define LEN_FULL        4
#define AT_REDUCE_1     0x8CB4
#define LEN_REDUCE_1    19
#define AT_REDUCE_2     0x8CCE      /* before the number */
#define LEN_REDUCE_2    10
#define AT_REDUCE_3     0x8CDA      /* after it */
#define LEN_REDUCE_3    5
#define AT_ON_THE       0x8CE6
#define LEN_ON_THE      7
#define AT_FOR          0x8CFE
#define LEN_FOR         4

/* the account */
#define AT_SUM_KM       0x8D52
#define LEN_SUM_KM      14
#define AT_SUM_FUEL     0x8D7B
#define LEN_SUM_FUEL    10
#define AT_FEE          0x8DF2
#define LEN_FEE         3
#define AT_BONUS        0x8DFE
#define LEN_BONUS       5
#define AT_PENALTY      0x8E0C
#define LEN_PENALTY     7
#define AT_HIRE         0x8E1C
#define LEN_HIRE        4
#define AT_FINES        0x8E29
#define LEN_FINES       5
#define AT_REPAIRS      0x8E37
#define LEN_REPAIRS     7
#define AT_NIGHT_1      0x8E49
#define LEN_NIGHT_1     9
#define AT_NIGHT_2      0x8E58
#define LEN_NIGHT_2     4
#define AT_PETROL       0x8E63
#define LEN_PETROL      6
#define AT_PLUS         0x8FF0
#define LEN_PLUS        3
#define AT_ZEROS        0x8FF7
#define LEN_ZEROS       4
#define AT_YEAR         0x90E3
#define LEN_YEAR        13
#define AT_RICH_1       0x901B
#define LEN_RICH_1      12
#define AT_RICH_2       0x902E
#define LEN_RICH_2      15
#define AT_RICH_3       0x9044
#define LEN_RICH_3      14
#define AT_RICH_4       0x9059
#define LEN_RICH_4      16
#define AT_RICH_5       0x906F
#define LEN_RICH_5      8

/* tables of names, each with entries of one length */
#define ITEM_NAME(n)     ORIG(0x9B47 + (uint16_t)(n) * 22)      /* two lines of 11 */
#define VEHICLE_NAME(n)  ORIG(0xA448 + (n) * 18)                /* 10 */
#define VEHICLE_SPEED(n) ORIG(0xA452 + (n) * 18)                /* 3 */
#define VEHICLE_TANK(n)  ORIG(0xA455 + (n) * 18)                /* 2 */
#define VEHICLE_HIRE(n)  ORIG(0xA457 + (n) * 18)                /* 2 */
#define TOWN_NAME(n)     ORIG(0xA573 + (n) * 10)                /* 10 */
#define TOWN_LETTER(n)   ORIG(0xA609 + (n) * 10)                /* 2 */
#define MONTH_NAME(n)    ORIG(0xA8E8 + (n) * 9)                 /* 9 */
#define DAY_NAME(n)      ORIG(0xA960 + (n) * 9)                 /* 9 */
#define ROAD_NAME(n)     ORIG(0xA99F + (n) * 3)                 /* 3 */
#define ROAD_PART(n)     ORIG(0xABF7 + (n) * 7)                 /* 7: from where to where */
#define HAZARD_NAME(n)   ORIG(0xAC83 + (n) * 16)                /* 16 */
#define HAZARD_TIME(n)   ORIG(0xAD73 + (n) * 12)                /* 12 */
#define HAZARD_SIGN(n)   ORIG(0xADAF + (n) * 9)                 /* 9 */

/* tables of numbers */
#define CHART(n)         ORIG(0xA48F + (n) * 16)                /* 14 heights, 8 for a km/l */
#define TOWN_XY(n)       ORIG(0xA6BD + (n) * 2)
#define LETTER_XY(n)     ORIG(0xA69F + (n) * 2)
#define ROAD_TOWNS(n)    ORIG(0xA9DB + (n) * 2)
#define HAZARD_SHAPE(n)  ORIG(0xAD69 + (n))                     /* 1 danger, 2 slippery, 3 works */

#endif
