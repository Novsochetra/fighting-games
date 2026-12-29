# The Smoke Carrier (raider type `smoker`)

## Files (under `apps/web/games/steel-and-dust/`)

- Art: `assets/sprites/enemies/smoker.png` and `packed/smoker.png`, `src/data/enemies/atlas/smoker.js`.
  160×96 frames, feet at (72, 92), about 61 sheet px to the top of his hat, 16 colours. `idle` 4,
  `walk` 8, `lob` 10 (7 releases), `fan` 11, `shove` 7, `hurt` 4, `ko` 9, `getup` 3, `hop` 2.
- Type, moves, numbers: `src/data/enemies/types/smoke-carrier.js`, `moves/smoke-moves.js`
  (`smokeLob`, `smokeFan`, `smokeShove`), `src/data/smoke-carrier.js` (distances, waits, the arc).
- Play: `src/sim/brains/enemy/smoke-carrier.js`, `src/sim/hazards/smoke-pots.js` (the pot, whose
  clouds are whose, the creep), `src/sim/bosses/smoke-cues.js`.
- Picture of the pot in the air: `src/render/fx/smoke-pot.js`.
- Tests: `test/unit/data/smoke-carrier.test.js`, `test/integration/sim/smoke-carrier.test.js`.
- Source art (under `concepts/stages/phnom-banan/`): `chatgpt/smoker-move.png`, `smoker-fight.png`,
  `scripts/pb_smoker.py` and `pb_smoker_pot.py` (the thrown pot). Rebuild with both, then
  `tools/pack_enemy_sheets.py smoker`. A strip painted again drops in under its name; the pot and fan
  outlines in `pb_smoker.py` would need checking.
- Every pixel and the colour set come from the user's Pixelize: `pb_raider_poses.py` cuts, turns and
  moves whole painted parts at the painting's size, `pb_raider_sheet.py` runs all poses of a raider
  through Pixelize in one go and stands them in the cells. Nothing is drawn.

## How he plays

He keeps 90 to 150 px off, behind the others, and never holds an attack token. His pot swings twice
with a wisp, goes back and flies low, breaking about 36 px short of the hero; the cloud is the bat
stream's `leaveSmoke`, tagged `owner`. At most two clouds or pots of his at once. After 24 ticks he
fans a cloud ahead one block (16 px) toward the hero, once each. Within 28 px he pushes with the fan
(4 damage, no knockdown). Raiders waiting their turn move their spacing into his cloud.

## Weak

- Twelve painted poses make every row: the walk has four leg poses shown twice, and in the fan and the
  push only the painted fan turns in his hands.
- Getting up shows the falling pose set on the ground before he crouches.
- Near a ledge his dropped fan can hang past the edge.
- The game's red tell flashes on all three acts, the two that hurt no one too.
- Seen in still pictures from the real game, not watched as motion by a person.
