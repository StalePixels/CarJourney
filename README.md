# Car Journey

An enhanced Car Journey for the ZX Spectrum Next. You hire a vehicle and drive it between fifteen towns of Britain in 1983. On the higher levels you live from contracts: collect goods, deliver them in time, pay for the hire, the petrol, the fines and the repairs, and make 100000 pounds before the year is over.

It is a new engine for the game that Five Ways Software made and Heinemann published. It plays from your own copy of the original tape, and has none of it inside. Every picture is new pixel art, in 256x192 and up to 256 colours. The start-up and the tools are from [SPO/OGE](https://github.com/StalePixels/SPOOGE).

<img src="docs/screenshots/title.png" width="256" height="192" alt="The title: a red car, an estate car and two vans on a motorway at sunrise"> <img src="docs/screenshots/drive.png" width="256" height="192" alt="On the M6 in a high wind: the dashboard, a limit of 60 and the map of Britain"> <img src="docs/screenshots/delivered.png" width="256" height="192" alt="The driver hands a parcel to a shopkeeper">

## Get the game

The game is on SPUN, the Next's package manager: [Car Journey Enhancer](https://spun.nextbestnetwork.com/catalogue/kvsyl0). On a Next with SPUN:

```
.spun get kvsyl0
```

Or download the [zip](https://spun.nextbestnetwork.com/catalogue/kvsyl0/download) and copy its files to a folder on the SD card. The game's page is [www.stalepixels.com/dev/spooge/car_journey](https://www.stalepixels.com/dev/spooge/car_journey/).

## What you need

- A ZX Spectrum Next with 1 MB or 2 MB.
- The original tape, `Car Journey.tzx`, 42367 bytes. Put it in the folder of `CarJourney.nex`. When it is not there, the program gets it from the NBN server over WiFi.

Start `CarJourney.nex` in the NextZXOS Browser.

## The levels

| | Hazards on the roads | Contracts and money |
|---|---|---|
| ONE | | |
| TWO | yes | |
| THREE | | yes |
| FOUR | yes | yes |

## Controls

| Key | On the road and in a town |
|---|---|
| 2 | faster, also while you hold it |
| 3 | slower, also while you hold it |
| SPACE | the next road from this town; ends a message |
| ENTER | take this road |
| 4 | the traffic news (levels two and four) |
| 7 | time goes by quickly, and slowly again |

| Key | The screens |
|---|---|
| 1 | drive |
| 5 | your vehicle |
| 6 | your account, or your totals on levels one and two |
| 8 | hire another vehicle, when you are in a town |
| 9 | your contracts (levels three and four) |
| 0 | the open contracts (levels three and four) |

In a list, SPACE goes to the next one and ENTER takes it. CAPS SHIFT and A start the game again from the title, at any time. SYMBOL SHIFT and A reset the Next.

On levels one and two, and after you pay for petrol, only key 1 leaves the account.

There is no pause: time stops on the screens of the vehicles, the contracts and the account.

## Build

You need git, GNU make, Python 3.9 and Docker.

```
git submodule update --init
make release
```

The result is `build/release/CarJourney.nex`. `docs/map.md` describes the original, `tools/art/README.md` the pictures, and `test/README.md` the tests.

## Licence

The framework in the program, Git Init to Games Hit, is Copyright (c) 2026 Xalior/Stale Pixels, under the [MIT licence](https://github.com/StalePixels/gitinit2gameshit/blob/main/LICENSE).
