# The bat stream, the fires, the smoke, the ribbon and the wheel

Paths are from `apps/web/games/steel-and-dust/`; pictures in `assets/backdrops/phnom-banan/fx/`; scripts in
`concepts/stages/phnom-banan/scripts/` (`~/flux3-env/bin/python pb_stream_<x>.py [trial folder]`).

## Use it

- A zone's `batStream: { first, every, lasts, waves?, calls?: [{ at, lasts, warn? }], lee?: [[from, to]], push?, sky? }`.
  `calls` come once, as a hero passes. `sky: true` only crosses the sky: no dark, no push.
- `callBatStream(game, { lasts, warn })` (`src/sim/hazards/bat-stream.js`): at once; false where no bats live. A call while one crosses keeps it going, or follows it.
- `streamShares(game)` gives `{ lean, dark, push }`, 0 to 1; `flamesLean(game)` is what lamps ask.
- A zone's `fires: [{ x, kind, rise?, up?, round? }]`; `bowl` (round 40), `torch` 28, `sconce` 28,
  `hearth` 30, `lantern` 0 (hangs, only shines). A campfire in a zone with bats shelters by itself.
- `inFirelight(game, fighter)` and `bowFire(fire, direction, ticks)` (`src/sim/hazards/fires.js`).
- `leaveSmoke(game, { x, y, ticks?, width? })` (`src/sim/hazards/smoke-clouds.js`), any road;
  drawn only where the backdrop has `batStream`.
- `EVENING_RIBBON`, `FIRST_WISP`, `RIBBON_FX`, `WATER_WHEEL`, `WATER_WHEEL_FX`
  (`src/data/backdrops/phnom-banan-stream.js`): the air of the towers, the stair and the river already use them.
- Numbers: `src/data/bat-stream.js`. This road's own: `src/data/missions/specs/26-phnom-banan-stream.js`.

## Sheets

| Sheet                                       | Size                        | Cells                                                                                |
| ------------------------------------------- | --------------------------- | ------------------------------------------------------------------------------------ |
| `stream-far` / `-back` / `-mid`             | 864x672, 1024x816, 1152x864 | 6 wing beats of 112, 136, 144 rows; head, body, tail                                 |
| `bats-loose`                                | 264x108                     | 44x36, 6 beats; rows near, behind, far; nose at 4,20                                 |
| `bats-great`                                | 360x66                      | 72x66, 5 beats; nose at 8,48                                                         |
| `flame-bowl` / `-torch` / `-lantern`        | 448x280, 288x180, 96x60     | 8 frames; rows straight, half, lean, low, flare                                      |
| `fire-bowl`                                 | 76x35                       | lit, cold; foot on the middle of the last row, as all `fire-*`                       |
| `fire-torch`, `fire-sconce`, `fire-lantern` | 12x48, 24x25, 128x32        | 1, 1, 4 swings                                                                       |
| `light-hole`, `fire-glow`                   | 432x288                     | 144; 3 flickers; rows round 40, round 28                                             |
| `smoke-cloud`                               | 1536x384                    | 128x64, 12 frames; rows wells up, rolls, comes apart, then the same sunk to the dark |
| `stream-gust`                               | 96x16                       | 4 streaks                                                                            |
| `bat-ribbon`, `bat-wisp`                    | 768x480                     | 4 sizes x 4 beats of 30 rows, 768 px round                                           |
| `water-wheel-0..11`                         | 176x122                     | hub 62,56; water line at row 106, 16 over the foot                                   |

## Cost

A whole flurry with two fires is at most 26 blits a frame, no filter and no work per bat of the stream (a test holds
it). The dark is one small canvas, filled and cut once a frame.

## Known and weak

- The three bowls of the Five Towers moved to x 184, 260 and 364: the first stood on the lift's platform, over its
  shaft. So the paving left of x 144 has no shelter. Bowl 1 stands between the
  covers of blocks 9 and 13 and overlaps each by about 12 px; there is no free stone wide enough for all of them.
- Fighters are not darkened, on purpose, so the fight stays readable.
- No zone uses a `sconce`, a `lantern`, a campfire `hearth` or a `sky` stream yet. The first two I put into the
  towers for one look; the last two only tests have seen.
- Never played on a phone or with sound on; the cost above is counted, not measured, and the five sounds unheard.

## Found on the way, not mine

- `assets/backdrops/neak-pean/dress/cz-timbers.png` is missing here (it is in the Neak Pean worktree, made after our
  copy). Five recorded runs stop on it: `banteaySrei`, `pheh`, `neakPean`, `neakPeanCoop`, `sovanmacha`.
- With that picture lent from there, `banteaySrei` replays the same. `pheh` is the same to the end of his mission, then
  says "Mission complete", not "All clear", as his is no longer the last: record it again once the order is final.
  The other three have no recording here to compare with.
- `live-sounds.test.js` still lacks the seven `bat*` names of the Bat Mother.
- `cover-over-hero.test.js` passes an empty `view`, which `drawBridgeBoats` (from Neak Pean) now reads.
- `src/render/draw-world.js` is one line over the 150 of lint (152 without this part's change).
