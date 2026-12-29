#!/usr/bin/env python3
"""The memory of the running game, from 0x4000 on, out of the tape.

usage: memory.py TAPE.tzx OUT.bin

The tape's one block of code is at 215. The original changes the bytes from
0x61A8 to 0xE476 in place before it starts; docs/map.md says how.
"""
import sys

START, LENGTH = 215, 42151
FIRST, END = 0x61A8, 0xE477


def memory(tape):
    """The 42151 bytes from 0x4000, as the game sees them."""
    data = bytearray(tape[START:START + LENGTH])
    for a in range(FIRST - 0x4000, END - 0x4000):
        data[a] = ((data[a] ^ 0x92) - 0x11) & 0xFF
    return bytes(data)


if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as f, open(sys.argv[2], 'wb') as g:
        g.write(memory(f.read()))
