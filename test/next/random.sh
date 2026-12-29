#!/bin/sh
# random.sh FIRST LAST: random games on the program, one for each number, each
# played again by the rules on this computer. HARNESS: the folder of the pinesy
# harness. CAR_BUILD: debug or release.
: "${HARNESS:?the folder of the pinesy harness}"
cd "$(dirname "$0")/../.." || exit 1
CAR_GAME=$(pwd); export CAR_GAME CAR_BUILD="${CAR_BUILD:-release}"
export CAR_MAP="$CAR_GAME/build/$CAR_BUILD/tmp/CarJourney.map"
mkdir -p build/next; cp "original/Car Journey.tzx" build/next/tape.tzx
python3 tools/map/memory.py "original/Car Journey.tzx" build/next/memory.bin
cc -std=c99 -DHOST -O1 -w -Isrc/play -o build/next/replay test/host/replay.c src/play/rules.c src/play/game.c || exit 1
for b in $(seq "$1" "$2"); do
    (
    sed "s/^seconds .*/seconds ${CAR_SECONDS:-200}/" test/next/random.scn > "build/next/random$b.scn"
    CAR_SNAPS="${CAR_SNAPS:+$CAR_SNAPS/$b}"; export CAR_SNAPS; [ -z "$CAR_SNAPS" ] || mkdir -p "$CAR_SNAPS"
    CAR_LOG="$CAR_GAME/build/next/random$b.txt" CAR_BOT=$b PINESY_HARNESS_PROBE="$CAR_GAME/test/next/random.lua" \
        "$HARNESS/run.py" "build/next/random$b.scn" > "build/next/random$b.out" 2>&1
    echo "game $b: $(build/next/replay build/next/memory.bin "build/next/random$b.txt" $CAR_SCENE)"
    ) &
done
wait
