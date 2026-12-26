# Made: the end door; checked: the start door, cards, loot

## The door (`neakPeanDoor`)

- Since 2026-12-26 the gate is the painting `rework/i-gate` (see `made-zone-island.md`): 272 x 207, `feetY 206`, opening
  [79, 88, 111, 161], steps [0, 45], cut by `np_door.py` alone. What follows is the gate before it.
- `assets/sprites/props/doors/neak-pean.png` and its turned-round twin `neak-pean-out.png`, 288 x 295
  sprite px (144 x 147 world px), last row on the ground, doorway 79 sprite px tall.
- `src/data/doors.js`: `width 288, feetY 294, opening [100, 144, 122, 223], steps [0, 71], shownPast 118`.
- On the Island: stair foot at offset 264 (the last step, R 32), sill 35 w up, road's end cuts the wall
  13 sprite px past the baluster window. The roof shows whole (5 w of sky), its right half behind the HUD.
  Ground must stay level from offset 264 to the end.
- Painting `np-door-end` (`-b` has strewn ground under it, `-tall` is 215 w at this doorway size).
- Redraw: `cd concepts/stages/neak-pean/scripts &&
~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 np_door.py` (over `np_door_light.py`, the noon
  colours and the lamp inside; `np_door_trim.py`, moss, ferns, creepers, marigold swag, two clay lamps;
  `np_quilt.py`, copied from Phnom Da).
- Test: `test/unit/data/neak-pean-door.test.js`. README rows: `sprites/props/`, and `sprites/lake/` for
  the dressing builder's `np-breakables`, `np-fence`, `np-planks`.

## Start door, cards, loot, credits

- `banteaySreiDoorOut` stands at the road's start, on the ground; nothing to change.
- Cards and map picture: the game has none per mission (letters for the title card, loot counts for the
  summary), so `np-card` and `np-card-boss*` are unused.
- Loot: `LOOT_SPRITES` is one set for the whole game and the road names none, so `np-loot` is unused.
  The plan's golden scale charm is not built.
- Credits: the roll names the maker and supporters only; no art list to add to.

## To know

- While Neak Pean is the last road the game keeps the hero in triumph and never walks him in. The walk was
  checked by starting the gate run by hand (`scratchpad/work/door-cards/walk.png`): up the stair, into the
  dark, gone.
- The door's lamps are painted, so they do not flicker.
- The twin is a plain mirror, so its painted light comes from the right; the road after this one should
  relight it.
- The sanctuary's right serpent (island layer) laps about 4 w behind the plinth's left corner.
- `missions.test.js` fails on the Prow Bearer's missing sprite sheet until the raider builder lands it.
