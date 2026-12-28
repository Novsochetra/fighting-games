# Made: the west gate and its opening; checked: start door, cards, loot; crickets

Paths are under `apps/web/games/steel-and-dust-2/`.

## The west gate (`banteayChhmarDoor`)

- `assets/sprites/props/doors/banteay-chhmar.png`, 114 x 192 sprite px (57 x 96 world px), last row on the ground, doorway 81 px tall,
  24 colours and the marigolds'. `-out.png` is its mirror (no road uses it). `-gate.png` is nine pictures of the door's size: the doorway
  from shut (two stone leaves, a false door's lotus rib) to the open morning with its light on the flight, then three of the bowl's flame.
- `scripts/bc_door.py` (with `bc_door_day.py`, `bc_door_hung.py`) from `chatgpt/west-gate.png` on the painting's own pixels, nothing scaled.
  `painting()` uses Pixelize.
- `src/data/doors.js`: `width 114, feetY 191, opening [45, 85, 71, 166], steps [10, 32], shownPast 43`. Whole on screen, columns 327 to 384
  of the sanctuary, top at row 56: under the score plate, clear of the right tower's face.
- One lamp in `27-banteay-chhmar-sanctuary-dress.js` (`SANCTUARY_LIGHTS`): at 372, rise 50.
- Opening: `src/data/bc-gate.js` (190 ticks after `stage.sunBackAt`, a frame each 14; open at 246, before the Hive Titan's `rest`; open at once to a hero
  on his way out). Drawn by `render/scene/props/bc-gate.js`, heard from `sim/stage/gate-day.js` (`hiveTitanStone`, then three `boom`s as the village's drums).
- Tests: `test/unit/data/banteay-chhmar-door.test.js`.

## Crickets

`ambience.crickets` in a zone (0 to 1, or points): one chirp at a time, `audio/live/weather/crickets.js`, synth only. Gallery from offset 700
(0 to 0.35), yard 0.35 to 0.75, heart 1, none in the sanctuary. Test: `test/unit/audio/weather/crickets.test.js`. Not listened to.
The yard's wheel was already given its water level by its builder; the gongs are the Hive Titan's, the drummer's beats the soldiers'; steps are the game's.

## Start door, cards, loot, credits

- `banteaySreiDoorOut` stands at the road's start on level ground; the hero was seen coming out of it and down its flight. Nothing changed.
- No card and no map picture: the game has none per mission (title card in letters, summary counts loot).
- No loot of its own: `LOOT_SPRITES` is one set for the game and the road names none. No lotus cup, mallet, mirror or garland pieces made.
- Credits name the maker and supporters only; no art list.

## Weak

- The gate is a front view, not three-quarter as the other roads' doors are; its flight climbs under its left side.
- The morning in the doorway is drawn by code, plain beside the carving.
- The last road keeps its hero in triumph, so the walk into the gate is only seen once a mission follows it (checked by starting the gate run by hand).
- The `-out` twin is a plain mirror, with its light from the right.
