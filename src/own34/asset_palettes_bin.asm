; sp.py asset: gfx/own/palettes.bin
; symbol: palettes_bin
; Written by sp.py asset add --no-size. Remove it with: sp.py asset remove palettes_bin own34
; palettes_bin is the first byte of gfx/own/palettes.bin. No length is stored after the data.

SECTION BANK_34

PUBLIC _palettes_bin

_palettes_bin:
    BINARY "../../gfx/own/palettes.bin"
