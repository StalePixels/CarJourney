# The pictures

Every picture of the game is pixel art, drawn for it from nothing. `art/scenes/crash.png`, made by `crash.py`, sets the standard for all of them: a strong viewpoint, one clear light with a mood, materials that read as what they are, and clean clusters of pixels.

The loading screen is the one picture over the original: `loading.py` paints it, and `gfx/README.md` has its steps. After a change of any other picture, run `pack.py`.

## Rules

- A picture is drawn, not rendered or converted. Pixels, lines and flat shapes go straight on the canvas at its final size, in its final colours, at coordinates that the artist chooses. `pencil.py` has the drawing tools.
- No 3D model or renderer, no true-colour picture, no scaling, no smoothing, no blur, no automatic gradient, no noise, no dither.
- Nothing comes from another game, picture, photo, model or service. No real maker's badge.
- Ramps of 4 to 8 steps come first, cool in the shadows and warm in the light. Then a line sketch until the drawing is right, then large shapes of light and shadow, then form, then details and edges.
- No pasted figures: the same vehicle or person is drawn again for each viewpoint.
- No stray pixels, no bands that follow an outline, no black line of one weight round everything.
- No letters or words. The game writes its own.
- 8-bit palette PNG. Each channel is round(n*255/7), n from 0 to 7. At most 255 colours, index 227 unused, and no colour (7,0,3). `check()` in `pencil.py` tests this.
- Each program makes its PNGs again from nothing, and has no path of one computer in it.

## The world

Britain in 1983, from Edinburgh to Exeter: motorways, A roads, brick terraces, stone walls, docks, warehouses, corner shops. People have natural proportions, faces and folds in their clothes.

The player is a driver in a dark blue work jacket and a flat cap. The four vehicles:

| Vehicle | Look |
|---|---|
| small car | the red hatchback of `crash.png`: three doors, square lamps, black grille with bars, chrome bumpers, a black strip on the doors |
| estate car | dark green, long flat roof, five doors, roof rails, chrome bumpers |
| small van | mid blue, high box behind the cab, steel wheels, black bumpers |
| large van | yellow, boxy, flat front, large windscreen, a white band along the side |

## Full screens, 256 x 192, each with its own palette

A quiet area is flat or nearly flat, all dark or all light. Text of 7 pixels goes on it. It is about 150 x 60 unless the table says something else, in any corner that suits the picture.

| File in `art/scenes/` | What it shows |
|---|---|
| `title.png` | early morning, a motorway through hills, all four vehicles on the road. Quiet: the sky, 200 x 50 at the top, for the name, and 130 x 56 at the bottom |
| `crash.png` | the red car against a pole at wet dusk |
| `breakdown.png` | the bonnet is up, the driver waits at the side of the road, a recovery truck comes. Grey daylight |
| `police.png` | a police officer at the driver's window, seen from the passenger seat or from low outside, the patrol car with its blue lamp behind. Night or early evening |
| `delivered.png` | the driver hands a parcel to a pleased customer at a shop door. Warm sun |
| `collected.png` | the driver loads crates from a warehouse dock into a van. Morning light through the door |
| `late_deliver.png` | the driver, with the parcel, at a closed and dark shop. Night, a street lamp, rain |
| `late_collect.png` | an empty loading yard behind locked gates, the driver looks through the bars. Low red sun |
| `no_room.png` | the open back of a vehicle, packed full, and one more crate that does not fit. Overcast |
| `petrol.png` | a filling station of 1983 with its canopy, the driver at the pump. Evening, lit canopy. Quiet: 120 x 40 |
| `traffic.png` | a long queue on a motorway seen from the driver's seat, the car radio lit on the dashboard |
| `closed.png` | the boarded-up office of the driver's firm, a bill on the door, the driver walks away. Rain |
| `year.png` | New Year's Eve: fireworks over a town and its church, people in the street. Quiet: 130 x 24 |
| `rich.png` | the driver, now in a good coat, outside a fine country house with a new car. Golden afternoon |
| `jail.png` | the driver behind the bars of a cell, one shaft of light. No quiet area |
| `totals.png` | a road through open country, seen from a hill, for the sums of a journey. Quiet: 200 x 92 |

## Screens with instruments and lists

The program draws numbers, words, the needle, the roads and the bars over these. The places are exact, from the top left corner. A place for text is flat.

### Driving: one palette for all of it, `art/drive/`

- `screen.png`, 256 x 192. Left of x = 120 is the dashboard, right of it the map.
  - y 0 to 47: the view through the windscreen, calm, because the signs go over it at (6,7) 52 x 28, (8,8) 28 x 28 and (66,4) 32 x 28.
  - The dial: a half circle, middle (60,98), radius 50, nothing in the way of a needle of 40. 33 marks from 158 to 22 degrees, a long one at every 4th, red from the 23rd on. Numbers of 5 pixels stand at x, y (25,82) (29,73) (36,66) (45,61) (56,59) (65,61) (75,66) (81,73) (85,82).
  - Black windows for lit figures: distance (14,118) 68 x 13; fuel (6,150) 108 x 12; clock (56,171) 58 x 16. Labels go over them at y 107 to 116 and 138 to 147, and beside the clock, x 6 to 53.
  - The map: Britain from Edinburgh to Exeter as an old painted road atlas or relief map, with sea, coast, hills and lowland. The program draws roads of 3 pixels, towns and letters over it, so the land is quiet and of middle tone. The places of the 15 towns are in the original at 0xA6BD: x, and y from the bottom of the screen. The coast is drawn by hand round them.
- `home.png`, 120 x 192: the left side when the player chooses a home town: a terraced street with the red car. Quiet: y 126 to 191.
- `sign_motorway.png` blue and `sign_road.png` green, 52 x 28, with a flat middle for 3 large letters. `limit.png`, 28 x 28: a red ring, white inside. `national.png`, 28 x 28: white with a black diagonal. `danger.png`, `slippery.png`, `works.png`, 32 x 28: British warning triangles. What is not sign is index 255, magenta (7,0,7).
- `icons.png`, 16 x 128: eight sprites one under the other: the four vehicles from the side, going right; a ring for a town; a larger ring; a house; a pointing hand. Clear on land and sea. Transparent is index 255.

### Vehicles: one palette, `art/hire/`

- `screen.png`, 256 x 192: the hire company's hall. Flat strip (0,0) 124 x 20. Wall for text (4,22) 118 x 80. Board for a chart (129,5) 122 x 180, dark and flat. Flat strip (0,170) 124 x 22 with a black window (60,173) 54 x 16.
- `car.png`, `estate.png`, `van.png`, `large_van.png`, 124 x 68: goes at (0,101), with the floor and wall of `screen.png` behind it, so that the edges join. Three-quarter front, large, at its best.

### Contracts: `art/contracts/screen.png`

A clipboard of 1983. Head (2,2) 251 x 20, flat, for light text. Six rows at y = 24 + 28n, x 4 to 250, 27 high, flat, two light tones in turn. Columns begin at 13, 85, 150 and 224.

### The account: one palette, `art/account/`

- `screen.png`, 256 x 192: the desk of the firm from above, with lamp light. Flat strip on top (0,0) 256 x 12, dark. A bill (161,17) 91 x 102 and an open book (8,125) 142 x 61, light and flat. A dark flat strip (161,121) 90 x 14. The rest is free: pen, mug, keys, lamp.
- `mat_credit.png` green and `mat_debt.png` red, 152 x 104: the leather mat at (4,16) where the money lies.
- `coin.png` 24 x 9, `sack.png` 24 x 18, `bar.png` 32 x 14: seen from the front and a little from above. They stack: a coin every 7 pixels, a sack every 18, a gold bar every 13. Transparent is index 255, magenta (7,0,7).
