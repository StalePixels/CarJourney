; sp.py asset: gfx/own/own31.bin
; symbol: own31_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own31_bin own31
; own31_bin is the first byte of gfx/own/own31.bin. No length is stored after the data.

SECTION BANK_31

PUBLIC _own31_bin

_own31_bin:
    BINARY "../../gfx/own/own31.bin"
