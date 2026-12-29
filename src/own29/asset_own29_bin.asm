; sp.py asset: gfx/own/own29.bin
; symbol: own29_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own29_bin own29
; own29_bin is the first byte of gfx/own/own29.bin. No length is stored after the data.

SECTION BANK_29

PUBLIC _own29_bin

_own29_bin:
    BINARY "../../gfx/own/own29.bin"
