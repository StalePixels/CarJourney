#!/usr/bin/env python3
"""Decodes every item of map.json from the original, and writes what it finds to
build/map/: glyphs.png, lines.png, texts.txt. It stops at an item that does not
decode, and lists the bytes of the file that are in no item.

usage: tools/map/check.py
"""
import json
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from memory import memory  # noqa: E402

BASE = 0x4000


class Page:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, bytearray(w * h)

    def dot(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.p[y * self.w + x] = 255

    def line(self, x0, y0, x1, y1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            self.dot(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n))

    def save(self, name):
        raw = b''.join(b'\0' + bytes(self.p[y * self.w:(y + 1) * self.w]) for y in range(self.h))
        chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
        with open(os.path.join(TOP, 'build', 'map', name), 'wb') as f:
            f.write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', self.w, self.h, 8, 0, 0, 0, 0))
                    + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))


def glyphs(m, a, end, page, at):
    """A count, the places of the glyphs, then for each one its width and steps
    of half a byte."""
    word = lambda p: m[p] + 256 * m[p + 1]
    count = word(a)
    x, y = 4, at
    for c in range(count + 1):
        p, q = a + 2 + word(a + 2 + 2 * c), a + 2 + word(a + 4 + 2 * c)
        if not p <= q <= end:
            sys.exit(f'0x{a:04X}: glyph {c} is not inside its item')
        if p == q:
            continue
        gx, gy, wide = x, y, 0
        for b in m[p + 1:q]:
            for k in (b & 15, b >> 4):
                for step in ((k, k + 10 & 15) if k & 2 else (k,)):
                    d = 1 if step & 8 else -1
                    if step & 4:
                        gx += d
                    else:
                        gy -= d
                if k & 1:
                    page.dot(gx, gy)
                    wide = max(wide, gx - x)
        x += wide + 5
        if x > page.w - 110:
            x, y = 4, y + 22
    if a + 2 + word(a + 4 + 2 * count) != end:
        sys.exit(f'0x{a:04X}: its glyphs end at 0x{a + 2 + word(a + 4 + 2 * count):04X}, not at 0x{end:04X}')
    return y + 60


def lines(m, a, end, page, at):
    word = lambda p: m[p] + 256 * m[p + 1]
    count, p, x = word(a), a + 2, 4
    for _ in range(count + 1):
        n = word(p)
        p += 2
        gx, gy = x, at
        for q in range(p, p + n, 2):
            dx, dy = m[q] - 256 * (m[q] >> 7), (m[q + 1] & 127) - 128 * (m[q + 1] >> 6 & 1)
            if m[q + 1] & 128:
                page.line(gx, gy, gx + dx, gy - dy)
            gx, gy = gx + dx, gy - dy
        p += n
        x += 110
    if p != end:
        sys.exit(f'0x{a:04X}: its lines end at 0x{p:04X}, not at 0x{end:04X}')


def messages(m, a, end, out):
    word = lambda p: m[p] + 256 * m[p + 1]
    p = a + 2
    for n in range(word(a) + 1):
        size = word(p)
        text = ''.join(chr(b) if 32 <= b < 127 else '.' for b in m[p + 2:p + 2 + size])
        out.write(f'{n:3d} 0x{p + 2:04X} {text}\n')
        p += 2 + size
    if p != end:
        sys.exit(f'0x{a:04X}: its messages end at 0x{p:04X}, not at 0x{end:04X}')


def main():
    with open(os.path.join(TOP, 'original', 'Car Journey.tzx'), 'rb') as f:
        tape = f.read()
    m = bytes(BASE) + memory(tape)
    with open(os.path.join(HERE, 'map.json')) as f:
        items = json.load(f)
    os.makedirs(os.path.join(TOP, 'build', 'map'), exist_ok=True)
    sheet, shapes, y = Page(700, 520), Page(560, 200), 14
    used = bytearray(len(tape))
    with open(os.path.join(TOP, 'build', 'map', 'texts.txt'), 'w') as out:
        for i in items:
            for p in i['pieces']:
                a, n = p['offset'], p['length']
                if a + n > len(tape):
                    sys.exit(f"{i['id']}: outside the file")
                if any(used[a:a + n]):
                    sys.exit(f"{i['id']}: shares bytes with another item")
                used[a:a + n] = b'\1' * n
            if 'address' not in i:
                continue
            a = int(i['address'], 16)
            end = a + i['pieces'][0]['length']
            if i['pieces'][0]['offset'] != a - BASE + 215:
                sys.exit(f"{i['id']}: the address and the place in the file do not agree")
            if i['kind'] == 'glyphs':
                y = glyphs(m, a, end, sheet, y)
            elif i['kind'] == 'lines':
                lines(m, a, end, shapes, 190 if 'coast' in i['id'] else 60)
            elif i['kind'] == 'messages':
                messages(m, a, end, out)
            elif i['kind'] == 'table' and 'name' in i['used_by']:
                out.write(f"{i['id']} {bytes(b if 32 <= b < 127 else 46 for b in m[a:end]).decode()}\n")
    sheet.save('glyphs.png')
    shapes.save('lines.png')
    free, a = [], 0
    while a < len(used):
        if used[a]:
            a += 1
            continue
        b = a
        while b < len(used) and not used[b]:
            b += 1
        free.append(f'{a}:{b - a}')
        a = b
    print(f'{len(items)} items decode. In no item:', ' '.join(free) or 'nothing')


if __name__ == '__main__':
    main()
