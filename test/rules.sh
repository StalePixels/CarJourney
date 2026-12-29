#!/bin/sh
# rules.sh FIRST LAST: random games on the original, one for each number, each
# played again by the new rules. They must agree on every state. CAR_SCENE is
# year or rich: the games then start close to the end of the year, or close to
# the balance that ends the game. CAR_BAG has the keys that the player takes.
: "${PINESY:?the Pinesy binary}" "${CAR_ROM:?the ROM of a 48K Spectrum}"
cd "$(dirname "$0")/.." || exit 1
mkdir -p build/test
python3 tools/map/memory.py "original/Car Journey.tzx" build/test/memory.bin
cc -std=c99 -DHOST -O1 -Wall -Wno-implicit-fallthrough -Isrc/play -o build/test/replay test/host/replay.c src/play/rules.c src/play/game.c || exit 1
for b in $(seq "$1" "$2"); do
    (
    log="$PWD/build/test/game$b.txt"
    CAR_LOG="$log" CAR_BOT=$b CAR_SEED=1234 CAR_END="${CAR_END:-600}" CAR_TIME=50 test/original.sh "build/test/game$b" > /dev/null
    echo "game $b: $(build/test/replay build/test/memory.bin "$log" $CAR_SCENE)"
    ) &
    [ $((b % 12)) = 0 ] && wait
done
wait
