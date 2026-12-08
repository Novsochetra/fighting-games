# Bokor coder hand-over, round 2 fixes

The second Bokor coder's context filled up before any round-2 fix. The worktree is as after round
1: `npm run check` green (10390 tests, only `scenario-bokor.json` re-recorded). Nothing committed.
The reviewer's report is `round-2.md` beside this file (shots in `round-2/`).

## The fall: what is known

- The ragged hole picture is wired but not seen. `ballroomFall` in
  `src/data/backdrops/bokor-rides.js` has `hole: 'fall-hole'`; `src/render/ride/ride-art.js` reads
  `ride.hole`; `src/render/ride/exits.js` passes it to `drawBreakingFloor`;
  `assets/backdrops/bokor/fall-hole.png` exists. In game the hole is still a dark brick rectangle.
  First check whether `drawPit` in `src/render/ride/fall.js` ever gets `hole.ready`, and whether the
  rectangle is really the shaft art showing through.
- The pale column over the loggia (top of screen down to the hole, about world x 275–290 at ride
  tick 45, frame `review/r8-fall-0045-before.png`) is still drawn. Suspects: the fall's
  `cue: 'dust'` or a shaft layer. If the cause is in the shared ride render, ask the Koh Ker coder
  (engine owner).

## To do, in the report's order

1. Cable car: the station stub and camp props scroll down with the road's tiles (row 10); a rock
   underside on the head station's ledge; the cloud band in the stage's soft fog, not scalloped
   puffs (`ride-cloud` / `ride-fog-band` in `bokor-rides.js`); the car lantern's halo, strongest in
   the white-out.
2. The fall: ragged hole and no pale column (above); a light shaft and dust at the landing; bats out
   of the hole; one or two things passing on the way down.
3. Cellars: three soft daylight cones (landing, cistern, the gold in the kitchens; the designer's
   `fx-shaft-cool.png` and `fx-cone-amber.png` are in `ROOT/concepts/stages/bokor/art/`;
   `CELLAR_GLOW` in `bokor-lights.js` uses `shaft-day`, which the reviewer no longer sees); cistern
   ripple rings and a moving glint line (`water-strip.js`); steam as rising, thinning wisps
   (`steam-puffs.js`); chain hangers on the cistern catwalks.
4. Cliff Road: the stray pale outline under the slinger's shelf; dressed shelf undersides, not flat
   dark bars; the `road-far` seam right of the car (feather its left end in `bk_backdrops.py`,
   which has a `FEATHERED` / `feathered()` helper); the tree-on-rock box edge and the two
   tree-on-rock pieces side by side on screen 1; the raider's own sprite rising 2–3 frames before
   the leap (engine ask: spawn him below the cover's top); puddle ripples.
5. Roof: make the well readable (pull back the front fog and balusters there, brick sides, a warm
   glow from below); one more real height, e.g. the left chimney base at +32.
6. Goods lift: an opening with a curb in the roof slab; a lantern pool on the deck and wall; dust at
   start and stop.
7. Leftovers: Heath N2 (hotel block showing early) and the flat stream strip; Terraces: the small
   balcony's legs (3804), N3 and N4.

## Notes

- Browser harness in the bokor tab's localStorage: `bkHarness`, `bkTell`, `bkRide`, `bkBolt`.
- Keep review PNGs with `/private/tmp/claude-501/s/954266980965/scratchpad/r6/keep.py <blob-id> <name>`.
- Bokor's own lines in the shared `ambient/index.js` also register `rainSplashes`, `lampIntro` and
  `ghostLights`. After editing `door-sprites.js`, `docs/architecture.md` or `ambient/index.js` run
  `zsh /private/tmp/claude-501/s/954266980965/scratchpad/refresh-local.sh`; to bring a newer Koh Ker
  engine diff run `zsh /private/tmp/claude-501/s/954266980965/scratchpad/reapply.sh` (delete `.rej`
  files for hunks already applied).
