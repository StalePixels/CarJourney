/* The machine for the game: a hidden canvas, pictures, text, frames, keys and
 * sprites. All of it is in main memory.
 *
 * In play, MMU0 and MMU1 are windows for the canvas and for what goes there,
 * MMU2 and MMU3 hold 0x8000 to 0xBFFF of the original, main memory is at
 * 0x8000, and the bank of the view stays at 0xC000. The ROM is out, so no file
 * call can follow low_start. */
#ifndef LOW_H
#define LOW_H

#include <stdint.h>
#include "own.h"

/* --- pages ------------------------------------------------------------------*/
#define PAGE_ORIG     48    /* the original from 0x4000: 6 pages. 50 and 51 stay */
#define PAGE_CANVAS   70    /* 6 */
#define PAGE_SCRATCH  76    /* a picture while it is unpacked */
#define PAGE_DIAL     77    /* the dial with no needle */
#define PAGE_GLYPHS   78    /* 2: the three fonts */
#define PAGE_MAP      80    /* 4: the map with its roads, 60 rows in each */
#define PAGE_PALETTES 68    /* 2: gfx/own/palettes.bin, 512 bytes for each set */
#define VIEW_BANK     16

#define WIN0 ((uint8_t *)0x0000)
#define WIN1 ((uint8_t *)0x2000)

/* --- start ------------------------------------------------------------------*/
/* After the original's bytes are in PAGE_ORIG: puts them right, makes the
 * fonts, and takes the machine over. */
void low_start(void);

/* --- the canvas -------------------------------------------------------------*/
/* The address of a pixel, with its page in MMU0. */
uint8_t *canvas_at(uint8_t x, uint8_t y);
void fill(uint8_t x, uint8_t y, uint16_t w, uint8_t h, uint8_t c);
/* A line of three pixels: c in the middle, edge beside it. */
void line(uint8_t x0, uint8_t y0, uint8_t x1, uint8_t y1, uint8_t c, uint8_t edge);
/* One of the program's pictures. */
void picture(uint8_t n, uint8_t x, uint8_t y);
/* Only its first rows. */
void picture_top(uint8_t n, uint8_t x, uint8_t y, uint8_t rows);
/* Copies a part of the canvas to pages with `rows` rows in each, and back. */
void part_save(uint8_t page, uint8_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t rows);
void part_load(uint8_t page, uint8_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t rows);

/* --- text -------------------------------------------------------------------*/
#define FONT_SMALL 0
#define FONT_BIG   1
#define FONT_TINY  2
extern uint8_t gap;                     /* pixels after each letter */
/* Colours from the top of a letter to its bottom. */
void ink(uint8_t a, uint8_t b, uint8_t c);
/* n characters at s. y is the line that the letters stand on. Returns the x
 * after the text. */
uint8_t text(uint8_t font, uint8_t x, uint8_t y, const uint8_t *s, uint8_t n);

/* Digits for text(). Here and not in the view's bank, because the assembler
 * warns when it takes the high byte of an address in a bank. */
extern uint8_t figures[6];

/* --- what the player sees -----------------------------------------------------*/
/* The next frame shows this part of the canvas. */
void show(uint8_t x, uint8_t y, uint16_t w, uint8_t h);
/* The whole canvas at once, from black and back. */
/* It takes the colours of the last picture on the canvas. */
void show_all(void);
void dark(void);
/* Waits for a frame, shows what changed, moves the sprites, reads the keys. */
void frame(void);
extern uint8_t frame_ms;                /* the time that the last frame took */
extern uint16_t frames;                 /* all of them */

/* --- sprites ----------------------------------------------------------------*/
#define SPRITES 4
typedef struct {
    uint8_t on, x, y, icon, mirror;     /* x and y: the middle, on the canvas */
} sprite_t;
extern sprite_t sprites[SPRITES];
#define ICON_TOWN  4
#define ICON_BEAT  5
#define ICON_HOME  6
#define ICON_HAND  7

/* --- keys -------------------------------------------------------------------*/
extern uint8_t key_last;                /* went down, or repeats: 0 when taken */
extern uint8_t key_now;

/* A seed for the random numbers, from the time that the player took. */
uint16_t chance_seed(void);

/* main.c: starts the game again from its title. */
void again(void);

#endif
