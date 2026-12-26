# Round 7: the tests, last run (27 December, 04:16 to 04:27)

All green but the four recorded runs, which the lead records last. No code of the game and no drawn picture was changed by this part.

## Last run

| Set                                                                                    | Result                      |
| -------------------------------------------------------------------------------------- | --------------------------- |
| `test/unit/data`                                                                       | 824 passed, 7 skipped       |
| `test/unit/render`                                                                     | 1732 passed                 |
| `test/unit/sim` (brains, fx, gallop, stage included; there is no `sim/hazards` folder) | 1190 passed                 |
| `test/unit/ui`, `dev`, `audio`                                                         | 205, 102, 410 passed        |
| `test/integration` (audio, dev, render, sim, ui)                                       | 3, 67, 130, 705, 140 passed |
| `test/regression`, all but the recorded runs                                           | 1040 passed, 1 skipped      |
| `test/unit/boot`, `input`, `lib`, `online`, `pad`, `platform` (run at 03:28 only)      | all passed                  |
| arcade `independence.test.js` (03:26)                                                  | 3 passed                    |
| ESLint and Prettier over the 979 changed or new code files                             | clean                       |

## Recorded runs that differ (not recorded)

- `neakPean`, `neakPeanCoop`: from the first tick.
- `falseNaga`: from tick 990.
- `pheh`: from tick 3480 only, which is where that run walks out of Banteay Srei into Neak Pean. Everything before it, the other mission's part, is the same.

## What this part changed

- `test/unit/data/basin-rules.test.js`: the one failure. "Ends lie on the blocks" is for walls the ground's blocks draw. Baray's Edge paints the walls of its
  three basins itself (`falls: false`), and the water ends at their painted faces; seen in the game at offsets 240 and 780, no upright edge of water stands in the
  open. Those basins are left out of that one rule; the rules for walls, sills, overlap and drowning still hold them.
- `test/unit/sim/raider-boats.test.js`: one new test, a crew stands on its boat's own `seats`. The other new rules of the round had tests already (gear that
  slides off, tumbles, `divesApart`, the Prow Bearer's entrance, the healing water, `cutAt`).
- Three pictures no road drew and no cutter read, moved to `scratchpad/unused/r8-tests/dress/`: `cd-roots-40`, `cd-roots-64`, `tall-basket`. Their script code is
  out of `np_small_plants.py` and `np_dress_water.py`, and their names out of `CUT_FROM` in `test/unit/data/neak-pean.test.js`.

## Pictures and names

- No name the loaders ask for lacks its picture (3389 asked).
- Kept though no road draws them: `dress/drowned-trunk`, `kingfisher-0` and `-1`, `lotus-a-0..2` (cutters read them), and the grid sheets in `sprites/enemies/`
  (the packed sheets are made from them). Phnom Da's `pd-*` pictures were left alone.

## For the lead

- If the join into `steel-and-dust-2` has already copied from this tree, it may still hold the three pictures above and the old lines of
  `basin-rules.test.js`, `neak-pean.test.js` and `raider-boats.test.js`.
