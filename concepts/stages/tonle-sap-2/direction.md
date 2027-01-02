# Tonle Sap, made again: direction

What everyone who builds this mission follows. Read `../art-checklist.md` before any picture work.

**In one line:** from a golden evening in a stilt village, through a lantern market and a chase over the open lake, into a
drowned forest and the wreck of a ship from the stars, and there its pilot wakes in the storm.

## 1. What is wrong in the old mission

- The ground is one flat line in all four zones.
- One dark purple sky in all zones, so each zone looks the same.
- Black posts and plants in front hide the fight.
- 713 colours in all; up to 43% of a picture's pixels have no neighbour of their own colour.
- Houses stand in a row like cards. Nothing leads the eye. Boats and piers are straight and clean like plastic.
- The boss is a crocodile. The user wants an alien.

## 2. The user's rules (word for word where quoted)

1. "FINAL BOSS: i want futuristic sciencefiction alien bro." Pure science fiction, nothing from a culture.
2. "each assets using in mission ensure to pixelize it using our tools". "DO NOT blinldy use assets directly".
3. "if possible try limitted the pallete that using in this zone and let me know".
4. "uneven playable path with raised platforms, drops, cliffs, overhangs, gaps, tunnels, and bridges", three layers of depth.
5. "one big thing to look at, few small things, pale soft far side, bright clear path, dark quiet ground, and nothing busy
   behind the hero."
6. "rough old stone, small holes, cracks, moss, no smooth surface, no shine line, every stone a different size".
7. "After you change the ground, zoom in 3x on every corner, hole and edge of each zone."
8. "Show me one screen first, and wait for my yes before you build the rest."
9. At most 5 helpers at once. "gamplay smooth no lag."

## 3. Colour script

| Zone              | Sky and far                  | Path                        | Accent           | The one big thing         |
| ----------------- | ---------------------------- | --------------------------- | ---------------- | ------------------------- |
| 1 Stilt Village   | honey and pale jade, low sun | sun-grey boards, warm stone | faded teal paint | tall house on stilts      |
| 2 Floating Market | coral and dusty rose         | straw bamboo rafts          | amber lanterns   | two-floor market barge    |
| 3 Boat Chase      | slate blue, last peach line  | red-brown long boats        | white spray      | raiders' iron engine ship |
| 4 Drowned Forest  | blue-green mist              | pale grey roots and trunks  | fireflies        | one giant drowned tree    |
| 5 The Wreck       | dark teal, shafts from above | scratched chalk-grey hull   | hot orange seams | the torn ship's ribs      |
| 6 The Crash Pool  | storm night, lightning       | tilted hull plates          | hot orange       | the boss                  |

Shade is deep teal-brown or umber. Never purple, never pure black, no bright emerald (the hero's own).
Light comes from the left in every painting. Hot orange from the ship shows first as one small broken plate in zone 2, so
the alien is told before he is seen.

## 4. Zones

A screen is 384 by 216. The hero jumps 56 and crosses a gap of 32 with ease, 48 at most. Steps are 8 or 16. No level run is
longer than 13 blocks of 16. No ladders. Each screen has three heights, one hollow or overhang, one big thing, one calm place.

1. **Stilt Village** (3 screens). Old stone bank; up on the tall house's porch or under its floor at the water; a broken pier;
   a boat as a step; the fish rack; the smoke house one runs through; the lookout.
2. **Floating Market** (3). Rafts on three heights; the two-floor barge, fought on both floors; awnings as steps.
3. **Boat Chase** (4). The boats stay, as the best idea of the old mission; waves lift them; the engine ship is boarded.
4. **Drowned Forest** (3). Up in the boughs or down between the roots; a hollow trunk as a tunnel; a rope bridge.
5. **The Wreck** (2). Down into the hull, a tunnel on two floors, broken ribs as steps; water drips in.
6. **The Crash Pool.** The boss, on hull plates that tilt. The user picked him on 2027-01-01: THE PRESSURE KING,
   `chatgpt/boss/pressure-king.png`: a diver machine with a round cracked window, the small four-eyed pilot in it, a drill
   harpoon and a crusher claw.

## 5. Names and way of work

- It stays mission file 13, theme `tonleSap`: a saved run holds its index. It joins `RELEASED` only when the user says so.
- Pieces, kits and decks begin with `ts-`. Art: `assets/backdrops/tonle-sap/`.
- Each zone: ground tiles, the user's yes, scene in Pixelize Scenes, one screen shown, the user's yes, the rest, the game, play.
- At most 31 colours in a tile set; aim under 200 in a whole zone, and tell the user the number.
- No art by code. Light, glints, rain, spray, dust and smoke may be code.

## 6. The Boat Chase, screen by screen (order: `chatgpt/request-5.txt`)

Walk heights are rows of the screen; the water stands at about 200.

1. **Off the market.** A last raft (176), a long narrow boat (184), the cargo boat with a roof to run on (128) or a low way
   under it (184). The fishing platform with its big dip net stands over the gap (120).
2. **The engine ship, its bow.** A buoy (150) and the crane arm as a way up; the iron deck (168), the engine hall one runs
   through, its roof (112), the small wheelhouse on top as the lookout (72). This screen is shown first.
3. **The engine ship, its stern.** The gap in the roof to drop through; tyres, a broken rowing boat (186) and logs as steps down.
4. **The fish trap.** Posts and net in a row, a raiders' raft with its propeller, the first drowned trees of zone 4.

Raiders come in on their own fast boats. Waves lift each boat by 1 or 2 pixels, never more: the hero must read his jump.
