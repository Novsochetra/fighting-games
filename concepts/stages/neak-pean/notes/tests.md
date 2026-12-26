# Tests of Neak Pean

State of 2026-12-26, about 17:20, after round 5 and the two checks of the hand repairs. Nobody else was editing.

## What ran, and passed

| what                                                                                                                   | result                                                                             |
| ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `np_touch.py check`                                                                                                    | 239 repaired pictures, no repaired pixel missing                                   |
| the game's tests that name this mission's areas, and the arcade's independence test: 500 files in 34 shards, 2 workers | 3889 tests: 3 failed at first (mended, below), 3 skipped (kits that hang no strip) |
| the arcade's, the server's and the packages' tests that name this game: 46 files                                       | 429 pass                                                                           |
| the recorded runs, `recorded-scenarios.test.js`                                                                        | 35 of 39 pass; 4 differ (below)                                                    |
| `eslint .` (with its file and function sizes), Stylelint, `prettier --check .`, `npm run typecheck`                    | pass                                                                               |

The other test files of the repository, the build and `npm run check` as one command were not run. Nothing was looked
at in a browser. The limit of 64 MB for enemy sheets stands, and `enemy-sheet-memory` passes it now.

## The recorded runs that differ (not recorded again)

| run                        | first difference                                                |
| -------------------------- | --------------------------------------------------------------- |
| `neakPean`, `neakPeanCoop` | from tick 0, play and picture                                   |
| `sovanmacha`               | picture only, from tick 0; all 160 samples of play are the same |
| `pheh`                     | from tick 3480, after it has walked on into Neak Pean           |

The other 35 runs are unchanged. Record the four as the very last step, once nothing of the road changes, from the
worktree root:

```sh
source tools/env.sh   # Node 22
npx vitest run apps/web/games/steel-and-dust-2/test/regression/recorded-scenarios.test.js \
  -t "the (pheh|neakPean|neakPeanCoop|sovanmacha) run" -u --testTimeout=180000
npx vitest run apps/web/games/steel-and-dust-2/test/regression/recorded-scenarios.test.js --testTimeout=180000
```

The second command must pass all 39 with no `-u`, and `git status` over `fixtures/` must show those four only. After
the other missions join (Neak Pean as mission 25), `pheh` walks on into whatever then follows the citadel: record again.

## Mended

- **The tour's autopilot stuck in the Conduit** (x 7560): a zone with `keepsIn` closes its edge 84 short of the
  wall, and the autopilot, which knew only the wall, stepped past the hero waiting there for two raiders still walking
  in. `dev/tour/src/autopilot/drive.js` now reads `keepsIn`; other roads have none and play as before.
- **`autopilot.test.js`** named this mission by the number 20; it finds it by its theme now (direction, rule of
  section 4).
- **`tonle-sap-fish-leaps` timed out** (6 s a test against 2.3 s at `HEAD`): it loaded every lake sheet on each of
  4000 ticks, and the list has grown from 28 to 73 sheets. The simulation takes the same time as before. The test loads
  them once.
- **ESLint** could not parse `notes/wf-round4.js` and `notes/wf-raider3.js` (workflow scripts kept as notes): renamed
  to `.js.txt`, content untouched.
- **Prettier**: 244 notes of hand repairs and 32 of the mission's notes and orders were reformatted. `np_touch.py` and
  `np_touch_source.py` now write what Prettier writes. In three notes, file patterns with `*` are in backticks, or
  Prettier would have turned the `*` into `_`.

## Pictures nothing uses

No picture file was created since the last clearing (`round5/in-use.md`). Every dressing and deck is placed. Left
alone: `pd-ferry`, `pd-spray`, `pd-stage-far`, `pd-stage-near` (copied byte for byte from Phnom Da, whose lashed and
roofed versions this tree draws), and the twelve the last clearing kept for their cutters. The game was not traced
again in a browser, so a picture that is loaded and no longer drawn would not show here.

## Open

- The four recorded runs above.
- In the Conduit's last fight two raiders can be some 350 behind a hero who runs on, and take about 7 s to walk into
  the picture while he waits at the closed edge. Seen in the autopilot's trace only; try it by hand.
