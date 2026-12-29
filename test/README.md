# Tests

They need the original in `original/`, and MAME through Pinesy.

| Variable | What it is |
|---|---|
| `PINESY` | the Pinesy binary |
| `CAR_ROM` | the 16K ROM of a 48K Spectrum |
| `HARNESS` | the folder of the pinesy harness |
| `CAR_BUILD` | `debug` or `release`, the build to test |

## The rules against the original

```
test/rules.sh 1 12
```

A player that takes keys at random plays the original in MAME's 48K Spectrum, one game for each number. `host/replay.c` plays the same keys with `src/play/rules.c` and `game.c` on this computer, and compares the whole state after each key and at every 7th minute. `CAR_SCENE=year` starts close to the end of the year, and `CAR_SCENE=rich` close to the balance that ends the game.

## The program on the Next

```
test/next/random.sh 1 8
```

The same with the NEX on MAME's Next, with all the drawing. `CAR_SNAPS` is a folder for a picture of each kind of screen.

Three scenarios for the harness need `CAR_GAME`, the full path of this project. The first two also need `build/next/tape.tzx`, a copy of the original, because the harness takes no name with a space:

- `next/tour.scn`: the screens on level four.
- `next/drive.scn`: a drive on level two at the pace of the game. With `next/pace.lua` as `PINESY_HARNESS_PROBE` and the link map as `CAR_MAP`, its log has the time of each minute.
- `next/nbn.scn`: the download of the original, at real speed.

## The map

`tools/map/check.py` decodes every item of `tools/map/map.json` from the original.

## What others get

`test/leaks.py` looks for the original in the NEX and in every file that git would take.
