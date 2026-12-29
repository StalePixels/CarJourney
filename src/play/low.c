/* The machine for the game. low.h has the interface. */
#include <stdint.h>
#include <string.h>
#include <arch/zxn.h>
#include <intrinsic.h>
#include <z80.h>
#include <compress/zx7.h>

#include "irq/irq.h"
#include "dma/dma.h"
#include "sprite/sprite.h"
#include "layer2/layer2.h"
#include "spooge.h"
#include "low.h"
#include "rules.h"

#define map0(p) ZXN_NEXTREGA(REG_MMU0, (p))
#define map1(p) ZXN_NEXTREGA(REG_MMU1, (p))

/* --- the original -------------------------------------------------------------*/

/* 0x8000 to 0xBFFF: the bytes on the tape are ((b + 0x11) ^ 0x92). */
static void unscramble(void) __naked
{
    __asm
    ld hl, #0x4000
    ld bc, #0x0040
unscramble_next:
    ld a, (hl)
    xor a, #0x92
    sub a, #0x11
    ld (hl), a
    inc hl
    djnz unscramble_next
    dec c
    jr nz, unscramble_next
    ret
    __endasm;
}
/* for (p = 0x4000; p < 0x8000; ++p) *p = (*p ^ 0x92) - 0x11; */

/* --- the canvas -------------------------------------------------------------*/

uint8_t *canvas_at(uint8_t x, uint8_t y)
{
    map0(PAGE_CANVAS + (y >> 5));
    return (uint8_t *)((uint16_t)(y & 31) << 8 | x);
}

void fill(uint8_t x, uint8_t y, uint16_t w, uint8_t h, uint8_t c)
{
    while (h--)
        memset(canvas_at(x, y++), c, w);
}

static void dot(uint8_t x, uint8_t y, uint8_t c)
{
    if (y < 192)
        *canvas_at(x, y) = c;
}

static void line_pass(uint8_t x, uint8_t y, uint8_t x1, uint8_t y1, uint8_t c, uint8_t wide)
{
    uint8_t dx = x1 > x ? x1 - x : x - x1, dy = y1 > y ? y1 - y : y - y1;
    uint8_t n = dx > dy ? dx : dy, i = n;
    int16_t ex = n >> 1, ey = n >> 1;
    int8_t sx = x1 > x ? 1 : -1, sy = y1 > y ? 1 : -1;

    for (;;) {
        if (wide) {
            dot(x - 1, y, c);
            dot(x + 1, y, c);
            dot(x, y - 1, c);
            dot(x, y + 1, c);
        } else {
            dot(x, y, c);
        }
        if (!i--)
            return;
        ex -= dx;
        if (ex < 0) {
            ex += n;
            x += sx;
        }
        ey -= dy;
        if (ey < 0) {
            ey += n;
            y += sy;
        }
    }
}

void line(uint8_t x0, uint8_t y0, uint8_t x1, uint8_t y1, uint8_t c, uint8_t edge)
{
    line_pass(x0, y0, x1, y1, edge, 1);
    line_pass(x0, y0, x1, y1, c, 0);
}

static uint8_t palette;                 /* of the picture on the canvas */

/* One row of a picture, with the pixels of index 227 left out. */
static void row_masked(uint8_t *to, const uint8_t *from, uint8_t w)
{
    uint8_t c;

    do {
        c = *from++;
        if (c != PIC_TRANSPARENT)
            *to = c;
        ++to;
    } while (--w);
}

void picture_top(uint8_t n, uint8_t x, uint8_t y, uint8_t rows)
{
    const own_t *p = own_pics + n;
    const part_t *part = own_parts + p->part;
    const uint8_t *from;
    uint8_t i, k;

    palette = p->set;
    while (rows) {
        k = p->rows < rows ? p->rows : rows;
        map1(part->page);
        if (p->w) {
            map0(PAGE_SCRATCH);
            dzx7_standard(WIN1 + part->at, WIN0);
            map1(PAGE_SCRATCH);
            from = WIN1;
            for (i = k; i; --i) {
                if (p->masked)
                    row_masked(canvas_at(x, y), from, p->w);
                else
                    memcpy(canvas_at(x, y), from, p->w);
                from += p->w;
                ++y;
            }
        } else {
            canvas_at(0, y);                    /* a full page of the canvas */
            dzx7_standard(WIN1 + part->at, WIN0);
            y += k;
        }
        rows -= k;
        ++part;
    }
}

void picture(uint8_t n, uint8_t x, uint8_t y)
{
    picture_top(n, x, y, own_pics[n].h);
}

static void part_copy(uint8_t page, uint8_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t rows, uint8_t back)
{
    uint8_t *p = WIN1, n = rows;

    map1(page);
    while (h--) {
        if (back)
            memcpy(canvas_at(x, y), p, w);
        else
            memcpy(p, canvas_at(x, y), w);
        p += w;
        ++y;
        if (!--n) {
            n = rows;
            p = WIN1;
            map1(++page);
        }
    }
}

void part_save(uint8_t page, uint8_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t rows)
{
    part_copy(page, x, y, w, h, rows, 0);
}

void part_load(uint8_t page, uint8_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t rows)
{
    part_copy(page, x, y, w, h, rows, 1);
}

/* --- text -------------------------------------------------------------------*/

/* A glyph is its width and 16 rows of 16 pixels, the first pixel in bit 15.
 * Row 11 is the line that letters stand on, column 2 their left edge. */
#define GLYPH 34
#define FIRST 32
#define GLYPH_COUNT 96

uint8_t gap;
uint8_t figures[6];
static uint8_t pen[16];

/* The strokes of the three fonts, at fixed places. */
static const uint16_t fonts[3] = { 0xB116, 0xB59F, 0xBCB2 };

static uint8_t *glyph_page(uint8_t font, uint8_t c)
{
    map1(PAGE_GLYPHS + (font >> 1));
    return WIN1 + (font == FONT_BIG ? GLYPH * GLYPH_COUNT : 0) + (uint16_t)(c - FIRST) * GLYPH;
}

/* Each half of a byte is a step: bit 2 across or up, bit 3 which way, bit 1 a
 * step in the other direction too, bit 0 a pixel. The low half is first. */
static void glyph_make(uint8_t font, uint8_t c)
{
    const uint8_t *base = ORIG(fonts[font]) + 2;
    const uint16_t *at = (const uint16_t *)(base + 2 * c);
    const uint8_t *p = base + at[0], *end = base + at[1];
    uint8_t *g = glyph_page(font, c);
    uint16_t *rows = (uint16_t *)(g + 2);
    uint8_t x = 2, y = 11, q, k, half, forward;

    memset(g, 0, GLYPH);
    if (p == end)
        return;
    *g = *p;
    while (++p != end) {
        q = *p;
        for (half = 0; half < 2; ++half) {
            k = q & 15;
            q >>= 4;
            forward = k & 8;
            if (k & 4)
                x += forward ? 1 : -1;
            else
                y -= forward ? 1 : -1;
            if (k & 2) {
                k += 10;
                forward = k & 8;
                if (k & 4)
                    x += forward ? 1 : -1;
                else
                    y -= forward ? 1 : -1;
            }
            if ((k & 1) && x < 16 && y < 16)
                rows[y] |= 0x8000 >> x;
        }
    }
}

void ink(uint8_t a, uint8_t b, uint8_t c)
{
    memset(pen, a, 6);
    memset(pen + 6, b, 3);
    memset(pen + 9, c, 7);
}

static uint8_t *glyph_from;
static uint8_t glyph_x, glyph_y;

/* Draws 16 rows from glyph_from at glyph_x and glyph_y. */
static void glyph_draw(void) __naked
{
    __asm
    ld hl, (_glyph_from)
    ld bc, #_pen
    ld a, (_glyph_y)
glyph_row:
    ld e, (hl)
    inc hl
    ld d, (hl)
    inc hl
    push af
    cp a, #192
    jr nc, glyph_next
    ld a, d
    or a, e
    jr z, glyph_next
    pop af
    push af
    push hl
    push bc
    ld l, a
    rlca
    rlca
    rlca
    and a, #7
    add a, #PAGE_CANVAS
    .db 0xED, 0x92, 0x50        ; nextreg 0x50,a
    ld a, l
    and a, #31
    ld h, a
    ld a, (_glyph_x)
    ld l, a
    ld a, (bc)
    ld c, a
    ex de, hl
glyph_pixel:
    add hl, hl
    jr nc, glyph_clear
    ld a, c
    ld (de), a
glyph_clear:
    inc e
    ld a, h
    or a, l
    jr nz, glyph_pixel
    pop bc
    pop hl
glyph_next:
    pop af
    inc a
    inc bc
    ld d, a
    ld a, (_glyph_y)
    add a, #16
    cp a, d
    ld a, d
    jr nz, glyph_row
    ret
    __endasm;
}
/* for (i = 0; i < 16; ++i)
 *     for (b = rows[i], x = glyph_x; b; b <<= 1, ++x)
 *         if (b & 0x8000 && glyph_y + i < 192) *canvas_at(x, glyph_y + i) = pen[i]; */

uint8_t text(uint8_t font, uint8_t x, uint8_t y, const uint8_t *s, uint8_t n)
{
    uint8_t c;

    glyph_y = y - 11;
    while (n--) {
        c = *s++;
        if (c < FIRST)
            continue;                           /* a figure that is left out */
        glyph_from = glyph_page(font, c);
        glyph_x = x - 2;
        x += *glyph_from + gap;
        glyph_from += 2;
        glyph_draw();
    }
    return x;
}

/* --- frames -----------------------------------------------------------------*/

uint8_t frame_ms;
uint16_t frames;
static volatile uint8_t ticks;
static uint8_t tick_seen, tick_ms;

static void tick(void)
{
    ++ticks;
}

typedef struct {
    uint8_t x, y, h;
    uint16_t w;
} rect_t;

#define RECTS 12
static rect_t rects[RECTS];
static uint8_t rect_count;

void show(uint8_t x, uint8_t y, uint16_t w, uint8_t h)
{
    rect_t *r = rects;
    uint8_t n;

    for (n = rect_count; n; --n, ++r)
        if (r->x == x && r->y == y && r->w == w && r->h == h)
            return;
    if (rect_count == RECTS)
        frame();
    r = rects + rect_count++;
    r->x = x;
    r->y = y;
    r->w = w;
    r->h = h;
}

static void rects_copy(void)
{
    rect_t *r = rects;
    uint8_t y, h, p;
    uint16_t at;

    for (; rect_count; --rect_count, ++r) {
        y = r->y;
        for (h = r->h; h; --h) {
            p = y >> 5;
            map0(SPO_PAGE_L2 + p);
            map1(PAGE_CANVAS + p);
            at = (uint16_t)(y & 31) << 8 | r->x;
            memcpy(WIN0 + at, WIN1 + at, r->w);
            ++y;
        }
    }
}

static uint8_t light = 7;
static uint8_t lit;                     /* the palette that shows */

/* The palette at a brightness of 0 to 7. */
static void palette_write(uint8_t select, uint8_t set, uint8_t to)
{
    const uint8_t *p = WIN1 + (uint16_t)(set & 15) * 512;
    uint8_t i = 0, a, r, g, b;

    map1(PAGE_PALETTES + (set >> 4));
    ZXN_NEXTREGA(REG_PALETTE_CONTROL, select);
    ZXN_NEXTREG(REG_PALETTE_INDEX, 0);
    do {
        a = *p++;
        r = a >> 5;
        g = (a >> 2) & 7;
        b = (uint8_t)(a << 1 & 6) | *p++;
        if (to != 7) {
            r = r * to / 7;
            g = g * to / 7;
            b = b * to / 7;
        }
        ZXN_NEXTREGA(REG_PALETTE_VALUE_16, (uint8_t)(r << 5) | (uint8_t)(g << 2) | b >> 1);
        ZXN_NEXTREGA(REG_PALETTE_VALUE_16, b & 1);
    } while (++i);
}

static void palette_light(uint8_t to)
{
    light = to;
    palette_write(RPC_SELECT_LAYER_2_PALETTE_0, lit, to);
}

void dark(void)
{
    uint8_t n;

    for (n = 0; n < SPRITES; ++n)
        sprites[n].on = 0;
    while (light) {
        frame();
        palette_light(light > 1 ? light - 2 : 0);
    }
}

void show_all(void)
{
    uint8_t p;

    dark();
    rect_count = 0;
    lit = palette;
    for (p = 0; p < 6; ++p) {
        map0(SPO_PAGE_L2 + p);
        map1(PAGE_CANVAS + p);
        sp_dma_copy(WIN1, WIN0, 8192);
    }
    while (light < 7) {
        frame();
        palette_light(light + 2 > 7 ? 7 : light + 2);
    }
}

/* --- sprites ----------------------------------------------------------------*/

sprite_t sprites[SPRITES];

static void sprites_move(void)
{
    sprite_t *s = sprites;
    uint8_t n;

    for (n = 0; n < SPRITES; ++n, ++s)
        if (s->on)
            sp_spr_attr4_set(n, (uint16_t)s->x + 24, s->y + 24, s->icon,
                             s->mirror ? SP_SPR_VISIBLE | SP_SPR_XMIRROR : SP_SPR_VISIBLE);
        else
            sp_spr_hide(n);
}

/* --- keys -------------------------------------------------------------------*/

uint8_t key_last, key_now;
static uint8_t key_time;

static const uint8_t left_keys[5] = { '1', '2', '3', '4', '5' };
static const uint8_t right_keys[5] = { '0', '9', '8', '7', '6' };

static uint8_t key_scan(void)
{
    uint8_t i, a = z80_inp(0xF7FE), b = z80_inp(0xEFFE);

    for (i = 0; i < 5; ++i) {
        if (!(a & 1))
            return left_keys[i];
        if (!(b & 1))
            return right_keys[i];
        a >>= 1;
        b >>= 1;
    }
    if (!(z80_inp(0xBFFE) & 1))
        return KEY_ENTER;
    if (!(z80_inp(0x7FFE) & 1))
        return KEY_SPACE;
    if (z80_inp(0xFDFE) & 1)
        return KEY_NONE;
    if (!(z80_inp(0xFEFE) & 1))
        return 'A';                             /* CAPS SHIFT and A */
    i = z80_inp(0x7FFE) & 2;
    if (!i)
        ZXN_NEXTREG(REG_RESET, 0x01);           /* SYMBOL SHIFT and A */
    return KEY_NONE;
}

/* A held key comes again after 0.7 s, and then every 0.1 s, as on a Spectrum. */
static void keys_read(void)
{
    uint8_t k = key_scan(), t = frame_ms >> 2;

    if (k != key_now) {
        key_now = k;
        key_time = 700 / 4;
        if (k)
            key_last = k;
    } else if (k) {
        if (key_time > t) {
            key_time -= t;
        } else {
            key_time = 100 / 4;
            key_last = k;
        }
    }
    if (key_last == 'A') {
        key_last = 0;
        again();
    }
}

void frame(void)
{
    uint8_t n;

    while (ticks == tick_seen)
        ;
    n = ticks - tick_seen;
    tick_seen += n;
    frames += n;
    frame_ms = n > 8 ? 160 : n * tick_ms;
    sprites_move();
    rects_copy();
    keys_read();
}

static uint8_t refresh(void) __naked
{
    __asm
    ld a, r
    ld l, a
    ret
    __endasm;
}

uint16_t chance_seed(void)
{
    /* R counts instructions, and the frames those since the start. */
    return frames * 257 + refresh();
}

/* --- start ------------------------------------------------------------------*/

/* 32 bytes on a boundary of 32, inside these. */
static uint8_t vectors[63];

void low_start(void)
{
    uint8_t f, c;

    tick_ms = sp_video_is_60hz() ? 17 : 20;
    ZXN_NEXTREGA(REG_MMU2, PAGE_ORIG + 2);
    ZXN_NEXTREGA(REG_MMU3, PAGE_ORIG + 3);
    unscramble();
    for (f = 0; f < 3; ++f) {
        c = f == FONT_BIG ? 122 : f == FONT_TINY ? 95 : 126;    /* the last letter */
        do {
            glyph_make(f, c);
        } while (--c >= FIRST);
    }
    ZXN_NEXTREG(REG_FALLBACK_COLOR, 0);
    ZXN_NEXTREG(REG_GLOBAL_TRANSPARENCY_COLOR, 0xE3);
    palette_light(0);                           /* the loading screen goes */
    palette_write(RPC_SELECT_SPRITES_PALETTE_0, own_pics[OWN_DRIVE_ICONS].set, 7);
    sp_spr_transparency_set(PIC_TRANSPARENT);
    sp_spr_hide_all(0, 0);
    map1(own_parts[own_pics[OWN_DRIVE_ICONS].part].page);
    map0(PAGE_SCRATCH);
    dzx7_standard(WIN1 + own_parts[own_pics[OWN_DRIVE_ICONS].part].at, WIN0);
    sp_spr_8bpp_pattern_upload(0, 8, WIN0);
    /* 0x40: the lowest number is on top, so nothing covers the car */
    sp_spr_layers_set(RSLS_SPRITES_VISIBLE | RSLS_LAYER_PRIORITY_SLU | 0x40);
    sp_irq_im2_on((void *)(((uint16_t)vectors + 31) & 0xFFE0), tick);
}
