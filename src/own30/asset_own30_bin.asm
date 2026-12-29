; sp.py asset: gfx/own/own30.bin
; symbol: own30_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove own30_bin own30
; own30_bin is the first byte of gfx/own/own30.bin. No length is stored after the data.

SECTION BANK_30

PUBLIC _own30_bin

_own30_bin:
    BINARY "../../gfx/own/own30.bin"
