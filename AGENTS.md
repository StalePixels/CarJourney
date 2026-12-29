# Car Journey

A NEX program for the ZX Spectrum Next, written in C for z88dk with zsdcc. It uses
the framework at `lib/gitinit2gameshit` (the `sp_` functions).

## Where to read

- The framework's `README.md`, then `docs/tools.md` and `docs/getting-started.md`.
- One doc per library folder in the framework's `docs/`. Read a folder's doc
  before you call its functions: it gives each function's arguments, the MMU
  slots and registers it changes, the library functions it calls, and where it
  may be linked.

## How this project is built

- `Makefile` is the hand-written build. It includes `banks.mk`.
- `banks.mk` belongs to `sp.py`. Do not edit it; run `sp.py` to change it.
- `src/main.lst` lists the files compiled into main memory. Each bank has
  `src/<bank>/<bank>.lst`. Paths in a `.lst` are relative to the `.lst`.
  A line `@path.lst` takes in another list; `sp.py lib add` writes one for a
  library function with a list of its own (the framework's docs/tools.md).
- `make` builds `build/debug/CarJourney.nex`. `make release` builds `build/release/CarJourney.nex`,
  with zsdcc's slower, deeper register allocator search. Each type builds only
  what changed in its own folder: change type without `make clean`.

## Use sp.py, not hand edits

`sp.py` is `lib/gitinit2gameshit/tools/sp.py`. Run it from this directory.

- `sp.py bank add NAME NUMBER` makes a 16K bank and adds it to `banks.mk`.
  `sp.py bank add NAME PAGE --page` makes an 8K page instead.
- `sp.py bank list` shows main memory and the banks, with their files.
- `sp.py lib add FUNCTION BANK` adds a library function, and every library
  function it calls, to a list. `BANK` is a bank name, a bank number, a page
  name, or `main`. Read its warnings: they quote the doc rules about where the
  function may be linked.
- `sp.py core set VERSION` states the core version the project requires, for
  example 3.03.03. A framework folder that needs a newer core stops the build.
- `sp.py check` compiles every framework file.
- `sp.py size` lists the bytes that each bank and page uses and has free, after
  a build. With a bank or page name, or `main`, it lists what is in it.
- `sp.py trk compile SONG.spm --out FILE` compiles a song for the music player,
  the framework's `tracker` folder (`docs/tracker.md`).

Your own `.c` files go in the `.lst` of the bank, or of main memory, where they
belong. Code in a bank runs at 0xC000; call it from main memory with `sp_far16`
or `sp_far16_ptr`. Code in a page runs at 0xC000 too; call it with `sp_far8` or
`sp_far8_ptr` (see the framework's `docs/mem.md`).

## The original game

The program reads its graphics and data from the original files on the SD card.

**Nothing of the original goes into git, the NEX or a release zip**: no code, no
data, no picture made from it. `.gitignore` covers the original files and the
finished PNGs. Masks and palettes are tracked.

- `game.cfg` has the original files, their size and CRC32, the server, the
  start-up screen's text and colours, and the place of the loading screen.
  `tools/config.py` checks it and writes `src/config.h`.
- A `.z80` file is unpacked to RAM at start-up, from its `page` in `game.cfg` on.
  A place in it is a place in the unpacked memory, in every table, tool and call.
  `tools/originals.py` gives the tools those bytes.
- `src/spooge.h` has the memory plan, the results and the start-up.
- `src/disk/disk.h` is the interface for the game: load a group of pictures and
  its data, load a palette, find a picture, read any bytes of an original file.
- `gfx/pictures.json` has the tables of the pictures and the data.
  `tools/pack.py` writes `src/disk/pics.h` and `src/disk/regions.h` from it.
  `gfx/README.md` describes the tables, the masks and `tools/masks.py`.
- `spooge.mk` has the build rules for all of these. The `Makefile` includes it.

Do not edit `src/config.h`, `src/disk/pics.h` or `src/disk/regions.h`: `make`
writes them. A change to the tables can change the numbers in them.

The pages `boot` (40) and `disk` (41) run at 0xC000. Main memory calls them with
`sp_far8` and `sp_far8_ptr`, and a request or a file name for them is in main
memory. The start-up runs with interrupts off. `src/boot/net.lst` has the
network functions, and `make` leaves it out when no file has an `nbn_path`.

RAM from page 48 up is the game's. `gfx/pictures.json` gives out the pages that
the original's data and pictures use, and `game.cfg` those of a `.z80`.
`src/spooge.h` has the ones below.

## This game

`docs/map.md` has the rules of the original, and nothing here needs its code. The original is always the same file, so its tables and words are constants: `src/play/texts.h` and the tables at the head of `src/play/rules.c`. Nothing parses the file in play.

| File | What it does |
|---|---|
| `src/main.c` | the start-up, then the read of 0x8000 to 0xBFFF of the original |
| `src/play/rules.c` | the rules: random numbers, contracts, hazards, the clock, the road |
| `src/play/game.c` | the course of the game: screens, keys, money. In the view's bank |
| `src/play/view.h` | what game.c asks of the view. `test/host/replay.c` has another view, with no screen |
| `src/view/view.c` | all the drawing |
| `src/play/low.c` | canvas, pictures, text, frames, sprites, keys |
| `src/play/own.h`, `own.c`, `gfx/own/` | the pictures, packed by `tools/art/pack.py` |

**Memory in play.** MMU0 and MMU1 are windows for drawing: the ROM is out, so no file call can follow `low_start`. MMU2 and MMU3 hold pages 50 and 51, the original from 0x8000 on, which `ORIG(address)` reads. Main memory is at 0x8000. Bank 16, the view and `game.c`, stays at 0xC000, so main memory calls it directly.

| Pages | What is there |
|---|---|
| 18 to 23 | Layer 2 |
| 32, 33 | the view and the course of the game |
| 50, 51 | the original |
| 52 to 67 | the pictures, packed |
| 68, 69 | the palettes, 512 bytes for each set |
| 70 to 75 | the canvas |
| 76 to 83 | a picture while it is unpacked, the dial, the fonts, the map |

**Drawing.** Everything goes on the canvas. `show` marks a part for the next frame, and `show_all` brings a new screen from black. `frame` copies the marked parts, moves the sprites and reads the keys. The view_ functions for the clock, the speed and the fuel only make a mark, and `frame_draw` draws them once in a frame. The driving screen is drawn when the next frame needs it (`stale`), because an event can come first.

**Time.** `view_wait` takes milliseconds of the original and carries the rest, so the game has the same pace at 50 and at 60 Hz. The numbers are at the head of `game.c`.

**Pictures.** `tools/art/README.md` has the rules for them. Change one with its program, then run `tools/art/pack.py`. Indexes 228 to 254 of each palette are the program's own colours (`C_*`), 227 is transparent.

**A change of the rules** needs `test/rules.sh`, and a change of the view `test/next/random.sh`.
