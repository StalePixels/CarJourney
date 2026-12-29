; sp.py asset: gfx/own/own33.bin
; symbol: own33_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own33_bin own33
; own33_bin is the first byte of gfx/own/own33.bin. No length is stored after the data.

SECTION BANK_33

PUBLIC _own33_bin

_own33_bin:
    BINARY "../../gfx/own/own33.bin"
