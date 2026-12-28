# The moat crossing: made

## What there is

- The heroes' stone war boat (192 w deck, crested serpent prow, curled tail, carved canopy as a second
  deck 48 over it, seven oars in a 12-drawing stroke with rings and drips, lamp, glowing cracks,
  foam, broken mirror, bow wave and wake). It waits out on the moat, comes in when the causeway is
  won, casts off (in two player: both aboard, or 240 ticks with one), crosses in about 41 s, bumps the
  water gate, backs off once the heroes are on the gate's floor, turns to light and is a carving again
  in its panel. The zone is not left until then.
- A second stone boat from ahead with three stone soldiers: high-sided, its niches empty until each
  soldier's light comes home.
- The raiders' bamboo raft (from astern, drifts off) and plank skiff (from ahead, founders by the
  stern), each with wreck and four sinking frames.
- The drowned gate tower goes by in the quiet between the two waves.

## Where

- Pictures: `scripts/bc_boats.py` paints every `assets/sprites/boats/bc-*.png` from the war boat
  paintings and by hand (`bc_boat_{tools,war,gear,soldier,raiders,panel}.py`).
- Data `src/data/boats-banteay-chhmar.js`; sim `src/sim/hazards/{war-boat,crossing,boat-niches}.js`;
  drawing `src/render/scene/bc-boats/`; hooks in `changed-shared-files.md`.
- Tests: `test/unit/sim/banteay-chhmar-boats.test.js`, `test/unit/render/scene/banteay-chhmar-boats.test.js`,
  `test/integration/sim/banteay-chhmar-crossing.test.js`.

## Next

- Watch it in play with a real pad, and in two player in the browser (only the simulation is tested).
