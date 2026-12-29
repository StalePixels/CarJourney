; sp.py asset: gfx/own/own28.bin
; symbol: own28_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own28_bin own28
; own28_bin is the first byte of gfx/own/own28.bin. No length is stored after the data.

SECTION BANK_28

PUBLIC _own28_bin

_own28_bin:
    BINARY "../../gfx/own/own28.bin"
