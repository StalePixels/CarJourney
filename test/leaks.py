#!/usr/bin/env python3
"""Looks for the original in what others get: the NEX, and every file that git
would take. A row of 16 bytes of the original counts, as it is on the tape and
as the game sees it, unless it has at most 4 different values. The table of the keys, 0x9925 to
0x9976, does not count: z88dk's own library has the keys of a Spectrum in the
same order.

usage: test/leaks.py [NEX]
"""
import os
import subprocess
import sys

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(TOP, 'tools', 'map'))
from memory import memory  # noqa: E402

N = 16


def main():
    with open(os.path.join(TOP, 'original', 'Car Journey.tzx'), 'rb') as f:
        tape = f.read()
    rows = {}
    for name, data in (('tape', tape[215:]), ('memory', memory(tape))):
        for a in range(len(data) - N):
            row = data[a:a + N]
            if len(set(row)) > 4 and not 0x9925 <= a + 0x4000 <= 0x9976:
                rows.setdefault(row, f'{name} 0x{a + 0x4000:04X}')
    names = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=TOP,
                           capture_output=True, text=True, check=True).stdout.split('\n')
    files = [os.path.join(TOP, n) for n in names if n and os.path.isfile(os.path.join(TOP, n))]
    files.append(sys.argv[1] if len(sys.argv) > 1 else os.path.join(TOP, 'build', 'release', 'CarJourney.nex'))
    bad = 0
    for path in files:
        with open(path, 'rb') as f:
            data = f.read()
        hits = [(a, rows[data[a:a + N]]) for a in range(len(data) - N) if data[a:a + N] in rows]
        if hits:
            bad += 1
            print(f'{os.path.relpath(path, TOP)}: {len(hits)} rows, the first at {hits[0][0]} is {hits[0][1]}')
    print(f'{len(files)} files, {bad} with a row of the original')
    return bad > 0


if __name__ == '__main__':
    sys.exit(main())
