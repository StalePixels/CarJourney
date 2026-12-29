; sp.py asset: gfx/own/own26.bin
; symbol: own26_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own26_bin own26
; own26_bin is the first byte of gfx/own/own26.bin. No length is stored after the data.

SECTION BANK_26

PUBLIC _own26_bin

_own26_bin:
    BINARY "../../gfx/own/own26.bin"
