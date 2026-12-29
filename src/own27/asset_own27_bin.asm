; sp.py asset: gfx/own/own27.bin
; symbol: own27_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own27_bin own27
; own27_bin is the first byte of gfx/own/own27.bin. No length is stored after the data.

SECTION BANK_27

PUBLIC _own27_bin

_own27_bin:
    BINARY "../../gfx/own/own27.bin"
