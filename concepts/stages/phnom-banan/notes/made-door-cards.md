# Made: the end door, the way in; checked: cards, loot, credits

## End door (`phnomBananDoor`)

- `assets/sprites/props/doors/phnom-banan.png` and its mirror `phnom-banan-out.png`, 250 x 250 sprite px
  (125 x 125 world px), last row on the paving. `doors.js`: `feetY 249, opening [97, 140, 113, 214],
steps [0, 67], shownPast 103`.
- In the towers zone it covers offsets 276 to 384: stair foot 276, doorway 324.5 to 332.5, tower top at
  screen row 27 (its crown is partly behind the coin bar).
- Script `scripts/pb_door.py` (over `pb_door_light.py`, `pb_door_trim.py`, `pb_quilt.py`; needs scipy,
  so ComfyUI's python): painting `door-end-b` on the game's pixels at width 360, jambs lengthened,
  courses quilted out, evening colours, gold rim, balusters, lamp, moss.
- After the boss yields: `fx/door-flame|halo|glow-0..3.png` (`pb_door_fx.py`), laid by
  `backdrops/phnom-banan-door.js`. The offsets there are fixed numbers; the door test fails if the door
  moves under them.

## Way in

- `banteayChhmarDoorOut`, the gate of the mission before, as it is painted: its day stone fits the river's afternoon.

## Cards, loot, credits

- The game has no card or map picture per mission (letters for the title card, loot counts for the
  summary), so the paintings `card` and `card-boss` have no place. `LOOT_SPRITES` is one set for the
  whole game and the road names none, so `loot` is unused. No art list for credits.

## To know

- While Phnom Banan is the last road the game keeps the hero in triumph and never walks him in. The walk
  was checked by starting the gate run by hand.
- Open: the far layer `towers-five` puts its fifth tower (x 309) behind this door. All five are clear
  with, in `pb_layers_cave_towers.py` `towers()`: `first` 76 to 54, `second` 133 to 108, `middle` 199 to
  166, `fourth` 266 to 222, `last` 309 to 268, the trees at 104 to 80 and 236 to 196. Tried in scratch
  only; the file is the layers builder's.
