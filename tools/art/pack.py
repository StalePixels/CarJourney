#!/usr/bin/env python3
"""Packs the drawn pictures for the program, with every pixel as it is.

usage: tools/art/pack.py

It reads the palette PNGs in art/ and writes gfx/own/ownNN.bin, one for each
16K bank, and src/play/own.h and own.c. All of these are in git, so a build
does not need this program. It needs Pillow, numpy and z88dk's zx7
(Z88DK_ZX7, or z88dk-zx7 on the PATH).

The pictures of a set have one palette. Indexes 228 to 254 of every palette are
the colours of the program's own text and lines, the same in each set.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLEAR = 227
PENS = 228
BANKS = [26, 27, 28, 29, 30, 31, 32, 33, 34, 42, 43, 44, 45, 46, 47, 17, 18, 19, 22, 23, 24]

SCENES = ['title', 'crash', 'breakdown', 'police', 'delivered', 'collected', 'late_deliver', 'late_collect', 'no_room',
          'petrol', 'traffic', 'closed', 'year', 'rich', 'jail', 'totals']
# (set, files). A * marks a picture with transparent pixels, index 255 in the PNG.
SETS = [
    ('drive', ['screen', 'home', 'sign_motorway*', 'sign_road*', 'limit*', 'national*', 'danger*', 'slippery*', 'works*',
               'icons*']),
    ('hire', ['screen', 'car', 'estate', 'van', 'large_van']),
    ('contracts', ['screen']),
    ('account', ['screen', 'mat_credit', 'mat_debt', 'coin*', 'sack*', 'bar*']),
]

# The program's colours: levels of red, green and blue from 0 to 7.
COLOURS = [
    ('BLACK', '000'), ('WHITE', '777'), ('PALE', '556'), ('FAINT', '333'), ('INK', '112'), ('NIGHT', '012'),
    ('GOLD0', '774'), ('GOLD1', '762'), ('GOLD2', '640'), ('AMBER0', '761'), ('AMBER1', '740'),
    ('GREEN0', '473'), ('GREEN1', '152'), ('GREEN2', '031'), ('RED0', '754'), ('RED1', '711'), ('RED2', '500'),
    ('BLUE0', '467'), ('BLUE1', '247'), ('BLUE2', '024'), ('ROAD', '777'), ('ROAD_EDGE', '113'),
    ('LANE', '763'), ('LANE_EDGE', '320'), ('CHOICE', '771'), ('CHOICE_EDGE', '700'), ('ROW', '773'),
]


def zx7(data):
    with tempfile.TemporaryDirectory() as t:
        a, b = os.path.join(t, 'a'), os.path.join(t, 'b')
        with open(a, 'wb') as f:
            f.write(data)
        subprocess.run([os.environ.get('Z88DK_ZX7', 'z88dk-zx7'), a, b], check=True, stdout=subprocess.DEVNULL)
        with open(b, 'rb') as f:
            return f.read()


def load(path, masked):
    im = Image.open(os.path.join(TOP, 'art', path + '.png'))
    if im.mode != 'P':
        sys.exit(f'{path}: not a palette PNG')
    a = np.array(im)
    p = np.array(im.getpalette() + [0] * 768)[:768].reshape(256, 3)
    levels = np.round(p * 7 / 255).astype(int)
    used = np.unique(a)
    if masked:
        a = np.where(a == 255, CLEAR, a)
        used = used[used != 255]
    if used.max() >= CLEAR:
        sys.exit(f'{path}: uses index {used.max()}')
    if (np.round(levels[used] * 255 / 7) != p[used]).any():
        sys.exit(f'{path}: a colour is not one of the Next')
    if (levels[used] == (7, 0, 3)).all(1).any():
        sys.exit(f'{path}: uses the transparent colour')
    return a.astype('uint8'), levels, used


def main():
    if len(COLOURS) > 255 - PENS:
        sys.exit('too many colours for the program')
    palettes, rows, parts = [], [], []
    for name, files in [(s, ['scenes/' + s]) for s in SCENES] + [(s, [f'{s}/{f}' for f in fs]) for s, fs in SETS]:
        table, known = np.zeros((256, 3), int), set()
        for f in files:
            masked = f.endswith('*')
            f = f.rstrip('*')
            a, levels, used = load(f, masked)
            for i in used:
                if i in known and (table[i] != levels[i]).any():
                    sys.exit(f'{f}: index {i} has another colour than in its set')
                table[i] = levels[i]
                known.add(i)
            h, w = a.shape
            step = 8192 // w
            title = f.split('/')[1] if f.startswith('scenes/') else f.replace('/', '_')
            rows.append((title.upper(), w, h, min(step, 255), len(palettes), masked, len(parts)))
            for y in range(0, h, step):
                parts.append(zx7(a[y:y + step].tobytes()))
        table[CLEAR] = (7, 0, 3)
        for i, (_, c) in enumerate(COLOURS):
            table[PENS + i] = [int(v) for v in c]
        palettes.append((name, table))
    # each part is inside one 8K page: the largest first
    pages, where = [], {}
    for n in sorted(range(len(parts)), key=lambda n: -len(parts[n])):
        for i, page in enumerate(pages):
            if len(page) + len(parts[n]) <= 8192:
                break
        else:
            i = len(pages)
            pages.append(bytearray())
        where[n] = (i, len(pages[i]))
        pages[i] += parts[n]
    if len(pages) & 1:
        pages.append(bytearray())
    banks = len(pages) // 2
    if banks > len(BANKS):
        sys.exit(f'the pictures need {banks} banks')
    own = os.path.join(TOP, 'gfx', 'own')
    os.makedirs(own, exist_ok=True)
    for f in os.listdir(own):
        if f.startswith('own') and f.endswith('.bin'):
            os.remove(os.path.join(own, f))
    for b in range(banks):
        with open(os.path.join(own, f'own{BANKS[b]}.bin'), 'wb') as f:
            f.write(b''.join(bytes(p).ljust(8192, b'\0') for p in pages[2 * b:2 * b + 2]))
    head = '/* Written by tools/art/pack.py. Do not edit. */\n'
    with open(os.path.join(TOP, 'src', 'play', 'own.h'), 'w') as f:
        f.write(head + '''#ifndef OWN_H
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

''')
        for n, r in enumerate(rows):
            f.write(f'#define OWN_{r[0]} {n}    /* {r[1]} x {r[2]} */\n')
        f.write('\n/* The colours of the program, in every palette. */\n')
        for i, (name, _) in enumerate(COLOURS):
            f.write(f'#define C_{name} {PENS + i}\n')
        f.write('\n#endif\n')
    with open(os.path.join(TOP, 'src', 'play', 'own.c'), 'w') as f:
        f.write(head + '#include "own.h"\n\nconst own_t own_pics[] = {\n')
        for _, w, h, step, palette, masked, first in rows:
            f.write(f'    {{ {w & 255}, {h}, {step}, {first}, {palette}, {int(masked)} }},\n')
        f.write('};\n\nconst part_t own_parts[] = {\n')
        for n in range(len(parts)):
            page, at = where[n]
            f.write(f'    {{ {BANKS[page // 2] * 2 + (page & 1)}, {at} }},\n')
        f.write('};\n')
    data = bytearray()
    for _, table in palettes:
        for r, g, b in table:
            data += bytes([r << 5 | g << 2 | b >> 1, b & 1])
    with open(os.path.join(own, 'palettes.bin'), 'wb') as f:
        f.write(data)
    print(f'{len(rows)} pictures, {len(palettes)} palettes, {sum(map(len, parts))} bytes in {banks} banks:',
          *BANKS[:banks])


if __name__ == '__main__':
    main()
