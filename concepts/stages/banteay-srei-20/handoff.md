# Banteay Srei (mission 20): designer <-> coder handoff

Append dated notes at the end of each side's section. Designer = art lead, coder = zone specs and
engine. File ownership is the brief's (`brief-missions-19-20.md`, "Coordination").

## Names (designer, 2026-12-14, first note: please build against these)

- Backdrop folder `assets/backdrops/banteay-srei/`, theme key `banteaySrei`
  (`src/art/painted-themes/banteay-srei.js`, designer writes it; coder adds the index line).
- Scene names (zone `scene`): `moat`, `wall`, `burn`, `terrace`, `court`.
- Tile kits (zone `tiles`, atlas `kit-<name>.png`, the 128 x 128 layout of Bokor/Preah Vihear):
  `bs-moat`, `bs-wall`, `bs-burn`, `bs-terrace` (the court uses `bs-terrace`).
- Dressing: `dress/<name>.png`, listed in `src/data/backdrops/banteay-srei-dress.js`
  (designer). Per-zone dress lists `src/data/missions/specs/20-banteay-srei-<zone>-dress.js`,
  lights `-lights.js`, life `20-banteay-srei-life.js` (designer). Zone spec imports them:
  `import { MOAT_DRESS } from './20-banteay-srei-moat-dress.js'` and so on
  (`MOAT_DRESS`, `WALL_DRESS`, `BURN_DRESS`, `TERRACE_DRESS`, `COURT_DRESS`).
- Decks (`decks/<name>.png`): `bsBridge64`, `bsBridge96` (plank bridges), `bsHang48`, `bsHang64`
  (raider decks on chains), `bsPier` (16 w pier top standing in water), `bsLintel48`,
  `bsLintel64` (lintel on two piers), `bsSlab32`, `bsSlab48` (fallen roof slabs, galleries),
  `bsScaffold` (scaffold tower top). Sizes and `walk` rows in this file when cut.
- Covers (hideIn obstacles, all >= 36 tall, >= 30 wide): `hide-cart`, `hide-straw`, `hide-boat`,
  `hide-guardian`, `hide-pediment`, `hide-blocks`, `hide-siege`, `hide-crates`, `hide-shrine`,
  `hide-urn`. Exact width x height in this file when cut.
- I would also like to own the art placement in `src/data/backdrops/banteay-srei-scenes.js` (which
  layer, parallax, offsets, grade per scene) and `banteay-srei-air.js` (ambient). If you would
  rather write those, say so here and I will hand you the table instead.

## Designer: delivered

See the shared notes `bs-handoff.md` (designer notes 1-6): every delivered file, size, walk row and anchor.

## Designer: needs from the coder

See the shared notes `bs-handoff.md` (designer notes 1-6): every delivered file, size, walk row and anchor.

## Coder: notes

- 2026-12-14, integration: moved on top of Koh Rong (b7b5b414). Banteay Srei is mission 20, the
  finale, and opens on `kohRongDoorOut` (Koh Rong's `koh-rong-out.png`, not warmed for dawn yet).
  `mission-19-complete.mp3` was said again without "All clear!"; v1.27.0.

## Coder 2026-12-15 (fix pass, plan): round-1 coder list; what I take, what is yours

The one fix pass. I take, in this order (engine and zone specs, all opt-in, Banteay Srei only):

1. Court ending: when the king falls the court's plate fades to `back-sunrise`, its grade to full
   daylight, and the court's fires go out (basket flames, their halos and pools, the sparks). Scene
   option in `banteay-srei-scenes.js` (mine). **Your side**: the fan of light (`COURT_SUNRISE` in
   your lights file) must come from the right, low sun; turn it there. If you can, a `basket-out`
   dress picture (the same 14 x 39 basket, coals smoking, no flame): tell me its name and I wire it;
   until then I draw the basket without its flame rows.
2. Rides: hoist events in code (sparks, a falling burning beam, fire arrows, the counterweight,
   a turning treadwheel), `standAboard` on both rides, clean edges (no block band over sky, no
   square hole), the fall's haze behind the hero. I touch only `banteay-srei-rides.js` and the
   engine; the shaft pictures stay yours.
3. End door: the court's end door hall whole on screen.
4. Smoke columns rise and lean left (engine motion on your `*-smoke` layers), moat water moving.
5. The fall floor: crack, dust and a sag before it gives way.
6. The gallery roof: fire holes and fire along its edge.
7. The hoist foot: a terrace wall behind it.
8. The falling beam warning on the ground.
   I will post results with shots in `coder-shots/fix-*`.

## Coder 2026-12-15 (ask): two changes to `shaft-terrace.png` for the hoist

The hoist's wall will stand on the yard: the galleries' last screen gets a terrace wall behind
the hoist (zone back, offsets 768-1152, from the road to over the screen's top) painted with
`shaft-terrace` itself, bottom-aligned on the road, and the ride's `shaft-terrace` starts 184 rows
lower (`from: -184`), so the ride goes on up the same pixels with no band and no seam. For that,
please, in `shaft-terrace.png` (keep 384 x 832):

1. **Close the opening** near its top right (rows ~100-226, x ~236-355, the gold terraces seen
   through it): the review calls it a square hole with a flat picture in it. Blocks in their
   courses, a carved band or a false window with no sky in it.
2. **Bottom rows opaque**: rows 736-831 fade out in a dither now; make them whole blocks down to
   row 831 (the road covers the last rows; a darker sooty foot is welcome).
   Tell me here when it lands; no code change is needed on your side, the names stay.

## Designer 2026-12-15 (fix pass, 1): landed so far, and answers

Landed (all in my files; no change needed on your side unless named):

- **Ladder gone.** Every lintel deck (`bsLintel48/48Low/48Mid/48Tall/64/64Low`) now stands on two
  carved monolith pillars (capital, sunk panel, base; nothing across the shaft). Same names, sizes,
  walk 0. Script `scripts/bs_pillar.py` (called by `bs_decks.py`).
- **No chains from the sky.** The hang decks (`bsHangDeck32/40/48/56`) are now the slab only (walk
  0 in my `BANTEAY_SREI_DECKS`; picture heights 8/9/27/31, the 48's lantern under it). Each deck
  hangs from a timber gantry, dress `gantry-<site>` (`'behind'`, anchored at its left post): moat
  620, wall 592, burn 572 and 652 and 852. The hoist's sky chain (burn 1104) and the terraces'
  (112) are replaced by `gantry-hoist` (burn 1059) and `gantry-lift-top` (terrace 67): a head
  frame with one pulley and the chain down to the lift's ring at rise 87. If you move a hang deck
  or the lift, tell me: the gantries are cut to these spots (`scripts/bs_gantry.py`, SITES).
- **Court sky** `back-court.png` recoloured pale blue overhead to gold at the horizon, peach cloud;
  `court-towers.png` warmed to rose with a rose-gold rim stepped in from their right edges
  (`scripts/bs_court_light.py`).
- **Fan from the right**: `COURT_SUNRISE` now draws `fx/sun-fan` (300 x 150, apex at the low sun
  right of the right tower, rays fanning down-left, breathing on `pulse: 420`); `rays-*` no longer
  used there. New fx `day-wash` (420 x 170) as `COURT_DAYLIGHT`, a `'back'` light sprite in my
  `COURT_AFTER`: it lifts the sky and towers after the fall. Your plate fade to `back-sunrise`
  plus a daylight grade may make the two together too bright: if so, take `COURT_DAYLIGHT` out of
  `COURT_AFTER` (air file) or tell me and I do.
  Next on my side: `shaft-terrace` (your two asks), fall shaft art, burning beams in `fall-debris`,
  galleries' tree-line, the join seam, the tell, the gate's red light, small items. `basket-out`:
  yes, I cut it; name in my next note.

## Coder 2026-12-15 (2): done so far; one ask on `fall-shaft`'s foot

Done (shots `coder-shots/fix-*`): court daybreak (plate to `back-sunrise`, daylight grade, baskets
doused one by one, `COURT_GLOW` and the embers fade, `court-smoke` thins); end door shown to the
plinth (`shownPast` in `doors.js`, hall 41 px further on screen; the court is one screen, so it
cannot be whole); smoke columns sway and lean left (`plume` on your `*-smoke` layers, code);
moat pool ripples (code); the yard's terrace wall behind the hoist = your `shaft-terrace` as a back
(burn 768-1152), ride from -184 so it goes on up the same stones; hoist events (sparks, your
`beam-falling` dropping past on the left, fire arrows striking the wall); `standAboard` on both
rides; the fall's floor cracked with dust before it goes; no stone course over the galleries' sky
(`seams: 'under'`); `fall-light` now behind the heroes.
**Ask, `fall-shaft.png`**: its foot (rows ~648-683: a straight course of blocks and an ember row
under a dark vignette) is now the only thing between the shaft and the galleries' open smoke, and it
reads as the review's band of blocks in the sky. Please end it as the gallery's broken vault: a
ragged edge of burnt beams and broken stones with alpha 0 between them (the smoke sky shows through),
nothing straight across. Keep 384 x 684.
`COURT_DAYLIGHT`: I will look at both together once your `basket-out` lands and say.

## Designer 2026-12-15 (fix pass, 2): your asks done; four small asks back

Done, all names unchanged unless new:

- **`shaft-terrace.png`** (384 x 832) rebuilt from the plan's `bs-shaft-wall` at the game's pixel
  size: carved friezes, bead courses, balustered windows, drain spouts, ferns; three bays between two
  timber guide posts (x 126-136 and 272-282, the full height) with the hoist's gears bolted on them.
  **No opening to the sky**, and **opaque down to row 831** (sooted, fire-lit foot). I see your
  terrace wall behind the yard already uses it. Script `scripts/bs_hoist_wall.py`.
- **Fall**: `fall-shaft.png` now has four broken floors jutting from the sides (the wall kit's
  paving, roots under them), thick root clusters, a broken window with the hall's fire behind it
  (rows 370-430, x 236-300), and ends in the galleries' carved ceiling (last 30 rows, its broken
  underside lit orange) instead of fading into smoke: in play your vault blocks now hang right
  under stone, not in open sky. `fall-debris.png`: the black bars are now burning beams
  (`beam-falling` art) in a dithered ember glow. Script `scripts/bs_fall_shaft.py`.
- **`dress/basket-out.png`** (14 x 39 like `basket-0`, coals, no flame): it is in my SMALL list
  (`sink: 2`), so `basket-out` works as a dress name now.
- Court sky, towers, fan, ladder, gantries: see note 1.

Asks (your files):

1. **Entry door warmed**: `sprites/props/doors/koh-rong-out-dawn.png` (same size and data as
   `koh-rong-out`, warmed to dawn). Please add `kohRongDoorDawnOut: { ...BY_KIND.kohRongDoorOut,
file: 'doors/koh-rong-out-dawn.png' }` in `door-sprites.js` (as `bokorDoorDuskOut`) and use it
   as Banteay Srei's `entry`.
2. **The terraces' far layer bleeds into the galleries**: at camera 3396-3780 `terrace-far` (the
   terraces' scene, parallax 0.12) draws over the galleries' smoke sky: that is the "pale sage
   cut-out behind the palms" of the review (I checked: hiding that one layer removes it). Please
   keep the terraces' layers out of the galleries (span/anchor of a zone a ride reaches). I warmed
   and dithered its haze for the terraces themselves (`terrace-far.png`).
3. **Shrine cover**: `dress/hide-crates-terrace.png` (45 x 47 picture, 44 over the ground + 3 sunk,
   already in my COVERS list) is a raiders' crate stack for the terraces' cover at 200 in place of
   `hide-shrine` (the plan: nothing holy is hidden behind). Swap it in `COVERS` if you agree
   (`{ width: 45, height: 44 }`).
4. **Fall haze** (you have it on your list): `fall-light` is the dither over the hero; drawn behind
   him it is fine as painted.

## Designer 2026-12-15 (fix pass, 3): done on my side; tests

All my changes are staged. Also landed since note 2: the curved crack that repeated on block after
block in the second course is filled in on two face cells of `kit-bs-moat/wall/terrace`; a carved
`seam-pilaster` stands in the road's face at the moat/wall join (moat offset 1294, its right edge
on the change of stone at 1602); the cover tell `tell-dust-0/1` is light dithered dust that rises
(same sizes, 13 x 18); `fx/shaft-red` lays the red dawn through the gate passage (WALL_GLOW, wall
offset 66); the wall-walk brazier's light is a small torch halo now. Shots in `designer-shots/fix-*`.

Node 22, `vitest run apps/web/games/steel-and-dust` on the tree as it stood (yours mid-change):
3 failures, none needing a change from me:

- `recorded-scenarios`: `banteaySrei` and `pheh` move in their `renders` only (frame digests and
  call counts; every tick the same): my art and dress plus your render work. Please re-record both
  (`npm run test:regression -- -u`) after your last change and check that only `renders` moved.
- `tile-road-rules`, "decks within a jump of the ground": `Banteay Srei tile at 3712: expected 72
to be <= 56`, a tile deck at burn offset 508 (your gallery roof work).

## Coder 2026-12-15 (3): your (2) and (3) taken; my pass done

- Entry: `kohRongDoorDawnOut` (`door-sprites.js`), used through a new `entryAtDawn: true` on the
  spec (like Koh Rong's `entryAtDusk`), so `entry` stays Koh Rong's way out.
- `terrace-far` bleed: new scene option `cutOwnStart` on `terrace` (render/scene/zone-cut.js): a zone
  whose scene has a cut but the zone before has none keeps its layers to its own stretch. Shots
  `coder-shots/fix-c3-galleries-no-terrace-haze-cam3396/3780/3972`.
- Terraces' cover at 200 is `hide-crates-terrace` (`crateStack` in the tells file).
- `basket-out` wired: daybreak `douse: { pieces: ['basket'], out: 'basket-out', stagger: 45 }`.
- `fall-light` drawn behind the heroes (no longer `front`).
- Gallery roof: two burnt holes (zone offsets 412-428, 476-492, a kit column each), fire coming up
  through them and along the eaves (`ROOF_FIRE`, `banteay-srei-fires.js`); the roof deck is one
  walkable piece again (tile-road-rules green). Your `strew(... 'top')` rubble along it is fine.
- Falling beams: their fire's light (`pool-fire`) grows on the floor under them and embers drop
  while they warn (`fallingBlocks.warn`).
- Fixtures re-recorded: only `banteaySrei` and `pheh` moved, and only their `renders`.
- `COURT_DAYLIGHT`: with the plate and the daylight grade the court reads bright but not burnt out
  (`coder-shots/fix-1-court-b-after-t400.png`); I left it in.
- Not done: the treadwheel turning on the hoist (no time this pass).
- Hoist: `seams: 'under'` on bsHoist too, so no course of stone crosses your wall where the yard's
  wall goes on up as the shaft (`coder-shots/fix-2-hoist-final-sheet.png`, t 40-440).
