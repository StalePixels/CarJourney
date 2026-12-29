; sp.py asset: gfx/own/own32.bin
; symbol: own32_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own32_bin own32
; own32_bin is the first byte of gfx/own/own32.bin. No length is stored after the data.

SECTION BANK_32

PUBLIC _own32_bin

_own32_bin:
    BINARY "../../gfx/own/own32.bin"
