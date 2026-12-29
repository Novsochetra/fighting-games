# The Roof Hanger (made)

## Art

- `assets/sprites/enemies/hanger.png` (and `packed/hanger.png`, `src/data/enemies/atlas/hanger.js`):
  frames 192x96 sheet px, feet point (72, 92), 16 colours. Rows: idle 4, walk 6, attack 8, hurt 4,
  ko 9, cross 7, pull 9, land 5, hop 2, drop 2, hang 2, climb 4, flip 10, getup 4, turn 1.
- Made from the two ordered strips, copied to `chatgpt/hanger-move.png` and `chatgpt/hanger-fight.png`.
  `scripts/pb_hanger.py` holds the poses and the rows (run it, then `tools/pack_enemy_sheets.py
hanger`, both with `~/flux3-env/bin/python`). Every pixel and the colour set come from the user's Pixelize: `pb_raider_poses.py` cuts, turns and
  moves whole painted parts at the painting's size, `pb_raider_sheet.py` runs all poses of a raider
  through Pixelize in one go and stands them in the cells. Nothing is drawn.

## Game

- Type `hanger` (`types/hanger-raider.js`), moves `moves/hanger-moves.js`: hook, then both hooks; the
  pull (glint and both picks raised, then the pick thrown on its rope, drags the hero about 16 px);
  rope away / rope back; somersault where no roof is over him. Numbers in `data/roof-hanger.js`.
- `drops: 'roof'`: a wave that drops him shows him hanging upside down under the nearest roof or deck
  with room (56 px); 30 ticks before he lets go, grit, two chips, dust and a bat. Under open sky he
  falls from above the screen with no rope.
- Hurt twice he climbs out of reach (under 2 s) and drops somewhere else, at least 32 px away.
- The rope is drawn by `render/fighters/roof-rope.js` from him up to the roof's underside only.
- Tests: `test/unit/data/hanger.test.js`, `test/unit/sim/hanger.test.js`,
  `test/integration/sim/hanger.test.js`.

## Weak

- The run is four painted poses; the in-betweens are a one-pixel bob. Breathing is one pixel.
- Climbing is the same hanging body with the knees drawn up: the hands do not go over one another.
- The somersault is one falling pose turned in steps of 45 degrees, not a tucked ball.
- The throw and the pull wear the lunge and the crouch; the rope is a painted length laid end to end.
- The far arm and leg are dark and flat.
- Not judged by ear: the sounds are the ambush's `gritTrickle` and `perchLeap`.

## Seen in the tests while others were still building, for the lead

- `enemy-sheet-memory`: 76 MB, limit 64 (his sheet is 0.7 MB; `maiden`, `khla`, `bat-mother` are the big ones).
- `enemy-sheets-per-mission`: `backdrops/neak-pean/dress/cz-timbers.png` is missing from the tree.
- `phnom-banan.test.js`: `fx/ride-weight` and `fx/ride-rope` were missing.
- `moves.test.js`: the Bat Mother's twelve moves are not in the list yet.
- ESLint: `thinkEnemy` has complexity 11 (not from this part; see the smoker's note).
