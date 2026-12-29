# The original: Car Journey

`Car Journey.tzx`, 42367 bytes, CRC32 CC525029. The game is from 1983, for a 48K Spectrum. Addresses are those of the running game. `tools/map/map.json` has every item with its place in the file, and `tools/map/check.py` decodes them.

## The tape

Four standard blocks: a BASIC loader and one block of code, each with its header. The code is at 215 in the file, 42151 bytes, and loads at 0x4000. So a place in the file is the address - 0x4000 + 215. It holds the loading screen, then the memory up to 0xE4A6, system variables and BASIC program included, as they were when the tape was made.

The game continues at 0xE477. A routine at 0xE48A changes the bytes from 0x61A8 to 0xE476 in place: `b = (b ^ 0x92) - 0x11`. The 0x92 is the highest byte of the frame counter on the tape (0x5C7A), and the 0x11 is byte 2 of the ROM. Then the game starts at 0x61A8.

Between the picture tables there are single bytes that nothing uses: 0xAEA3, 0xB03A, 0xB115, 0xB59E, 0xBCB1, 0xBEE2, 0xC0AD and 0xC2FA. They are the bytes that the check lists as being in no item.

The game has no sound. Its only write to a port is the colour of the border.

## Pictures and words

- **Glyphs** (small 0xB116, big 0xB59F, tiny 0xBCB2, things 0xAEA4, dial 0xB03B, signs 0xBEE3): the highest number of a glyph, then a place for each one from the end of the first word, then the glyphs. A glyph is its width and a row of half bytes, the low half first. Bit 2: across (1) or up and down (0). Bit 3: right or up (1). Bit 1: a second step in the other direction, with the half byte plus 10. Bit 0: a pixel after the step.
- **Line pictures** (coast 0xAE09, vehicles 0xC0AE): the highest number, then for each picture a length and pairs of bytes: dx, and dy in 7 bits with bit 7 for a line and clear for a move.
- **Messages** (0x8178): the highest number, then for each one a length and a program of text and drawing commands: place, colour, box, line, font, another message. The words are at fixed addresses in them, listed in `src/play/texts.h`.

## Random numbers

One 16-bit seed: `s = 75 * s - 1`. The value is the high byte XOR the low byte. A number from a to b - 1 is the first value in that range. The seed comes from the R register at the start.

## Levels

| Level | Hazards on the roads | Contracts, money, a day of 12 hours |
|---|---|---|
| ONE | no | no |
| TWO | yes | no |
| THREE | no | yes |
| FOUR | yes | yes |

## Time

The game starts on Monday, 1 January at 07:00. A minute takes 0.345 s, or 0.032 s after key 7. While the tank fills it takes 0.2 s. Each 5 km/h of speed takes 0.105 s.

With contracts, the day ends at 19:01. The night then goes by at 13 ms a minute to 07:00, and over a weekend to Monday. Without contracts a day has 24 hours, and the clock goes from Friday to Monday.

On 1 January of the next year the game is over.

## Vehicles

Load, tank, top speed, hire for a day and the fuel for each speed are in the tables from 0xA447 to 0xA572. The top speed is the value at 0xA4EB less 1, in 5 km/h.

- A hire costs a day at once. The same amount is due again after each night. No hire is possible when 910 pounds or more are due.
- A new vehicle has only its reserve of fuel. A vehicle that cannot carry the goods on board is refused.
- A tank at its reserve or below makes the player fill up, before the next minute on a road. Filling adds a fixed number of litres in each minute while the sum fits in the tank, so the tank can end a little under full. It has a fixed price. After a night, a tank that was paid for in that night is full.

## Driving

In each minute: speed / 12 km, with the rest kept; fuel from the table at 0xA4F3, in 1/256 litre, with the rest kept; the place on the map in proportion to the road. The speed changes by 5 km/h with keys 2 and 3, and goes on while the key is down.

The car stops at the next town by itself. The distances are in the table at 0xA726, row for the second town of the road, column for the first.

**Limits.** 110 km/h, or that of the hazard on the road. In each minute over the limit:

- Up to twice the limit (plus 5 km/h or, after some contracts, less 5 km/h, by chance): the excess, in 5 km/h, adds up. A smaller excess than in the minute before sets the sum to 0. At 32, or 128 on a road with a hazard, the police stop the car: a fine of 10 pounds for each 5 km/h of that minute, and 20 minutes.
- Above that: a count from 8 down. At 0 the car crashes: 50 to 400 pounds of repairs, and 1 to 4 hours. The count stays when the car slows down, and goes on at the next time.

Fines of 1000 pounds in one day, or repairs of 1000 pounds, end the game.

## Hazards

Four at a time, each on another road. For each: the kind, 30 minutes or more, and a limit, from the table at 0xAD23 (first and last month, first and last hour, most minutes, lowest and highest limit). A range can go over the end of the year or the day. When the time is over, a new hazard comes.

## Contracts

12 are open, three for each size of vehicle. The third group starts a day later. One of them:

- The goods: in 16 of 30 cases one of the last 32, as many as fit in the vehicle; else one of the 16 for this vehicle.
- Two different towns.
- Hours for the way: km / (12 * value), at least 1. The value is that of the goods, 1 to 5.
- The fee in 10 pounds: 5 * value, plus 25 for less than 7 hours, 15 for less than 13, 5 for more.
- To collect: at the full hour, a number of working hours from now (07:00 to 19:00, Monday to Friday). To deliver: the hours for the way later, plus half an hour when the rest of the division is more than half.

None goes into the next year. The list is in the order of the time to collect. A contract that nobody collected in time gives its place to a new one of the same size. The player can hold six.

In a town, the player:

- delivers goods on board that go there. The fee, plus 100 pounds when it is less than 30 minutes before the time, or 20 pounds when it is less than 256 minutes before it. A delivery that is late by 30 minutes or more costs 20, 40 or 80 pounds.
- collects goods for a contract that starts there, not more than 12 hours too early, if the load fits.

A contract that is not collected in time costs 100 pounds. Goods that are more than 12 hours late are lost, and cost 50 pounds.

## Money

The game counts in 10 pounds and starts with 200. A coin is 10 pounds, a sack 100, a gold bar 1000. There are up to 10 of a kind before there is one of the next. Debts show on the other side.

After a day: petrol, hire, fines, repairs, and 10 pounds for a night away from home. More than 101100 pounds end the game with an offer of a job. More than 6100 pounds of debt end it in prison.

## Faults that the game keeps

- The minutes of the time to deliver show the number of the month, not the half hour.
- Hazard 7, holiday traffic, never comes: its test fails always.
- After the traffic news, the limit of the last hazard in the list counts for the rest of that minute, on every road.
- A key that ends a message in a town also counts for the choice of a road. So SPACE after "Collected" goes on to the next road.
- A message that takes any key does not take 2 and 3.
