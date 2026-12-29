#!/bin/sh
# original.sh OUT: one run of the original, with the CAR_ variables of original.lua.
# PINESY is the MAME binary, CAR_ROM the 16K ROM of a 48K Spectrum.
: "${PINESY:?the Pinesy binary}" "${CAR_ROM:?the ROM of a 48K Spectrum}"
top=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$1"; CAR_OUT=$(cd "$1" && pwd); export CAR_OUT
export CAR_TAPE="${CAR_TAPE:-$top/original/Car Journey.tzx}" SDL_VIDEODRIVER=dummy
w="$CAR_OUT/mame"; mkdir -p "$w/roms/spectrum"; cp "$CAR_ROM" "$w/roms/spectrum/spectrum.rom"
timeout -k 5 "${CAR_TIME:-100}" "$PINESY" -- spectrum -rompath "$w/roms" -video none -sound none -nothrottle -skip_gameinfo \
    -noplugins -autoboot_script "$top/test/original.lua" -autoboot_delay 0 -cfg_directory "$w" -nvram_directory "$w" \
    -snapshot_directory "$w" -homepath "$w" 2>&1 | grep -v Average
