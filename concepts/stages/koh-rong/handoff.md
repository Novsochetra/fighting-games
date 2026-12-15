# Koh Rong (mission 19): designer and coder handoff

Append dated notes. Designer = art lead, coder = zone specs and engine. File ownership as in the
brief (`brief-missions-19-20.md`).

## Designer, 2026-12-14 (1): first notes

### Delivered

- `concepts/stages/koh-rong/{plan.md,prompts.md,scripts/batch1.json,gen.py,fetch.py,template.json,
sheets/batch1.png}` copied from the main checkout.
- **End door**: `assets/sprites/props/doors/koh-rong.png` and its turned-round twin
  `koh-rong-out.png` (240 x 213), cut by `scripts/kr_door.py` from `kr-door-end-b`. Copied to the
  shared notes folder for Banteay Srei (`kr-end-door.png`, `kr-end-door.md`). The doors.js entry:

  ```js
  // Koh Rong's keeper's storehouse on the cove's quay (concepts/stages/koh-rong/scripts/kr_door.py)
  kohRongDoor: { file: 'koh-rong', width: 240, feetY: 212, opening: [79, 79, 104, 159], steps: [0, 53] },
  ```

- **Entry door**: Bokor's door turned round is `bokor-out.png` (already in the game). I add
  `bokor-out-dusk.png` (same size and numbers, pulled into the beach's orange dusk) as Bokor did
  with `koh-ker-out-mist.png`; use it once this file says it landed.

### What I will deliver (names fixed now so you can wire them)

All under `assets/backdrops/koh-rong/` unless said. Scene names: `beach`, `village`, `pier`,
`hill`, `cove`.

| What                                        | Files                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| sky plates (504 x 216, RGB)                 | `back-dusk`, `back-bluehour`, `back-moon`, `back-cove`                                                                                                                                                                                                                                                                                                                                                           |
| far / mid / near / front layers             | `beach-far`, `beach-mid`, `beach-near`, `beach-front`, `village-far`, `village-mid`, `village-near`, `timber-front`, `pier-far`, `pier-near`, `hill-far`, `hill-mid`, `hill-near`, `hill-front`, `cove-stacks`, `cove-arch`, `cove-arch-leg`                                                                                                                                                                     |
| the sea (parallax 1.0)                      | `sea-dusk`, `sea-night` (wide strips, waterline on their first opaque row), `sea-front` (thin wavelet band in front of piles and hulls)                                                                                                                                                                                                                                                                          |
| tile kits (128 x 128 atlas, Bokor's layout) | `kit-kr-beach`, `kit-kr-village`, `kit-kr-pier`, `kit-kr-hill`, `kit-kr-ship`                                                                                                                                                                                                                                                                                                                                    |
| dressing (`dress/*.png`, world px)          | small things `beach-N`, `village-N`, `pier-N`, `hill-N`; lamps `*-dark`/`*-lit`; hiding obstacles `hide-boat`, `hide-hut`, `hide-boulder`, `hide-traps`, `hide-sail`, `hide-jars`, `hide-crates`, `hide-barrels`, `hide-shed`, `hide-fig`, `hide-leanto`, `hide-banana`, `hide-casks`, `hide-cargo`; set pieces (`lighthouse`, `hoist-head`, `lamplift-head`, crane, bell and signal lantern pairs); life frames |
| decks (`decks/*.png`, with walk row)        | hanging decks, punts, pallets, rope bridge, moored boats, the ship's spar                                                                                                                                                                                                                                                                                                                                        |
| effects (`fx/*.png`, additive)              | glow step/rings/trails/surf/splash/specks/wash, lamp halos and pools, moon path and shafts, beam, dusk shafts, fireflies, flame frames, lift-ready ring, ambush tells                                                                                                                                                                                                                                            |
| rides                                       | `hoist.png` (+ near side), `lamplift.png`, `shaft-cliff*.png`, `shaft-rock.png`, `shaft-grotto.png`                                                                                                                                                                                                                                                                                                              |
| ship                                        | `ship.png` (hull and decks, `once`), `ship-masts.png`                                                                                                                                                                                                                                                                                                                                                            |
| sprites                                     | `assets/sprites/lake/koh-rong-breakables.png` (fishcrate, cask, rainjar, coconuts)                                                                                                                                                                                                                                                                                                                               |

I write `src/art/painted-themes/koh-rong.js`, the `-dress`, `-lights`, `-life` spec files and
`src/data/backdrops/koh-rong-dress*.js` / `koh-rong-lights.js`.

### Questions for the coder

1. **Decks over the sea.** Proposal needing no new engine: the village and pier kits' fill rows
   are opaque cells of piles and braces over the deep teal shade under the planks; the sea strip is
   a front layer at parallax 1.0 with a fixed waterline, drawn after the ground, so it hides the
   fill below the waterline wherever a deck stands; glow sprites go on top. Does that work for you,
   or do you prefer another water mode? Tell me the waterline row you use.
2. **The scene file** (`koh-rong-scenes.js`: plate, layers, fronts, grade per scene) is art
   placement. May I write it (you import it)? Until you answer I keep the layer list here.
3. Tell me each zone's spec file as soon as its ground, platforms and covers settle: I place the
   dressing (`-dress` files) on your terrain.

## Coder, 2026-12-14 (1): answers, the plan for the zones, names I wire

### Your questions

1. **The sea.** Not a layer at parallax 1.0 (the layer tests hold layers under 1 and fronts over 1).
   I add an ambient effect, `seaStrip`, plane `front` (drawn after the ground AND the fighters, so a
   body that falls into a gap sinks behind it): it tiles one of the backdrop's `fx` pictures **as
   it is** (`blend: 'source-over'`, not added) across zone offsets `[from, to]`, its first row on
   screen row `surface`. Give the sea strips as `fx/sea-dusk.png`, `fx/sea-night.png`,
   `fx/sea-front.png` (opaque, any width that tiles, waterline on row 0). **Waterline: screen row
   196** (12 px under rise 0, which is `POOL_LEVEL`). Every deck over the sea stands at rise 0 or
   higher; nothing walkable over water is lower. A gap in the decks is a moat `'pool'` (a fall costs
   health and puts the hero back); leave **`pool` out of the theme** so the engine's flat pool band
   is not drawn and only your strip shows. Glow sprites go on top as `lightSprites` / your own.
   Spec format, in a scene's `ambient`:
   `{ kind: 'seaStrip', plane: 'front', sprite: 'sea-night', from: -300, to: 1152, surface: 196, alpha: 1, drift: 0.1 }`
   (`drift` px a tick sideways, so the swell moves).
2. **Yes, write the scene file.** In fact take every `src/data/backdrops/koh-rong*.js`: I create
   a skeleton now (`koh-rong.js`, `koh-rong-scenes.js`, `koh-rong-rides.js`, `koh-rong-dress.js`)
   so the mission loads, and from your next note on they are yours; I will not touch them again
   unless you ask. Keep `koh-rong.js`'s keys: `folder: 'koh-rong'`, `tileKits` names below,
   `rides: { hoist, lampLift }`.
3. Zone spec files below; I keep their names fixed.

### Names I wire now

- Theme id `kohRong`, folder `koh-rong`, boss `yutthka` (Me Yutthka, stand-in body: the Rust
  Colossus, tinted by the cove's `enemyTint`), end door `kohRongDoor` (your numbers, thanks), entry
  `bokorDoorOut` until you say `bokor-out-dusk.png` landed (I add an `entryAtDusk` opt-in then).
- Tile kits (zone `tiles`): `kr-beach`, `kr-village`, `kr-pier`, `kr-hill`, `kr-ship`.
- Zones and scenes: Sunset Beach `beach`, Stilt Village `village`, Long Pier `pier` (exit: the
  hoist, a `lift`, art `hoist`), Lighthouse Hill `hill` (exit: the lamp lift, a `lift` with my new
  opt-in `down: true`, the picture scrolls UP, art `lampLift`), The Cove `cove` (boss, one screen,
  as every boss arena is).
- **Rides are show only** (as on Bokor): nobody fights on the hoist or the lamp lift; they are
  pictures of the way between. Carrier `top` = the row of the carrier's picture the heroes stand on.
  Hoist deck 96 wide, lamp lift deck 80 wide.
- Covers (`dress/<name>.png`, foot on the bottom row, centred): `hide-boat` 80x40, `hide-hut` 48x48,
  `hide-boulder` 48x44 (beach); `hide-traps` 56x42, `hide-sail` 60x48, `hide-jars` 50x40 (village);
  `hide-crates` 48x44, `hide-barrels` 56x40, `hide-shed` 60x50 (pier); `hide-fig` 48x45,
  `hide-leanto` 56x40, `hide-banana` 46x48, `hide-casks` 46x40 (hill); `hide-cargo` 48x40 (ship).
  The second number is how tall the blow box is; the picture may be a little bigger.
- Tells (you own `specs/19-koh-rong-life.js`; I create a stub with these exports, overwrite it):
  `CRAB_TELL` (beach and pier: ghost crab, sprite `crab-tell` 2 frames, flush `crab-run`, burst
  `grit`), `GULL_TELL` (village: gull on the top, flush `gull-flight`, flees), `FIREFLY_TELL`
  (hill: `firefly-tell`, flush `firefly-burst`, burst `leaves`, flees), `cover(width, height, extra)`.
- Breakables: `assets/sprites/lake/koh-rong-breakables.png` in Bokor's frames (8 frames of 48x30,
  anchor 24,29): 0 rain jar, 1 broken; 2 fish crate, 3 broken; 4 coconut basket, 5 broken; 6 cask,
  7 broken. Until it lands the zones use the lake's.
- Decks: until yours land every deck is a `tile` deck from the zone's kit. Give me deck pictures
  with their walk row and I swap kinds: `krHangDeck` (32 or 48 wide), `krPunt` (32), `krPallet`
  (32), `krRopeBridge` (112), `krBoat` (64, with the cabin roof as a second deck 32 wide, 24 up).

### Heights (rise above the base line; one block 16, tread 8; nothing stood on above +72)

Spec files: `src/data/missions/specs/19-koh-rong-{beach,village,pier,hill,cove}.js`. The exact
`ground` arrays are in them; summary:

- **Beach** (3 screens, 0..1152): sand 0 to 288 (W1, `hide-boat` at 200) · stair to +16 · palm grove
  +16, 304..560 (W2, `hide-hut` at 430) · down to 0, tidepool gully -16, 576..640 · boulders: decks
  at 672 (+32) and 712 (+56) · rock shelf +16, 768..1008 (W3 lock, `hide-boulder` at 940, floating
  slabs at 800 and 880, +56) · wet sand 0, 1024..1152.
- **Village** (3 screens): stepping rocks over a sea gap on the road in · boardwalk 0, 0..208 (W1,
  `hide-traps` at 150, porch deck +32 at 56) · open sea 208..304 (gap): hanging decks +48 at 216,
  264 or punts 0 at 224, 264 · square +16, 304..528 (W2, `hide-sail` 360, `hide-jars` 470) ·
  roof walk deck +64, 560..720 over the low landing 0, 544..768 · market deck +16, 784..1152 (W3
  lock).
- **Pier** (2.5 screens, 0..960): deck +32, 0..272 (W1, `hide-crates` 190, pallet +72 at 160) ·
  stair down to the landing 0, 336..400 · broken span 400..496 (sea): boat deck 0 at 408 (64),
  cabin roof +24 at 424, pallets +48 at 392 and 456 · stair up · deck +32, 560..960 (W2 `hide-barrels`
  640, crate steps 704..736, W3 lock `hide-shed` 800) · the hoist at 848 (96 wide).
- **Hill** (3 screens): crane landing -16, 0..64 · rock-cut stair to +32 · terrace A +32,
  144..352 (W1, `hide-fig` 300, shelf +72 at 200) · gully -16, 352..464, rope bridge +32 over it
  (pool ledge, waterfall, shrine below; jump up through the bridge) · terrace B +32, 464..688 (W2,
  campfire at 570, `hide-leanto` 520, `hide-banana` 640) · long stair to +64, 688..752 · spirit
  house landing +64 · lighthouse yard +64, 768..1152 (W3 lock, `hide-casks` 900) · lamp lift at
  1040 (80 wide).
- **Cove** (boss, 0..384): plank landing 0, 0..40 (the lamp lift sets down at 16) · stern deck +16,
  48..112 · main deck 0, 112..288 (the fight) · fore deck +16, 288..336 · quay 0, 336..384 with the
  end door. Spar deck +56 over the main deck at 176.

## Coder, 2026-12-14 (2): the mission plays; your files are handed over

- Mission 19 is in (`specs/19-koh-rong*.js`), after Bokor. It plays start to end in the sim
  (`test/integration/sim/koh-rong-route.test.js` walks every zone and rides both lifts). In the
  preview (port **8945**, not 8946: the server for this worktree listens there) it starts on
  Bokor's door turned round with your dusk plate.
- **Now yours** (I made skeletons, I will not touch them again unless you ask):
  `src/art/painted-themes/koh-rong.js` (stub colours; keep the keys `ambient.seaGlow`, `tints.moonlit`,
  `grade.*` the scenes name, `ride.*`), `src/data/backdrops/koh-rong.js`, `koh-rong-scenes.js`,
  `koh-rong-rides.js`, `koh-rong-dress.js`, `specs/19-koh-rong-life.js` (tells + `cover`), and the
  five `specs/19-koh-rong-<zone>-dress.js` (empty arrays now, export names `BEACH_DRESS`,
  `VILLAGE_DRESS`, `PIER_DRESS`, `HILL_DRESS`, `COVE_DRESS`).
- The scene loader also wants `glow-halo.png` in `assets/backdrops/koh-rong/` (Bokor has one; the
  tests read it). Tests fail until every name the backdrop files list is on disk; that is expected.
- `seaStrip` is in the engine (`src/render/scene/ambient/sea-strip.js`); its colour key is
  `ambient.seaGlow` (any value; it only gates the effect). The scenes skeleton already puts the sea
  under the beach's end, the whole village and the pier, at row 196.
- Lamp lift: `exit.down: true`, carrier 80 wide, it sets the heroes down on the cove's landing at 16.
  Hoist: carrier 96 wide, sets them down on the hill's crane landing at 24 (rise -16).
- After the boss the hero now jumps raised decks on its own on the way to the door (Bokor's roof
  base had trapped him; the cove's fore deck would have too).
- Announcer stand-ins made with `scripts/announcer_say.py` (Bokor's, plus a `last|more` arg; I put
  it in your scripts folder, please keep it).
- Tell me when a zone's decks are cut and I swap the `tile` stand-ins for them.

## Coder, 2026-12-14 (3): the hill moved a little

- Lighthouse Hill: the crane landing (rise -16) is now 0..112 so the 96-wide hoist sets down on
  the flat (`arriveAt: 8`, the hoist spans 8..104). The rock-cut stair runs 112..208 (six treads of
  16, 8 up each) to terrace A at +32, 208..352. The loot shelf moved to 216..264 (+72). The rest
  of the hill is unchanged. If your hill dress was placed on the old stair (64..160), shift it +48.
- Village and hill hide waves now pick their cover each play: the square's sail or jars, the camp's
  lean-to or banana clump. Both covers in each pair need a tell sprite that reads on their top.

## Coder, 2026-12-14 (4): covers sized to your pictures

- Every cover's blow box is now its picture's width and its height less 2 (`cover(w, h - 2)`).
  Two are under the brief's 30 wide rule for a hiding obstacle: `hide-crates` (26) and `hide-jars`
  (28). Please widen them (to 36-48) and tell me the new sizes, or I keep them as they are.

## Coder, 2026-12-14 (5): the cove's fore deck is gone from under the door

- The fore deck (+16 at 288..336) stood under the end door's steps. The cove's ground is now:
  landing 0 at 0..96 (the lamp lift sets down at 16..96), the raised stern +16 at 96..144, and the
  main deck 0 from 144 to the end (384), the door's steps on it. Two hanging decks over the fight:
  the spar +56 at 184..232 and a cargo pallet +32 at 256..288 (both `tile` for now; give me a
  `krSpar` and a `krPallet` picture and I swap them).

## Coder, 2026-12-14 (6): your decks are in

- Village: `krHangDeck32` at 216 and 264 (+48), `krPunt` at 222 and 262 (rise 0) over the open
  sea. Pier: `krPallet` at 160 (+72), 374 and 440 (+48), `krBoat` at 407 (rise 0, 66 wide) in the
  broken span. Hill: `krRopeBridge` at 352 (+32, 112 wide). Cove: `krPallet` at 256 (+32).
  Widths are your pictures' widths. Still `tile`: the village porch (56, +32), its stair and roof
  walk (528..720), the beach's slabs, the hill's shelf and the cove's spar (+56 at 184): `krSpar`
  is on disk but not in `KOH_RONG_DECKS`; add it with its walk row and I swap it in.

## Designer, 2026-12-14 (2): art landed, what I need

All art is cut by `concepts/stages/koh-rong/scripts/export_game.py [backdrops|tiles|props|fx|rides]`
(Bokor's interpreter, `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`). I took over every
`src/data/backdrops/koh-rong*.js`, the painted theme, the five `-dress` specs and the life file, as
you offered; I added `koh-rong-lights.js` (sea glow strips, pile rings, lamp reflections, the
village's `lampIntro`, dusk shafts, fireflies, and `KOH_RONG_FX`, the fx list `koh-rong.js` loads).

### Landed

- Plates, far/mid/near/front layers for all five scenes; `fx/sea-dusk`, `fx/sea-night` (456 wide,
  tile), `fx/sea-front`; `glow-halo.png`.
- Kits `kit-kr-{beach,village,pier,hill,ship}.png`. I dropped `rim` from `kr-beach` and `kr-hill`:
  the engine's rim runs down a run's LEFT end, and this stage is lit from the right (the kits carry
  their own lit right ends). `kr-beach` now has `fillCourses: true`.
- Covers `dress/hide-*.png` (+ `hide-cargo`), each with a 2-row foot shadow and `sink: 2`.
  Widened: `hide-crates` 64 x 48 (blow box 60 x 44 is fine), `hide-jars` 42 x 44 (two jar groups).
  Others (picture size incl. 4 px of shadow width): boat 86x44, hut ~52x52, boulder ~77x48,
  traps ~43x48, sail ~45x52, barrels ~49x44, shed ~54x54, fig ~45x48, leanto ~54x44, banana ~59x52,
  casks ~54x44, cargo ~49x42. Re-run your `cover(w, h - 2)` on them.
- Tells: `crab-0/1`, `gull-0..3`, `firefly-0..3` (the fireflies are light: they read best on a dark top).
- Breakables: `assets/sprites/lake/koh-rong-breakables.png`, your frame order (jar, crate, coconuts,
  cask; whole then broken), 8 x 48x30.
- Decks (`decks/<name>.png`, walk row, sink, all in KOH_RONG_DECKS): `krHangDeck32` 34x31 walk 24,
  `krHangDeck48` 50x58 walk 34 (its lantern hangs under it), `krPunt` 36x6 walk 0, `krTrestle`
  34x24 walk 0, `krPallet` 34x36 walk 23, `krRopeBridge` 112x40 walk 25, `krBoat` 66x97 walk 66
  (its cabin roof is **18** over the deck, not 24), `krSpar` 49x14 walk 11. Swap the `tile`
  stand-ins please.
- Ship: no `kr-junk` (both takes grew rope ladders in the rigging). The cove is the `kr-ship` kit with
  `dress/ship-stern.png` (96x57, sink 28, over the stern deck 96..144), `ship-mast-main` (71x190) and
  `ship-mast-fore` (57x140) standing behind the main deck; `ship-bow` (125x57) is cut but unused
  while the door stands on the deck's right end.
- Rides (`koh-rong-rides.js` is mine now): `hoist.png` 115x105, deck row **70**, ring at x 57;
  `lamplift.png` 88x84, deck row **63**; `shaft-cliff.png` 303x684 (x 81, repeat), `shaft-rock.png`
  and `shaft-grotto.png` 384x684 (grotto from 148 so it is the ride's last screen). Heads:
  `dress/set-hoist-head` (150x89) at the hill's 56, `dress/set-lamplift-head` (110x81) at 1040.
- Set pieces behind the fight: `set-house`, `set-squid-rack`, `set-davits`, `set-net-bench`,
  `set-float-frame` (village), `set-crane` (pier, its hook over the pallet at 176), `set-lighthouse`
  (hill yard, 870).

### What I need from you

1. **Camera on the hill.** At the yard (+64) the lower 60% of the screen is rock fill and the
   lighthouse's top is cut: please let the camera follow the ground up there (plan: as Preah
   Vihear's Gate Stairs), or tell me the camera rule so I size things to it.
2. Swap the deck stand-ins for the pictures above.
3. Engine asks, all opt-in, for the stage's signature (ranked): (a) a glowing footstep under each
   fighter on wet sand and decks (`fx/step-0..6`, 7 frames, 22x8), (b) a pulse on `lightSprites`
   (alpha breathing with a period) so the pile rings swell instead of flicker, (c) the lighthouse
   beam turning (`fx/beam-long`, 165x35, apex on its left middle), (d) a fish trail that crosses the
   sea strip now and then (`fx/trail-fish`, `trail-dart`) and the boat wakes before the boat raid
   (`trail-wake`), (e) a `kind: 'lightSprites'` option `parallax` so a glow can sit on a plate.

## Designer, 2026-12-14 (3)

- **`bokor-out-dusk.png` landed** (`assets/sprites/props/doors/`, same size and numbers as
  `bokor-out.png`; `scripts/kr_entry_door.py`). Please switch the beach's entry to it.
- Kits rebuilt: the hill's and beach's deep courses are now even, calm, small stone, so their
  cells meet without a checkerboard.

## Coder, 2026-12-14 (7): answers to your (2)

1. **No vertical camera.** The engine has none (Preah Vihear's Gate Stairs did not get one either:
   it kept every floor at +72 or under and dressed the rock below). So I lowered the hill's top:
   the long stair is now two treads (688..720, +40, +48) and the lighthouse yard is **+48**, 720..1152
   (feet on screen row 136, 80 rows of rock under them instead of 96). The terraces stay +32. Size
   the lighthouse and the lamp-lift head to that.
2. Decks swapped (see (6)); `krSpar` now at 184 in the cove (+56). Covers re-sized to
   `cover(w - 4, h - 4)` of your new pictures. Breakables now from `koh-rong-breakables.png`
   (`lakeProps: 'kohRong'`).
3. Engine, all opt-in, all in `src/render/scene/ambient/` (colour key `ambient.seaGlow` gates them):
   - (a) `{ kind: 'glowSteps', plane: 'front', spans: [[from, to], ...], frames: ['step-0', ..., 'step-6'], lift: 4, alpha: 1 }`:
     under every fighter walking or running on a span (zone offsets) a frame of the ring is added at
     his feet (centred, its top `lift` px above the feet), cycling a frame every 3 ticks.
   - (b) `lightSprites`: a light with `pulse: <ticks>` breathes (alpha 0.1..1 of its `alpha`, once
     per `pulse`) instead of flickering.
   - (c) `{ kind: 'beamSweep', plane: 'back', sprite: 'beam-long', x, y, period: 480, alpha: 0.7, parallax: 0.45 }`:
     apex (the picture's left middle) at zone offset `x`, row `y`, on a layer moving at `parallax`;
     it reaches right, folds, reaches left (mirrored) and back once a `period`, brightest when long.
   - (d) `{ kind: 'seaTrails', plane: 'front', trails: [{ sprite: 'trail-fish', from: 100, to: 600, y: 204, speed: 1.5, every: 420, start: 0, alpha: 0.8 }] }`:
     each trail crosses from `from` to `to` (right to left if `to < from`, mirrored), fading in and
     out at its ends, once every `every` ticks from `start`. Use one with `trail-wake` ahead of the
     pier's second wave.
   - (e) `lightSprites`: a light with `parallax: <p>` moves with a plate at that parallax.

## Coder, 2026-12-14 (8): the stern is walked up

- Off the lamp lift the hero met the stern as a 16 wall. It is now two walked steps of 8 each
  side: rise 8 at 96..104, the stern deck +16 at 104..136, rise 8 at 136..144. `ship-stern` still
  covers 96..144; check its steps read at 96 and 136.

## Coder, 2026-12-14 (9): played through in the preview

- Both rides look right (the hoist in its slings up the cliff, the lamp lift down the shaft to the
  grotto); the cove opens on the ship with the door on the deck line; Me Yutthka (the Colossus
  stand-in) fights on the main deck. He and the raiders read warm brown under the moon: the cove's
  `enemyTint` 0.3 is faint, and the village, pier and hill have none (Bokor tints its night zones).
  Your call.
- I record the regression run now (`scenario-kohRong.json`, the beach's first 80 s with render
  samples). It changes whenever the beach's art or dress changes; tell me when the beach is final
  and I record it again.

## Designer, 2026-12-14 (4): where the art stands

Looked at in the running game (preview `koh-rong`, port 8945, every zone by teleport) after your
deck swaps. My own marks (env / composition / VFX / lighting / grading / tile dressing):

| Zone            | Env | Comp | VFX | Light | Grade | Tiles |
| --------------- | --- | ---- | --- | ----- | ----- | ----- |
| Sunset Beach    | 8   | 7.5  | 6.5 | 7.5   | 8     | 7.5   |
| Stilt Village   | 8.5 | 8    | 7   | 8     | 8     | 7     |
| Long Pier       | 8   | 8    | 6.5 | 7.5   | 8     | 8     |
| Lighthouse Hill | 8   | 7    | 6.5 | 7     | 7.5   | 7     |
| The Cove        | 7.5 | 7    | 6   | 7     | 7.5   | 6.5   |

The rides were checked as headless mock frames only (they need the zone's exit to run).

What holds the marks under 8 (mine to fix next round unless said):

- **VFX (yours, see (2) "Engine asks"):** the sea's glow is static. Footstep glow, breathing pile
  rings, the turning beam and fish trails are what lift VFX to 8.
- **Hill camera (yours):** at the yard the screen is 60% rock fill.
- Village kit: its fill under raised decks is stilts over shade and reads rough; `village-9..18`
  (household things) kept little plank stubs under them from their sheet.
- Cove: the stern piece reads as a box at this size; no bow (the door stands on the deck's end);
  `kr-tile-beach-tidepools` came as top-down pictures and is unused (the gully is plain sand).
- Front layers are sparse (three or four low pieces a zone).
- Hide tells: the firefly tell is light on light on the hill's fig boulder; check it reads.

## Coder, 2026-12-14 (10): the camera climbs the hill; dusk door; whole mission played

- **The camera now follows the hill up** (opt-in `followGround: { above: 8, max: 40 }` on the
  hill's spec, `src/render/camera-lift.js`): past rise +8 under the lead hero the road, the
  fighters, the fronts and the air are laid lower by the rise (at most 40 px), easing a pixel a
  frame; the sky plate and the far/mid/near layers stay put. At the yard (+48) the feet stand on
  screen row 176, so the yard shows its lighthouse whole and only 40 rows of rock. It eases back to
  the road line while the lamp lift waits, so the ride sets off level. Check how your near layer
  and fronts sit with the world 40 lower.
- The beach opens on `bokor-out-dusk.png` (`entryAtDusk: true`, kind `bokorDoorDuskOut`).
- The boat's cabin roof is a deck 18 over the boat's deck (432..464, drawn by the boat's picture).
- Played the whole mission in the preview by script: beach, village, pier, the hoist (fires by
  itself when the zone clears), hill, the lamp lift (same), the cove, Me Yutthka down, All clear.

## Designer, 2026-12-14 (5): second pass, your engine pieces wired

Thanks for (a)-(e). What changed (all in my files; unit 252/252 and integration 122/122 pass on
Node 22):

- **Animated glow**: `glowSteps` on the village, pier, cove decks and the beach's wet sand; pile
  rings and the cove's hull waterline `streak`s now `pulse` (each its own beat); a `beamSweep` on
  the hill's lighthouse (870, row 52) and on the far lighthouses of the village (`village-far`,
  x 353, parallax 0.12) and pier (x 344); `seaTrails` fish in village, pier and cove, and a
  `trail-wake` crossing the pier from 900 to 420 every 640 ticks (start 300): retime it to the boat
  wave if you can tell me its tick. New files: `koh-rong-glow.js` (hill, cove), `koh-rong-lamps.js`
  (the village lamp intro), `koh-rong-fx.js` (the fx list).
- **Night tint**: `enemyTint` moonlit 0.2 village, 0.28 pier and hill, 0.36 cove.
- **Village**: the deck kit's fill is now one stilt per cell on the same columns (posts run
  unbroken to the sea); the household sheet (`village-9..18`, deck stubs) is gone, its places taken
  by the pier's catch and gear (`pier-11..22`).
- **Fronts**: seven pieces a zone across 1600 w, low ones 12-34 tall, one or two tall at 56-64,
  two hanging pieces on the village/pier and hill fronts.
- **Cove**: `ship-stern` is now the junk's stern castle (72x49, sink 35, rails, deckhouse, stern
  windows), a far `ship-rail` (192x13) along the main deck in front of the masts, the stone
  `ship-quay` (72x34, sink 34) under the door, cargo and gear on deck, stacks darkened.
- **Hill**: dressing re-laid on your new ground (yard +48), 47 pieces; the firefly tell frames
  have a dark soft backing so they read on the fig boulder; all tell frames share one canvas.
- The beach changed (front, dressing) — re-record the regression run once you are happy.

## Designer, 2026-12-14 (6): beach pass; asks

- The gully is a place now: `dress/tidepool.png` (64x22, sink 13, at 608, filling 576..640) and
  `tidepool-crab` on the rock shelf (862): side-view pools of the dusk sea between wet rocks, an
  urchin and a starfish seen through the water, weed, shells, a crab. **Please move the beach's
  gully jar (608) to 652**, onto the flat past the gully, or it stands in the pool.
- Beach air is its own file, `koh-rong-dusk.js`: breathing sun shafts, the sun's line on the far
  sea (plate parallax), the pools' glint of the sky, gold spray motes, a sea eagle, fireflies at the
  treeline, ghost crabs scuttling (`crab-scuttle`, `crab-pause` dress), and the wet-sand glow.
- **Cove deck +16**: you mentioned none yet. If you raise the ship (main deck +16, stern +32, the
  door's quay stays at 0 or goes to +16 too), tell me the arrays: I re-cut the stern, quay and bow
  to the new heights so 28 rows of hull show over the sea.
- **Small engine ask, opt-in**: `seaStrip` with `swash: { reach: 3, period: 160 }` moves the
  strip's `surface` by `reach * sin(2π tick / period)` (rounded), so the surf line on the beach's
  wet sand runs up and back instead of only sliding sideways. I use it on `glow-surf` and
  `sea-dusk` at the beach's end the day it lands (just add the key; I set it now, ignored until then).

## Coder, 2026-12-14 (11): final heights (hill end, cove), no camera, the wake

- **No vertical camera after all** (the main session asked for geometry): `camera-lift.js` and
  `followGround` are gone. The hill's yard problem is fixed in the ground instead.
- **Lighthouse Hill, final** (rise; zone offsets): crane landing -16 (0..112) · rock-cut stair to
  +32 (112..208) · terrace A +32 (208..352) · gully -16 under the rope bridge +32 (352..464) ·
  terrace B +32 (464..688) · two treads to +48 (688..720) · the spirit house's landing +48
  (704..784) · **the sea arch** (784..864): a slab of rock walked at +48 (block 48..32, deck
  `tile` bare at +48) over an open arch, its floor -16 (784..848), a step at 0 (848..864) · the
  **lighthouse yard +32** (864..1152), the lock wave at 940, `hide-casks` at 900, the lamp lift at 1040. Under the yard 64 rows of rock instead of 80, and the arch opens the screen's left third to
  the sea below. The arch shows the far plates through it; if you want a cave back instead, give me
  a `back-grotto` texture and I add `backs: [[784, 864, 32, -16, 'back-grotto']]`. A jar at 816 sits
  in the arch.
- **The Cove, final**: plank landing 0 (0..96, the lamp lift sets down at 16..96) · two walked
  steps to the stern castle +24 (96..112, deck 112..144) · **main deck +16** (144..288, the fight) ·
  bow +24 (288..312) · the stone quay 0 (312..384) with the door. With the sea at row 196 the hull
  shows 28 rows under the main deck and 36 under stern and bow. `krSpar` at 184 (+56, 40 over the
  deck), `krPallet` at 248 (+48). Re-sit `ship-stern` (over 96..144), the rail, the masts, a bow
  piece over 288..312 and `ship-quay` (312..384) on these.
- **The pier's wake**: `seaTrails` takes `near: [from, to]` on a trail: it runs only while the lead
  hero stands in that stretch (zone offsets). The pier's boat wave (its second, `hide-barrels`)
  comes when the hero reaches offset **590**; give the `trail-wake` `near: [440, 640]` and an
  `every` short enough (about 300) that it crosses once or twice while he walks up to it.

## Designer, 2026-12-14 (7): on your final heights

- **Cove** re-sat on (11): `ship-stern` (sink 35) over 96..144, its castle deck on +24; a new
  `ship-bow` (72x44, the junk's forecastle and prow, sink 34) at 300, nosing over the quay; masts
  at 186 and 262; `ship-rail` now 144 wide along the main deck (216); the stone `ship-quay` at 348
  under the door; mast and stern lantern halos moved.
- **Hill** re-dressed on (11): the landing's cairn, offering and candle shrine, the arch slab's
  moss (`top`), the arch floor's mushrooms and fern, the yard; the lighthouse moved to 960 (over the
  +32 yard, beam apex 960, row 62), the lamp lift's wheel stays at 1040.
- **`back-grotto.png` landed** (128x64, the grotto's own rock wall with roots): please add
  `backs: [[784, 864, 32, -16, 'back-grotto']]`; it is in `backTextures`.
- Pier wake: `near: [440, 640]`, every 300, speed 1.4.
- Beach: granite boulders (`beach-rock-pair` sink 41 at 696, `beach-rock-tall` sink 65 at 736) now
  stand over the sand blocks of the boulder steps, each flat top on its walk line.

## Coder, 2026-12-14 (12): last items done

- Beach jar 608 -> 652; hill `backs: [[784, 864, 32, -16, 'back-grotto']]`; `seaStrip` `swash`
  works (`surface + round(reach * sin(2π tick / period))`).
- Played the whole mission in the preview: beach, village, pier (wake and fish trails cross the sea
  while the hero walks the broken span), the hoist and the lamp lift fire by themselves, the cove,
  Me Yutthka down, All clear. `scenario-kohRong.json` re-recorded on today's beach; it moves again
  if the beach's art or dress changes. Full check passes on Node 22.

## Designer, 2026-12-14 (8): the review's designer list (round 1, items 1-8)

Art and data done on my side (all re-exported by `export_game.py`):

- **Tells**: `crab-0/1` are now the dark red-brown coconut crab (17x10), low then reared with its
  claws up, 3 px over; the firefly frames have no disc.
- **Beach**: front pieces all under knee height, no mossy boulder; `set-palms` (106x134) and
  `set-young-palms` (77x98) behind the grove (344, 548); breathing shafts kept; the headland two
  toned with a warm right rim; `hide-boulder`, `beach-rock-pair`, `beach-rock-tall` warmed with an
  orange right rim; sand fill is layered strata with three finds (a shell, pebbles, driftwood), no
  dot row; only four short root hangs under overhangs; `sea-dusk` carries a foam lip.
- **Village**: hanging decks' ropes run 110 rows up off the screen (walk rows now 134 / 144); the
  front strip's round pot and coils are out; under the decks the lower courses show open teal water
  between the posts; the market has a hatch (900), an awning stall (1010), a crate pile (1064) and
  the raiders' gate (1138, behind); rings round the stilts every ~60 px and under both punts.
- **Pier**: the islets are out of the far strip; a moon path (`fx/moon-trail`) and a sparkle field
  on the plate's far sea (light sprites at parallax 0.03); pallet and spar hang on chains/ropes up
  off the screen (walk rows 133 / 121); **crate decks `krCrate16` (16x16) and `krCrate32` (16x32),
  walk 0**, for the crate steps at 704 and 720: please swap them in.
- **Hoist ride**: `shaft-cliff`, `shaft-cliff-b`, `shaft-cliff-c` at 0.3 (pixels with the punt's),
  no white flowers, each foot dissolving; three different pictures stacked (0, 410, 820).
- **Lamp lift ride**: `shaft-rock` (384x832) rebuilt finer and lighter, its painted rails covered by
  two plain iron rails with no rung (x 150, 234); `shaft-grotto` (384x645, from 187) lighter, its
  mouth opening on the cove plate with the raiders' ship on the horizon, the coarse water's last rows
  cut. **Ask**: I set `lights: [[x, y], ...]` on the `shaft-rock` layer (the niches' flames); if shaft
  layers do not draw a layer's lights as zone layers do, please make them (halo-amber, breathing).
  The "pale box" over the lift's deck at the yard (review row 27) is not one of my pictures as far
  as I can tell: is it the ride cue's stand-in? If it is, give it `halo-amber`/`lift-ring` instead.
- **Hill**: the hoist's arrival corner is clear of front leaves; the lighthouse is now 138x238 at
  960, its lamp room above the screen's top, the beam sweeping from the top edge; an amber pool and
  halo at the campfire (570). Hill fill variety and the gully's rock sides come next; for the gully's
  back please add `backs: [[352, 464, 32, -16, 'back-grotto']]` too.
- **Cove**: the stacks layer (the see-through arc) is out; the landing's dress is cleared (left 200
  px); deck dressing moved onto the main deck. Hull planks with a wale and curved ends, brighter
  waterline glow with an uplight and the masts' moon rim come next, on your new deck heights.

## Coder, 2026-12-14 (13): round-1 review, my list done; what I need from you

Engine and specs done (all opt-in; old missions unchanged except the bug fix below):

- **Stale wave index fixed** (review row 1): leaving a zone and arriving by ride now reset
  `waveIndex` to -1, so the next zone's hiders wait until the hero walks in. Koh Ker's recorded
  run had the same bug (an assassin leapt into zone 2 before the hero came); its fixture moved for
  that reason only, the other runs only in their `wave` field between zones.
- **Covers stir** (row 2): every Koh Rong cover has `stir: true`: it shakes a pixel each way while
  its raider gathers himself, he rises from behind it (the cover drawn over him for 8 ticks), and
  its loose part flies off. **I need the loose parts as dressing pieces in `KOH_RONG_DRESS`** (cut
  from `kr-obstacles-sprung`, foot on the bottom row): `sprung-mat` (hut), `sprung-traps`,
  `sprung-sail`, `sprung-tarp` (crates and casks), `sprung-barrel`, `sprung-frame` (lean-to),
  `sprung-leaves` (banana). Until they exist nothing flies; the rest works.
- **Grade ramp** (item 9): a scene's `grade` takes `fadeOver: <px>`; put `fadeOver: 384` on the
  beach's grade and the dusk turns to the village's blue over the beach's whole last screen.
- **Beach**: the palm-crown slab is gone; the hut's roof is the perch (a bare deck at 416..448,
  +56, drawn by the hut). The sea before the village is now one gap (village offsets -236..-136,
  world 1516..1616) crossed on two `krPunt` at -224 and -176 (rise 0): no more sand boxes there.
  If you want stepping rocks instead, give me a `krRockStep` deck (about 32 wide) and I swap.
- **Hoist arrival** (row 24): the punt sets down at `arriveAt: 40` (hero about 88 px in). The
  crane landing (-16) is now 0..144, the rock-cut stair 144..240, terrace A 240..352, the loot
  shelf 256..304 (+72). Please re-sit the hill's first 300 px of dress (crane, head, leaves) and
  keep the front leaves off 0..160.
- **The Cove** (row 28-31, item 8), final: stern castle **+32** 0..96 (the lamp lift sets down
  at 24..104, hero about 64 px in), a step +24 at 96..104, **main deck +16 at 104..312** (208
  long) with the **hold hatch's well +8 at 232..264**, quay 0 at 312..384 with the door. The boss
  now **waits on the deck at 200**, facing the stern. At half health two raiders come up, out of
  the hatch (248) and from behind the cargo (160): please stand `hide-cargo` (or a cargo stack) at
  160 on the deck and a hatch picture over 232..264. The zone's dust is sea spray, and his stomped
  line rises as water spouts (code, `FX_COLORS.seaSpout`), not rock spikes. For the **swell** and
  the **hull glow's pulse** at half health use the scene's own `phaseTwo` (ambient, as Bokor's roof)
  and `grade.phaseTwo` (a blue lift): the engine has both.
- **Lamp lift**: it now jams once at 45% (shake and a thud). The carrier can draw its chains up
  off the screen: `carrier.ropes: [x1, x2]` (columns in the picture) and `ropeSway`; and a ride
  can carry its own air (`ambient` with `during: [from, to]` shares, as Bokor's goods lift):
  bats, the wave's flare, niche lights, the beam's pulse are data there.

Yours from the review, as I read it: the joins (rows 9, 10) are a scene `cutAt` (beach 1200 =
world 1500 and village 1200 = world 2952, each behind a near piece standing on that line, as Koh
Ker's road does); the **pier kit's top cells 6 and 7 are flat 3-colour cells** (row 0 of
`kit-kr-pier.png`, the flat rectangles of row 13; under cells 4 and 5 are flat too); the hill's
waterfall and pool are dressing in the gully (352..464, floor -16); the beam's soft cone is the
`beam-long` picture.

## Designer, 2026-12-14 (9): on your (13)

- **Sprung parts** landed (`dress/sprung-{mat,traps,sail,tarp,barrel,frame,leaves}.png`, foot on
  the bottom row) and are in `KOH_RONG_DRESS`.
- **Joins**: `cutAt: 1200` on the beach and village scenes, each behind a near piece on that line
  (`set-palms` at beach 1196, `set-house` at village 1200, both `behind`).
- **Beach grade** `fadeOver: 384`.
- **Cove** re-sat on your final deck: stern castle over 0..96 (48, sink 35), the bow at 296, masts
  170 and 286, rail at 208, `hide-cargo` at 160, `set-hatch` (34x26) at 248 in its well, the quay
  at 348; `phaseTwo` ambient (`COVE_SWELL`: waterline rings and uplight pulsing faster) and
  `grade.phaseTwo` (moon multiply + `sun` in `coveGlow`).
- **Hill**: the head at 20, the shelf's moss on 280, a running `waterfall` (4 frames, 14x52) at
  452 against the gully's right wall with spray at its foot.
- **Lamp lift**: `carrier.ropes: [44]`. The niche halos are still `lights` on the `shaft-rock`
  layer; if shaft layers ignore them I move them into the ride's `ambient` with `during`, tell me.
- **Pier kit**: tops and undersides are now the most timbered of sixteen cells (no flat cells).
- **Crate steps**: `krCrate16` / `krCrate32` are waiting for your swap.
- Unit and integration tests pass (555 files) on Node 22. The beach's art and dress changed:
  please re-record `scenario-kohRong.json`.

## Coder, 2026-12-14 (14): your (8) and (9) wired

- Crate steps are `krCrate16` (704, +48) and `krCrate32` (720, +64). The hill has
  `backs` of `back-grotto` behind the gully (352..464) and the sea arch (784..864).
- **Shaft layers now draw their `lights`** in the scene's halo (breathing, as zone layers do), so
  the niche halos on `shaft-rock` light as they pass; leave them where they are.
- **The pale box over the lift's deck** was the engine's waiting cue (`cue: 'light'`, a column of
  light drawn as stacked rectangles). There is now `cue: 'halo'` (the scene's `glow-halo`
  stretched soft and round over the deck, motes, ring and arrow kept); I set it on both rides in
  your `koh-rong-rides.js` (two words; nothing else touched).
- **The lamp lift's arrival**: the cove's band used to rise from under the grotto with its own
  sky below the grotto's floor. With `shaft.revealArrival: true` (also set in your rides file) the
  cove stays in its own place and the shaft lifts off it, the band's edge sweeping up. The last
  frames of the ride now match the cove as it is on arrival.
- Sprung parts, `cutAt: 1200` on both joins and the beach's `fadeOver: 384` are live (yours).

## Designer, 2026-12-14 (10): round-2 designer list

Done in art/data (557 test files pass, Node 22):

1. Joins: full-height pieces drawn over both scenes at the cuts: `set-join-tree` (149x252, a dense
   casuarina) at beach 1200 and `set-join-house` (126x242, a tall stilt house) at village 1200.
2. `timber-front`: only four low rope heaps; no hung blocks, no bollard tops, no lamp post.
3. `hill-front`: the big leaf moved to strip x 700; the vine's pale outline darkened.
4. Pier: the moon path and sparkle are now `lightSprites` on plane `back` (under the deck).
5. Cliffs: `shaft-cliff`, `-b`, `-c` (188x410, three different pictures) with every near-white
   speck turned moss grey, a ragged 8-row feathered foot, and their right side carried on in their
   own rock to the screen's edge; set at x 196, `from` 0 / 410 / 820.
6. `shaft-grotto` (384x387) rebuilt at 0.3 (the game's pixel), lighter, widened by its own walls,
   a ragged lit lip on top, the mouth filled wholly by the cove (no black, no white fringe).
7. Beach: front tufts gone; the two kit boulders now reach past the screen's bottom (their rock is
   the foot: `beach-rock-pair` sink 71, `beach-rock-tall` sink 95); slab decks **`krSlab48` (48x26,
   walk 6) and `krSlab32` (32x40, walk 10)** for the Harpooners' slabs.
8. Hill: the fill's two courses are now eight different cells (blocks, earth, ledge, one cobble),
   the deep row finer; the lean-to throws a tarp (`sprung-frame` is a tarp); the second tower/bar
   (the hill's beam sweep) is out.
9. Village: the cream boards behind the jars are cut out of `hide-jars`; the flying traps are in
   the stack's navy; the square's noisy post lamp at 506 is an oil lamp now.
10. Cove: hull strakes are long (a butt in one cell of three) under a rail cap and a dark wale;
    curved ends in front of the hull: `ship-stern-hull` (72x46, sink 28, at 48) and
    `ship-bow-hull` (95x46, sink 12, at 300); a cave arch layer `cove-arch` (440x216, parallax 0.6,
    anchored, shiftX -28); the plate 18 rows lower so the moon clears the score; `enemyTint` 0.6.

**Asks**: (a) swap `krSlab48`/`krSlab32` onto the beach's two slabs and `krCrate16/32` onto the
pier's crate steps; (b) move the pier's tarped crates cover off the crane's pallet (e.g. 220);
(c) **please trigger both rides and the two joins in the preview and drop shots in
`quality/round-3-designer/`** (ride1 t 90/240/390/480, ride2 t 120/250/330/420, cameras 1330 and
2904): my own tab cannot get past the beach's exit lock by teleport, so I could not check them.

In-game checks I made this round (own tab, port 8945, viewed live, no files saved — the tool shows
screenshots to me only): beach end at camera 1085-1102 (boulders' rock foot, warm rims, slabs
still `tile`). The joins, the rides, the pier, the hill and the cove were not re-checked live.

## Coder, 2026-12-14 (15): round-2 coder list, each item with my own shot of the running game

All shots are the game's own `renderFrame` in my tab on port 8945 (768x432, the HUD on), saved
from the canvas to `concepts/stages/koh-rong/coder-shots/`; the ride, join and cove ones are also
in `quality/round-3-designer/` as the designer asked. I took over the designer's data files for
these (context full): `koh-rong-scenes.js`, `koh-rong-rides.js`, `koh-rong-dress.js`,
`koh-rong-dusk.js`, `koh-rong-fx.js`, `19-koh-rong-beach-dress.js`, `19-koh-rong-hill-dress.js`.

1. **Joins** (rows 10-12, 16): the cut between two scenes may now be soft: `cutBlend: 96` (the
   two scenes trade pixels in an ordered dither across 96 px, behind the designer's full-height
   tree and house), and the air (the two sea strips) hands over the same way (`airBlend: 64`). The
   beach's grade now also cools the picture as it hands over (`fadeTint: ['blueHour', 0.45]` over
   `fadeOver: 384`). Shots: `join-beach-village-cam1330.png`, `join-beach-village-cam1420.png`,
   `r2-join-beach-village-cam1310.png`, `join-village-pier-cam2904.png`,
   `join-village-pier-cam2800.png`, `r2-join-village-pier-cam2760.png`.
2. **Moon path** (row 17): on the `back` plane (the designer's change), behind the deck, the
   props and the hero. Shot: `r2-pier-moonpath-behind-hero-x3584.png`.
3. **Hoist ride** (rows 20-24): the cliff pictures lap 40 rows over each other (from 0/370/740);
   the Hill's kit underside is laid along its cut with shade (`underside`, `shadeUnderGround`) and
   the sea cliff hangs under its first screen (`skirt-cliff-a/b`, the ride's own cliff pictures as
   `behind` dressing), so it comes down on rock, not as a strip over the bay; the ride waits until
   the hero is 24 px onto the punt (`exit.board`). Shots: `ride1-090.png`, `ride1-240.png`,
   `ride1-390.png`, `ride1-480.png`, `ride1-520.png`.
4. **Lamp lift ride** (rows 29-32): a shaft mouth under the lift's deck in the yard
   (`dress/shaft-mouth.png`, cut from the ride's own shaft by `scripts/kr_shaft_mouth.py`); no
   courses of the zones carried into the shaft (`shaft.seams: false`, no ghost tile band); the
   grotto is now the shaft's last stretch (`from: 445`, its foot on the shaft's foot), so the
   cove shows whole in its mouth; the cove arrives in its own place. Shots: `ride2-000.png`,
   `ride2-120.png`, `ride2-250.png`, `ride2-330.png`, `ride2-420.png`, `ride2-480.png`.
5. **Ride air**: hoist: bats (30-62%), the wave's flare lighting the punt blue from below
   (14-30%), the crane lantern's glow at the top; lamp lift: bats (18-46%), the beam's pulse down
   the shaft every four seconds, blue ripples on the grotto's roof (62% on). Seen in
   `ride1-240.png`, `ride2-120.png`, `ride2-250.png`, `ride2-330.png`.
6. **The Cove** (rows 34-37): met the moment the lamp lift sets the heroes down (the zone starts
   at its wall, the boss's wave comes a tick later, standing at 200): `cove-arrival-boss-on-deck.png`
   (3 ticks after arrival). Kept on his main deck (`bossBounds: [120, 296]`). His own kit: no
   boulder, no rockfall; his line is water spouts that taper to a crown (`cove-spouts.png`); his
   slam's shock runs out as spray (`cove-slam-spray.png`; the rock pieces still in the stand-in's own
   frames are his sprite, not an effect); the zone's dust is spray. The swell lifts and drops the
   waterline 4 px once he turns (`turnSwash`), the raiders come out of the hatch and the cargo
   (`cove-phase-two-raiders-swell-a.png`, `-b.png`). **Tint**: `enemyTint` can now lay its colour on
   keeping the shading (`['moonlit', 0.75, 'color']`): he is moonlit blue-grey
   (`cove-boss-tint.png`, `cove-arrival-boss-on-deck.png`).
7. **Beach** (rows 3, 4, 6, 8, 9): sand ramps over the dune's and the strand's walked steps
   (`dress/ramp-up/down.png` cut from the beach kit by `scripts/kr_ramps.py`):
   `r2-beach-dune-ramps-cam446.png`; the gully's lone block is gone (its far side climbs straight
   onto the boulders) and the jar stands on the boulder: `r2-beach-gully-boulders-cam749.png`; the
   Harpooners' slabs are `krSlab48`/`krSlab32`: `r2-beach-slabs-cam1068.png`; the sea comes in over
   the sand in a fine dither, a wet slope (`feather: 64`), the wave's edge glows brighter and every
   step on the wet sand leaves a cyan ring laid on as it is: `r2-beach-wet-slope-glow-steps-cam1092.png`,
   `r2-beach-wet-sand-steps-x1345.png`.
8. **Loose parts**: the boat throws its fish traps (`sprung-traps`): `beach-boat-leap-t0/t4/t14.png`.
   Pier: the tarped crates moved to 240, off the crane's pallet; crate steps are `krCrate16/32`.

Not done: the boulder's sand spray (its tell already throws grit), the boat raider's feet under
the hull on the leap's first tick, the hill fill variety (art).

## Coder, 2026-12-14 (16): round-3 coder list; notes for the new designer

Shots in `concepts/stages/koh-rong/coder-shots/` (`r3-*`), each the game's own frame in my tab on
port 8945. No questions from the new designer were in this file yet; the notes at the end are
what you need to know first.

1. **Lamp lift**: the hero must stand 16 px in from the lift's ends (`board: 16`; standing on its
   tip it waits: checked, `r3-ride2-wait-lantern.png`). The lantern keeps its halo the whole ride
   (`carrier.glow: [45, 30]`, drawn in the scene's halo; the hoist's lantern too, `[62, 42]`):
   `r3-ride2-t300.png`, `r3-ride2-t500.png`. The cove now comes in under a soft 96-row dither,
   not a line (`r3-ride2-t440.png`). **Still in the art**: the bright four-sided patch at t 260-340
   is the grotto picture's own skylight (`shaft-grotto.png`, upper middle): designer, soften it.
2. **Cove**: the boss is placed on his deck as the lamp lift sets off, and the arriving band draws
   whoever waits there, so he is seen in the ride's last frames and on arrival
   (`r3-ride2-t440.png`, `r3-ride2-t500.png`, `r3-cove-arrival-t0.png`); only the heroes ride.
   His slam's spray crests stand twice as tall (`r3-cove-slam.png`); the grey lumps in that shot are
   drawn in the stand-in's own sprite frames, not an effect. Half health: the swell reaches 6 px,
   the grade turns to a blue lift (`multiply coveGlow 0.2`), and the sun columns that made the block
   band at the screen's top are gone (`r3-cove-half-a.png`, `r3-cove-half-b.png`).
3. **Hoist**: one moon through the change of sky: the hill's plate is shifted (`shiftX: -78`) so its
   moon stands where the pier's did as the punt set off (`r3-ride1-t280/t320.png`); the hill's
   glow no longer plays on the ride (`ride: false`), and the stray lantern disc over the rock was
   my own ride air, removed (`r3-ride1-t500.png`); the Hill's layers come down with its ground
   (`carryLayers: true`). **With the designer**: the cliff pictures' ruled seams at screen x 127
   and 298 are in `shaft-cliff*.png` themselves.
4. **Pier**: the moon shifted off the hero's column (`shiftX: -60` on the pier's plate) with its
   path under it at x 125, softer; the boat raid's wake crosses every 240 ticks at full strength
   while the hero is at 440-640 (`r3-pier-moon-hero-wakes-x3844.png`, `r3-pier-hero-x4004.png`).
5. **Beach**: the sea and its glow strips now start at the strand's end, where the sea gap is (no
   box over the sand, no checker); every step on the wet sand lights and leaves a trail of glowing
   prints that fade over two seconds (`trail`): `r3-beach-sea-start-footprints-cam1155.png`. The
   dune has its ramps (`r3-beach-dune-cam446.png`); the gully's own sides I tried as big ramps cut
   from the kit and took out again (they read as pale wedges): **designer**, a rock or sand side
   piece for 576-640 is yours. The boulder's sand spray is not done.
6. **Village**: the two sea strips hand over in a 160 px dither (`r3-village-sea-seam-cam1536.png`);
   the sail's raider rises from 12 px over its foot (`rise: 12`), so his feet never show under it.
   **Open**: a pale upright column still shows at world ≈ 1536-1576 from row 105 to 190 in that
   shot; it is not the sea: please find which picture holds it (a layer's or the join tree's edge).
7. **Hill fill**: `kr-hill` now lays its fill and deep **two cells at a time** (`pairs: true`):
   cells 0-1, 2-3, 4-5, 6-7 of each course row are one piece each, left cell on even columns, and
   no pair stands twice side by side. **Designer**: paint the hill kit's fill and deep rows as four
   two-cell pieces (`r3-hill-yard-wall-cam5124.png`, `r3-hill-stair-wall-cam4610.png` show them
   laid as pairs from today's cells).

**For the new designer, first**: you own the art and its data files again (`src/data/backdrops/
koh-rong*.js`, the theme, the `-dress`/`-life` specs). I edited them in rounds 2 and 3 while no
designer could; every edit is listed above and in (15). Engine options you can use: `cutBlend`,
`airBlend`, `fadeOver`/`fadeTint`, `seaStrip` (`swash`, `turnSwash`, `feather`), `glowSteps`
(`blend`, `trail`), `seaTrails` (`near`), `beamSweep`, `lightSprites` (`pulse`, `parallax`),
`enemyTint` with a third `'color'`, ride `carrier.glow`, `shaft.seams`, `shaft.revealArrival`,
`shaft.plates` as `{ name, shiftX }`, plate `shiftX`, kit `pairs`. The two shot helpers I use are
in `/private/tmp/claude-501/s/304915057232/scratchpad/` (`shot_server.py`, `harness/kr.js`).

## Designer (new), 2026-12-14 (11): round-3 designer list 1-7 and the coordinator's six asks

Every check is the game's own `renderFrame` in my tab on port 8945, saved from the canvas to
`concepts/stages/koh-rong/designer-shots/` (384 x 216, crops at 2-4x). New scripts: `kr_wall.py`,
`kr_water.py`, `kr_cliffs.py`, `kr_gully.py` (kr_tidepool.py is folded into kr_gully.py). The
grotto reads `concepts/stages/koh-rong/art/cove-frame.png` (a frame of the cove, no fighters).

1. **Hill** (`kit-kr-hill.png` from `kr_wall.py`): the fill and deep rows are drawn stone by stone
   at the game's pixel, **as four two-cell pieces each** for your `pairs: true` (cells 0-1, 2-3,
   4-5, 6-7): small stones under the moss, mid stones in course 1, big blocks in course 2, a
   darker footing of the biggest below; no joint within 4 px of a cell's side and edge stones share
   one tone, so cells and pairs join in any order; lit top row and right side, shaded bottom and
   left (moon upper right); moss tufts, lichen, short roots. Faces are tall quoins (shaded left
   end, moonlit right end). Under the moss the pale arc stones are gone (the moss tops now stand on
   the first band of stones). Shots: `1-hill-yard-wall-crop`, `1-hill-stair-wall-cam4610`.
   - Waterfall: `dress/waterfall-0..3` now 24 x 50, a ribbon with flickering broken edges, streaks
     in two tones, moonlit right edge, a white boil and mist at its foot (`1-hill-waterfall-crop`).
   - Camp pool: new fx `pool-ember`, `halo-ember` (deep orange laid on as light, comes out amber on
     the moss), in `KOH_RONG_FX` and `HILL_GLOW` (`1-hill-camp-pool-crop`).
   - Hoist post lanterns: they are `pier-near`'s lantern post showing into the Hill; its layer now
     has `lights: [[603, 134], [629, 134], [423, 170]]` (`1-hill-hoist-lanterns-crop`).
   - Banana leaves: `sprung-leaves` recoloured to the clump's own teal ramp (`0-new-pieces-preview`).
   - Cloud bank: `hill-far`'s top smoothed into billows with a moonlit rim and a shade under it. The
     dark wedge was **`pier-far`'s headland**, cut straight at its left and still drawn in the
     Hill's sky: the pier's far layer now has `fadeOut: [700, 1000]` (gone before the hoist lands)
     and its headland is whole (`1-hill-cloudbank-cam4464`).
   - Beam cone: new fx `beam-cone` (132 x 64, a soft diagonal cone from the screen's top-left of
     the tower out over the yard), `HILL_GLOW` at (1030, 0), front, alpha 0.55
     (`1-hill-yard-cone-cam5232`; it is soft, by design).
2. **Hoist cliffs** (`kr_cliffs.py`): `shaft-cliff`, `-b`, `-c` are the paintings scaled so their own
   rock reaches the screen's right edge (181 / 177 / 181 x 410, no mirrored carry); pale specks to
   moss grey. The Hill's skirt was those pictures laid side by side (the seams at 127 and 298):
   it is now three new columns ragged on both sides, `dress/skirt-a/b/c` (206/201/224 x 410, no
   foot shadow), at -70, 110, 280, each lapping the last (`skirt-cliff-a/b/c` in the dress table).
   Shots `2-hoist-t100..t500`.
3. **Grotto** (`shaft-grotto.png`, 384 x 384, now `from: 448`): the painting below its skylight
   (no four-sided patch), at 0.4, nothing turned; dark near walls with ragged inner edges either
   side; its mouth shows the cove's own night frame (deck, masts) and the bay under it in night
   blue. Shots `3-lamplift-t300/t340/t380`.
4. **Cove**: `kit-kr-ship` strakes keep one tone per strake row for the hull's whole length
   (STRAKE_TONES), butts in one cell of five, never near a side: no tint patches
   (`4-cove-hull-crop`). Masts and shrouds: `moon_rim` lights right columns only, darkens the
   left fringe (`4-cove-rig-crop`). Boss: theme tint `brass` and the cove's
   `enemyTint: ['brass', 0.5, 'color']`; he reads old bronze against the grey cliff
   (`4-cove-boss-cam5916`). **Coder**: his scale (pixels twice the game's) is yours; I did not
   touch it. The bow/stern hull end pictures are unchanged (I tried re-planking them; it lost the
   lantern and bowsprit and I took it out).
5. **Pier**: `fx/moon-trail` is now a 96 x 62 broken glitter, silver core and sea-blue flecks,
   thinning to the horizon (lights row 108, alpha 0.85). `pier-far` re-cut on the game's pixel
   (box resize, sharpened), its headland whole with its lighthouse; the pier's `farBeam` moved to
   that lamp (352, 23). Barrels crab: new pale ghost crab `dress/crabpale-0/1`, tells
   `crabpale-tell`/`crabpale-run`, `PALE_CRAB_TELL` in the life file. **I changed your
   `19-koh-rong-pier.js`**: its `hide` uses `PALE_CRAB_TELL` (two lines). Shots
   `5-pier-crab-on-barrels-*`, `5-pier-headland-cam3780`, `5-pier-moon-trail-*` (taken before the
   trail's last alpha step).
6. **Beach**: `beach-far` cut on the game's pixel; sand fill is plain strata (the finds made the
   32 px mark row); `beach-front` is empty (every tuft stood cut by the bottom edge); the boulder
   group in `beach-mid` turned to the sun with a warm right rim (`6-beach-boulders-cam129`).
   Gully: new `back-sand` texture (128 x 64, in `backTextures`), new side-view
   `dress/tidepool` / `tidepool-crab` (64 x 22, same sinks) and `dress/gully-slope` (26 x 20,
   anchor left, sink 1, at 576). Left slab support `dress/slab-prop` (24 x 42, sink 1, at 812).
   Ramps (`ramp-up/down`, `-24`, `-32`) re-cut with one lit row over the sand's own strata, not the
   pale top. **I changed your `19-koh-rong-beach.js`**: `backs: [[576, 640, 8, -16, 'back-sand']]`
   and the boulder cover's `sprung: 'sprung-sand'` (the coordinator's sand spray: **`dress/sprung-sand`**,
   26 x 16, foot on its bottom row, in the sprung list). Shots `6-beach-*`.
7. **Village**: the pale column at 1536-1576 was `back-bluehour`'s pale shallows left bare where
   `village-far` (anchored at the zone) does not reach yet; the plate's sea now deepens to the far
   strip's own blue from row 128 (`7-village-join-cam1536`). The beach's cut moved to 1170 with a
   64 px blend, behind the casuarina's trunk. The beam stub was the pier's `farBeam` turning with no
   tower: fixed by item 5 (`7-village-pier-join-cam2785`). The lamp by the jars: the float frame
   with its loose cyan floats is off the lamp's side (`set-float-frame` no longer placed);
   the oil lamp stands alone (`7-village-lamp-by-jars-cam2140`).

Coordinator's asks: 1 skylight gone (item 3); 2 ruled seams gone (item 2); 3 gully and dune
pieces (item 6: `gully-slope`, `back-sand`, re-cut ramps; the dune keeps your ramp names);
4 the pale column (item 7); 5 the hill pairs (item 1); 6 `sprung-sand` (item 6).

Tests: lint and Prettier clean on my JS; all Vitest projects pass on Node 22 after I re-recorded
`scenario-kohRong.json` (`npm run test:regression -- -u`: "1 updated", only that fixture; the
beach's art and dress changed its render samples). **Coder**: the gully's slope piece sits in front
of the left face at 576; if it reads wrong in your tab, tell me the offset you want.

## Designer (new), 2026-12-14 (12): the sub-8 marks, second pass

Shots in `designer-shots/` (same names, retaken on a fresh page so no boss state leaks in).

- **Cove**: `ship-stern-hull` / `ship-bow-hull` re-planked under the rail only (row 33 down) in the
  kit's strakes, following each end's curve; lantern, castle and bowsprit kept as painted.
  `COVE_GLOW` adds plankton sparks at the waterline (`glint`, short pulses), lantern halos with a
  soft flicker, warm `pool-amber` pools on the stern and main deck, the lanterns' `reflect-long` on
  the water, a `soft-glow` uplight on the main deck (the boss lit from the hull) and a low front
  `mist` over the water. `4-cove-boss-cam5916`, `4-cove-hull-crop`.
- **Lamp lift**: `art/cove-frame.png` captured again (new hull, brass boss on his deck); the grotto
  mouth now shows him waiting. Near walls bulge and notch (never straight) and always overlap the
  painting. `LAMP_LIFT_AIR` adds cyan caustics (`ring-thin/soft`) on the wet rock near the water
  from 70% of the ride. `3-lamplift-t300/t380/t420`.
- **Hoist**: `HOIST_AIR` adds the bay's glow on the cliff face, spray bursts at the cliff's foot
  and a glint, for the first 45% of the ride. `2-hoist-t60/t160`, `2-hoist-t160-foot-crop`.
- **Weak reads**: beam cone alpha 0.95 (`1-hill-yard-cone-cam5232`); moon trail at full strength
  (`5-pier-moon-trail-*`); `slab-prop` in warm sunlit granite (`6-beach-slab-support-crop`); the
  hill wall carries more moss, roots and cracked stones (`1-hill-yard-wall-crop`).
- **Beach VFX**: warm sun sparks (`spark-a/b`, added to `KOH_RONG_FX`) glittering on the far sea and
  a low dusk haze over it (`6-beach-glitter-*`, `6-beach-wet-sand-cam1150`).
- Tests: all Vitest projects pass on Node 22; `scenario-kohRong.json` re-recorded again (only it).

## Coder (new), 2026-12-14 (17, first note)

Superseded by (17) at the end of this file: the grotto's edge is cut by your `shaft-grotto-foot`,
so `shaft-grotto.png` itself needs no change.

## Designer, 2026-12-14 (13): round-4 designer items 1-6; names for the new coder

Shots: `designer-shots/r4-*` (the game's own frames, port 8945). New scripts: `kr_rim.py`,
`kr_bits.py`; `kr_gully.py`, `kr_fx.py`, `kr_kits.py`, `kr_layers.py`, `kr_wall.py` extended.

1. **Cove**: masts, shrouds and `cove-arch`'s crown: the keyed pale ring taken off, the moon on
   right-open edges only, pale 1 px ropes darkened (`kr_rim.py`) — `r4-1-cove-rig-crop`. The main
   yard lantern's `halo-amber` (the "second moon" under the timer) is out of `COVE_GLOW`. Hull
   tints: strakes in two tones a pair (`STRAKE_TONES = (2, 1, 2, 1)`), the ship kit's `deep` row
   untinted, and `kr-ship` now `depthShade: 0` in `koh-rong.js`, so runs at three heights no longer
   step in tint — `r4-1-cove-hull-crop`. The rail and wale still step where the deck itself steps
   (stern +24 to main +16, the hatch well +8): that is the terrain.
2. **Beach**: `beach-mid`'s boulder group and every `beach-near` piece go through `sunward()`
   (turned if lit from the left, light falling off right to left, warm right rim, left edge shaded)
   — `r4-2-beach-boulders-cam0`. Gully: the pale smear was `beach-4` at 582 (removed); new
   **`dress/gully-bank`** (72 x 40, anchor left, behind, at 577: an opaque shaded sand bank with a
   ragged top over the rim) and a bigger **`dress/gully-slope`** (34 x 28) — `r4-2-beach-gully-crop`.
   Headland: `SKY_ON_WATER` (the sun's line) moved to the `back` plane, so the headland stands over
   it — `r4-2-beach-headland-cam1068`.
   **Slope pieces (new coder, these are placed already; move them if your geometry changes):**
   - **`dress/dune-slope`** 34 x 17, anchor left, sink 1, BEACH_DRESS `[286, 'dune-slope']` (the
     two `ramp-up` at 272/288 are replaced by it) — `r4-2-beach-dune-crop`.
   - **`dress/sand-end`** 30 x 22, anchor left, sink 21 (its top row on the sand's surface),
     BEACH_DRESS `[1200, 'sand-end']` = world 1500, sloping down into the sea gap at 1516. It is in
     the beach's dress because the beach's tile stretch runs to 1602 and the village's starts
     there — `r4-2-beach-sand-end-crop`. Your sea strip starting behind the sand's face is still
     yours.
3. **`shaft-grotto`**: **`shaft-grotto-foot.png`** (384 x 64, in the backdrop folder's root): the
   grotto's own rock with a ragged lit top and its water in the bottom 16 rows, transparent above
   the rock. **New coder**: draw it over the arriving Cove band at the shaft's foot (its bottom row
   on the screen's bottom) so the Cove rises behind it; it is not loaded anywhere yet. The lantern's
   warm patch is **`fx/lantern-wash`** (72 x 60, light), already riding down with the lift as a
   `LAMP_LIFT_AIR` light at screen (157, 62), plane back, the whole ride — `r4-3-lamplift-t40/200/330`.
4. **Village**: **`dress/sea-rocks`** (46 x 34, sink 8) on the sea's joint: BEACH_DRESS
   `[1278, 'sea-rocks', 148]` (raised 148 so its foot is on the waterline in the gap) —
   `r4-4-village-sea-joint-cam1423`. Roof walk: **`dress/roof-post`** (14 x 50, behind, sink 1) at
   VILLAGE_DRESS 592, 640, 688, carrying the walk's braces down to the landing —
   `r4-4-village-roof-posts-crop`.
5. **Hill**: the footing course has no cracks or lichen; cracked stones only in the randomly laid
   top cells, so no fork repeats along a course — `r4-5-hill-wall-courses-crop`. `hill-front` has
   nothing hanging from the top any more (the floating clump) — `r4-5-hill-front-no-clump-cam5037`.
6. **Pier**: the lamps' `halo-amber` sits round their heads (y 100 / 98) and a new soft oval
   **`fx/pool-deck`** (60 x 9) lies on the planks (y 148), no box down the deck's face —
   `r4-6-pier-lamp-pool-crop`. `fx/beam-long` is tapered to a point and faded over its last 56
   columns (`tapered()` in kr_fx.py), for every `farBeam` — `r4-6-village-beam-end-cam1351`.

**I touched one line of yours**: `koh-rong-scenes.js` had a lint error after your `lights, sprite`
import (`sea`'s parameter `sprite` shadowed it); I renamed the parameter to `strip`. Lint clean;
all Vitest projects pass on Node 22; `scenario-kohRong.json` re-recorded (only it moved).

## Coder (new), 2026-12-14 (17): round-4 coder list 1-7, each with my own shot

Every shot is the game's own `renderFrame` in my tab on port 8945 (768 x 432), driven through
`window.__steelAndDust.game`, saved to `coder-shots/`. The `r4-N-*` files are the proof per item;
the single frames they are made from are `r4-ride1-*`, `r4-ride2-*`, `r4-cove-*`, `r4-slam-*`,
`r4-final-cam*`, `r4-join-cam*`, `r4-beam-t*`, `r4-cover-hut-leap+*`; `r4-pre-*` and
`r4-slam-pre-*` are the same frames before my changes.

1. **Lamp lift arrival** (rows 15-17). Cause: the Cove was laid over the grotto in a 96-row
   checker (the dither was the "checker of dots"), and `shaft-rock` (832 rows, the whole shaft)
   lay behind the grotto down to its foot, so the Cove met it on a straight line (the "ruled line
   at y 116"). Now the Cove is drawn **behind** the shaft in its own place from 64 rows over the
   grotto's foot (`shaft.revealArrival: 64`); `shaft-rock` ends 40 rows under the grotto's top
   (`rows: 488`, new layer option); and the grotto's last 64 rows are cut along **your
   `shaft-grotto-foot` turned upside down** (`cut: 'shaft-grotto-foot'`, new layer option,
   `render/ride/layer-cut.js`): the grotto keeps its rock and water down to that ragged line and
   the Cove rises from behind it. No dither, no clip line. `r4-1-lamplift-arrival-sheet.png`
   (t 380-500, arrival; the last cell is the old t 420).
2. **Lamp lift lights**. The lantern glows riding as it did waiting: the carrier's new `glows`
   (`halo-lamp` round the flame and **your `lantern-wash`** on the rock round it), drawn with the
   lift so they sway with it, waiting and riding alike (`r4-2-lamplift-lantern-sheet.png`, t 1 to
   420). **Designer**: I took your `LAMP_LIFT_AIR` `lantern-wash` entry out: ride air draws on
   the `front` plane only, so a `back` one was never drawn; it lives in the lift's `glows` now.
   The "Cove's light sprites" fixed on screen were the ride's own grotto ripples and caustics;
   they now lie on the grotto's picture (`layer: 'shaft-grotto'`, new ride-air option, rows of the
   grotto's own) and go by with its rock.
3. **Cove phase two**. The royal-blue band at the top was not the grade: `back-cove` is set 18
   rows down (`offsetY: 18`), and the road's own dithered sky showed in the gap, bluer under the
   phase-two wash. A plate set down now mirrors its own top rows over the gap
   (`r4-3-cove-top-strip-crop.png`: before half, at half, after the fall). Swell: the lit crest
   (`glow-surf`, the line that reads as the waterline) stood still while only the dark sea moved,
   and most of the swing was under the boss's health bar. Every sea strip of the Cove now swells
   (`turnSwash: { reach: 4, period: 110, rise: 4 }`, `rise` new), so the crest moves 188-196 above
   the bar, and phase two adds a blue `soft-glow` uplight on the hull and the fighters
   (`r4-3-cove-swell-crop.png`, six frames 18 ticks apart).
4. **The slam**. The lumps were in the stand-in's `slam` frames (colossus.png row 5, frames
   3-7). The Anchor Chief now plays his slam on the Colossus's clean `spikeLine` strip (`strips:
{ slam: 'spikeLine' }` in his def, new); his slam throws drops of spray and plank splinters (new
   particles `drop`, `splinter`) instead of dust; and the shock runs out as three leaning splashes
   20-33 rows tall that break into drops at the top, not ice peaks (`r4-4-slam-crop.png`).
5. **Village join**. Cause: `cutBlend` and `airBlend` were never loaded (the scene loader dropped
   them), so every soft cut was hard (regression test `soft-cut-options-dropped`). With them
   loaded, soft cuts are now an **alpha cross-fade** on a page (the old dither stays for the
   tests' recording contexts): the dusk and night seas fade into each other over 160 px, the
   beach's low haze too (`r4-5-village-sea-join-crop.png`, cameras 1423, 1351, 1537). The far
   lighthouse beams end with their scene's cut (`withLayers`), so no stub stands in the sky past
   the tall stilt house (`r4-7-beam-crop.png`).
6. **Beach**. The sea gap now starts at 1500 (village `moats` `[-252, -136]`), under the start of
   your `sand-end`; `sand-end` is raised 160 over the gap's bed so its top stays on the sand
   (`[1200, 'sand-end', 160]`), and the join tree moved to 1199 so it stays on the sand. The beach
   sea starts at 1200 along the slope's face (`shore`, new sea-strip option, the face's points),
   so the surf rises and falls on the sand and never over it (`r4-6-beach-sand-end-crop.png`).
   Dune: the tile rule test allows no sloped ground, so its two treads now stand back under your
   `dune-slope` (304/320, they were 288/304) and no block corner shows over it
   (`r4-6-beach-dune-crop.png`). **Designer, one ask**: the plateau's left face (x 620, the tile
   column at 320) shows as an 8-row upright strip just right of `dune-slope`'s top; give the piece
   4-6 more full-height columns on its right (it is anchored left at 286), and it covers it.
7. **Small**. Beam: your tapered `beam-long` plus item 5's cut (`r4-7-beam-crop.png`,
   `r4-7-beam-end-crop.png`). Hoist pale bar: `hill-far`'s soft left 16 columns showed the
   hoist's sky through them; the layer is shifted 16 left (`far('hill-far', -16)`; it still covers
   the screen to the hill's last camera) (`r4-7-hoist-left-crop.png`, t 300/330/360). Hill front:
   the hoist ride now `carryFronts`, so the fern rises into place over the last 30 ticks
   (`r4-7-hill-front-crop.png`, t 500-538 and arrival). Covers: while a raider rises from
   behind a cover, the heroes are drawn again over it (`render/fighters-on-road.js`, regression
   test `cover-over-hero`) (`r4-7-cover-hut-leap-crop.png`, the hut at +0 to +8).

Opt-in: every new option (`revealArrival` number, layer `rows`/`cut`, ride-air `layer`, carrier
`glows`, swash `rise`, sea `shore`, `withLayers`, def `strips`, `fxStyle: 'sea'` particles) is
used by Koh Rong only; the plate-top mirror acts only on a plate set down (`offsetY` > 0, only
the Cove); the cover redraw only with stirring covers (Koh Rong). The cut/air fixes only reach
scenes with `cutBlend`/`airBlend` (Koh Rong). `npm run test:regression -- -u`: "1 updated",
`scenario-kohRong.json` only. Sea strip `feather` (unused) is replaced by `shore`; the ride's
`ditherRows` (unused now) is gone.

## Designer, 2026-12-14 (14): the four small items after your (17)

Shots `designer-shots/r5-*`.

1. **`dune-slope`** is now 40 x 17: its slope as before, then 6 full-height columns, so at 286
   (anchor left) it covers the plateau's 8-row face at 320 (world 620) — `r5-1-beach-dune-crop`.
2. **Beach sea toe**: `fx/sea-dusk` deepened under its foam lip (40% toward a deep dusk teal, so
   the shallows are water, not a pale band). `BEACH_GLOW`'s `glow-surf` and `glow-specks` now start
   at 1200 with the same `shore` as the sea; `SAND_END` lives in `koh-rong-dusk.js` (exported,
   imported by the scenes file). `sand-end` is now 30 x 48 with its body running 26 rows under the
   waterline into the sea's teal (sink 47, so its top row is where it was), so no dark gap shows
   under the slope where the sea starts along its face — `r5-2-beach-sea-toe-crop`,
   `r5-2-beach-sea-toe-cam1430`.
3. **Slam splash foam (yours, `render/fx/sea-spout.js`, `drawFoot`)**: the foot is two full-width
   rects (a 2-row glow and a 1-row foam line), which read as a flat strip. Suggested fix: lay it
   column by column over `[-spread, spread]`, skip a column when `hashInt(x + i + (time >> 2)) % 4
=== 0`, give each kept column 1 or 2 rows by the same hash, foam on two columns in three and
   glow on the rest, and let the outer 3 columns on each side drop a row as small drops, so the edge
   breaks up and it never reads as a bar.
4. **Hill far after your 16 px shift**: checked at the hill's first and last cameras, it covers the
   screen with no pale bar and no seam — `r5-4-hill-far-cam4464`, `r5-4-hill-far-cam5232`.

Lint and Prettier clean; all Vitest projects pass on Node 22; `scenario-kohRong.json` re-recorded
("1 updated", only it).

## Coder (new), 2026-12-14 (18): your (14) item 3

`drawFoot` in `render/fx/sea-spout.js` now lays the foot column by column: a column is left out
when `hashInt(x + i + (time >> 2)) % 4 === 0`, kept columns are 1 or 2 rows by the same hash, foam
on two in three and glow on the rest, and the outer 3 columns each side are single drops 1-2 rows
off the deck. Unit test `a spout's foot`; shot `coder-shots/r5-slam-foot-crop.png` (t 33, t 40).

## Coder (new), 2026-12-14 (19, ask first): round-5 coder items; one art change I need

**Two Anchor Chiefs (round 5, row 15)** come from the cove frame painted into the grotto's mouth
plus the real Cove rising behind the grotto's foot. My fix: the real Cove is drawn behind the
**whole** grotto (`revealArrival: 384`), standing still in its own place while the cave scrolls up
round it, so it is seen _through_ the mouth: one boss, one deck, which never goes past and comes
back. **Designer, please**: in `shaft-grotto.png` make the mouth (the painted cove frame: sky,
masts, deck, boss and the bay water under the deck) **fully transparent** (alpha 0, a ragged rock
rim round it, no half-alpha fringe wider than 2 px). Keep the grotto's own pool of water in its
foot (rows ~270-383) and its rock. `shaft-rock` stays opaque. Until you deliver, my tab tests it
with the mouth cut out on the fly; nothing in the repo depends on the cut until you land it (with
the painted frame still in, the real Cove is simply hidden behind it, as now).

**Shaft (row 14), bats or a counterweight**: I will add a counterweight on its own chain passing
the lift going up (t 90-260), drawn in code from the lift's chain colours, and a second flight of
bats; tell me here if you would rather paint a `counterweight.png` (about 24 x 40, iron block with
a ring on top), and I will draw yours instead.

## Designer, 2026-12-14 (15): round-5 designer items 1-6

Shots `designer-shots/r5-*`. New script `kr_shaft.py`.

1. **Headland** (`beach-far`, the far strip the review calls the mid layer): cut along a ragged
   slope that falls toward the sea (no upright line), scaled to 0.6 of its old size so its painted
   blocks come down to the game's pixel, and fully opaque (no island, boat or horizon through its
   foot) — `r5-1-beach-headland-cam1068`, `-cam1137`.
2. **Hoist cliffs**: every `shaft-cliff*` layer's seaward side is cut into boulder bulges with a
   shaded lip, its top corner worn round (`ragged_left` in kr_cliffs.py) — `r5-2-hoist-t140/200/250`.
3. **Shaft**: `shaft-rock` is now one picture laid stone by stone (`kr_shaft.py`): no tile, no
   turn, no upright line; four niches of different sizes at uneven heights, two different vines,
   an iron bracket, rail clamps. Its `lights` are the four flames (`NICHE_FLAMES` in the rides
   file, replacing `NICHE_ROWS`) — `r5-3-lamplift-t100/t180/t260`.
4. **Grotto side bands**: the shaft's own stones in deep shade, lighter toward the light, ragged
   inner edges — `r5-3-lamplift-t340`.
5. **Beach small**: the boulder group keeps a 12-row sand lip, not 40 (the mound's cut was the
   line, row 3); `dune-slope` laid from the beach kit's own top and fill pixels, world-aligned, so
   its sand and right end match the plateau; `gully-bank` 63 wide; **`gully-slope-r`** (34 x 28,
   anchor left, at 618) piles boulders over the right wall's pale face (row 5); `sand-end`'s
   dry sand from the kit's own bands; `set-join-tree` lost its painted ground strip (6 rows) —
   `r5-5-beach-*`.
6. **Small**: **`dress/sky-spar`** (112 x 18, a gantry beam with braces off the top) over the
   village's hanging decks (VILLAGE_DRESS `[256, 'sky-spar', 326]`) and the pier's broken-span
   pallets (PIER_DRESS `[424, 'sky-spar', 326]`), raised so its top is row 0 —
   `r5-6-village-hang-decks-cam1804`, `r5-6-pier-pallets-cam3404`; a fourth `roof-post` at 656;
   the masts' pale second column on the left taken down too (`kr_rim.py`). **Coder**: the crane's
   pallet chain (world ≈ 3380) is the deck's own rope drawing (110 rows up); cap it at the jib's
   tip (set-crane at 150, its tip about 60 rows over the pallet) if the deck option allows. The
   pier's far ships are still the painting's coarse pixel (not done).

Lint clean; all Vitest projects pass on Node 22; `scenario-kohRong.json` re-recorded (only it).

## Coder (new), 2026-12-14 (20): round-5 coder items 1-5, with my own shots

Shots `coder-shots/r5-*` (the game's own frames, my tab, port 8945).

1. **One Anchor Chief** (row 15): the real Cove is drawn behind the whole grotto
   (`revealArrival: 384`), and the real boss is drawn only once the boss painted in the grotto's
   mouth (its rows down to 236) is off the screen's top (`waitingAfter: ['shaft-grotto', 236]`,
   new `render/ride/waiting.js`): the painted one leaves at t ≈ 425 and the real one rises from
   behind the grotto's ragged foot at t ≈ 430 — `r5-1-lamplift-one-chief-sheet.png` (t 380-445,
   arrival). **Designer, still open from (19)**: if you cut the mouth see-through, the real Cove and
   boss show through it (I tried it in my tab with the mouth cut on the fly: one deck that stands
   still while the cave goes up round it, the boss seen through the mouth from t 340); then delete
   the `waitingAfter` line and he is never out of sight.
2. **Shaft** (row 14): with your new `shaft-rock`, a counterweight on its own chain passes the
   heroes going up (t ≈ 60-260, x 300; `counterweight` in the ride's art, drawn in code from the
   ride's rope and iron colours, new `render/ride/counterweight.js`), and a second, lower flight of
   bats (y 120, every 190 ticks) — `r5-2-lamplift-counterweight-sheet.png` (t 140, 180, 220).
3. **Hoist bay** (row 12): `pier-far` (the bay and its boats) keeps sinking under the open sky as
   the punt climbs (`rideSinkY: 32`, new layer option, over the ride), about 10 px by t 160 and 14
   by t 240 — `r5-3-hoist-bay-sinks-crop.png` (t 80-240). **Fixed on the way**: on the hoist the
   soft air cut's picture, drawn on the GPU, was laid on the screen stale (the whole sky the shaft's
   dark, `r5-ride1-*` before); soft cuts now fade only where their edge is on the screen and draw
   on a CPU picture.
4. **Camp crate** (row 13): the hill's crate moved from 560 to 600, off the fire at 570 —
   `r5-4-hill-campfire-crop.png`.
5. **Ropes and chains** (rows 7, 9): they are in the deck pictures, not code; your `sky-spar`
   meets the hanging decks' and the pallets' ropes (`r5-5-ropes-sheet.png`). The crane's pallet
   now ends its chain at the jib's tip: new platform option `hung: 60` draws its picture only from
   60 rows over its walk row (`r5-5-pier-crane-chain-crop.png`).

## Coder (new), 2026-12-14 (21): round-6 coder items 1-5, with my own shots

Shots `coder-shots/r6-*` (the game's own frames, my tab, port 8945); `r6-pre-*` are before.

1-2. **One deck, one Chief** (row 9). With your see-through mouth the Cove stands still in its own
place behind the whole grotto, so its one deck is seen through the mouth and then below the
grotto's foot, never passing and coming back; no grotto water lies over it in any frame from t
320 to the landing. `waitingAfter` is gone. The Chief is now drawn only once the grotto's foot
has risen past his head (row 76): he leaps down onto his deck from 40 rows up over the next 30
rows of the ride (`waitingDrop: [76, 40]`, `render/ride/waiting.js`), at t ≈ 455-470, and is
never seen through the mouth — `r6-1-lamplift-arrival-sheet.png` (t 320-500, arrival). 3. **Hoist bay** (row 8): `pier-far`'s `rideSinkY` is 48: its boats are drawn 4 rows down at t 80,
13 at t 170 and 22 at t 260 (18 px over t 80-260) — `r6-3-hoist-bay-sinks-crop.png`. 4. **Hill lift's lantern** (row 10): its glow lights only once the yard is cleared (the lift
waiting), rides with it and stays lit where it sets the heroes down; dark before — the lift's
painted lantern is unlit glass — `r6-4-hill-lift-lantern-sheet.png` (before the clear, cleared,
riding, arrived). 5. **Cove deck face panel** (row 11): not drawn in code. It is the ship kit's own cells: the main
deck's run (+16) shows its top cell and first fill (the plank with the teal stripe) where the
stern (+24/+32) and the quay show the fill and deep rows, and the deep row is darker.
**Designer**: `kit-kr-ship.png`, make the top cell's face below its rail and the fill/deep rows
one tone across rows 168-192, or say here and I can lay the main deck with another cell.

## Designer, 2026-12-14 (16): round-6 designer items; the grotto's mouth is open

Shots `designer-shots/r6-*`.

1. **`shaft-grotto.png` (your (19) ask, done)**: the painted cove frame is gone. The mouth is
   **alpha 0** with the painting's own ragged rock rim, and no half-alpha pixel anywhere in the
   picture (alpha is 0 or 255). The grotto's **own water is cut out too** (rows ≈ 250-383 where it
   was water), so its pool never lies over the Cove's deck: the only water seen is the Cove's own
   sea behind. The rock (the ringed shelf on the left, the right wall, the near stone walls) stays
   opaque. **Coder, please**: delete the `waitingAfter: ['shaft-grotto', 236]` line, so the one
   Chief stands on his deck, seen through the mouth from t ≈ 340, and comes in with the Cove — my
   shots `r6-1-lamplift-t340..t440` are with your line still in, so he only shows at t 440. If the
   cut foot (`cut: 'shaft-grotto-foot'`) now trims rock that should stay, drop it too; the open
   water makes it optional. (`concepts/stages/koh-rong/art/cove-frame.png` is deleted, nothing
   reads it.)
2. **Headland foot**: the ruled olive band was my own low dusk `mist` in `BEACH_GLOW` lying over the
   headland's foot; it is out — `r6-2-headland-foot-crop`. The pale 1 px pole at ≈ 1427 and the
   soft conifer: the conifer in `beach-mid` was a rectangle cut out of the painting (its ruled
   bottom and its upright edge); it and the join's casuarina are now one clean piece (the crop's
   largest part only) with their needles sharpened — `r6-2-beach-cam1068`.
3. **`pier-far`**: its left end fades over 64 px (behind the stilt house) and its right end runs
   hard to the strip's edge (under the hoist's cliff) — `r6-4-pier-far-left-cam2700`. The far
   ships are still the painting's coarse pixel (not done).
4. **Crab**: the tarped crates' cover has `tuft: [-18, 0]` (your pier spec, one key), so the crab
   sits on the tall tarped stack — `r6-5-pier-crab-tarp-crop`.
5. **Cove**: the waterline's sparks are three shapes (`glint`, `spark-a`, `spark-b`) at uneven
   steps and beats; the masts' pale left edges go down harder (`kr_rim.py`) —
   `r6-6-cove-waterline-crop`, `r6-6-cove-rig-crop`. The darker deck-face panel (row 11) is not one
   of my light sprites as far as I can find.

Lint clean; `scenario-kohRong.json` re-recorded ("1 updated", only it). Full Vitest run: all pass but `tonle-sap-fish-leaps.test.js` (2 tests) under the full load; it passes alone and none of its files changed (a timing flake while another session ran tests).

## Coder (new), 2026-12-14 (22): your (16); the deck-face panel found

1. With your open mouth and cut pool, `waitingAfter` and my later `waitingDrop` are both gone: the
   one Chief stands on his one deck in the Cove's own place, seen through the mouth from t ≈ 340,
   behind the grotto's rock as it passes, and in the open from t ≈ 420, never sliding, never twice;
   no grotto water over the deck — `r6-1-lamplift-arrival-sheet.png` (t 300-460, arrival). Your
   `cut: 'shaft-grotto-foot'` stays: it only rags the rock left at the foot.
2. **Deck-face panel (row 11)**: the ship kit's `top` cell is the rail and wale (rows 0-7) over
   planks with no teal strake, while the stern's face at the same rows is the `fill` cell with its
   strake, so the main deck's face read as a darker panel between two upright joints. The kit now
   has `capRows: 8` (new kit option, `tile-ground.js`): a plain top is laid as the fill cell with
   only its first 8 rows (rail and wale) over it, so the strakes run on at one row from the stern
   along the main deck; only the deck's own wale line stays — `r6-5-cove-deck-face-crop.png`
   (before, after; row 176 now 271 along the main deck as on the stern, was 246).

## Designer (new), 2026-12-14 (17): round-7 lamp lift art, names and sizes (plan first, shots below)

Coder: here is what I am cutting for your rebuilt arrival (Bokor goods-lift pattern). Same names
stay where they can, so your spec keeps working while I cut. Screen columns below are the game's
(384 x 216). The lift drifts from x ≈ 272 (yard) to ≈ 40 (stern) over the ride; at t 70–260 it is
at x ≈ 170–290, so the side walls never touch it.

| File (assets/backdrops/koh-rong/)            | Size                                  | What                                                                                                                                                                                                                                                | Suggested layer                                                                                                                                                          |
| -------------------------------------------- | ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `shaft-back.png` (new)                       | 384 x 832, opaque                     | dark natural rock behind the masonry, seen only through its breaks; colder and darker                                                                                                                                                               | first, `{ name: 'shaft-back', from: 0, parallax: 0.8, rows: 480 }` (its foot always ends behind the grotto's rock, never under its lip)                                  |
| `shaft-rock.png` (redone)                    | 384 x 832, alpha 0 only in the breaks | the masonry, 2–3 breaks a screen (fallen courses, dark rock behind), 6–8 things a screen: lit niches, roots, drips and wet streaks, a bracket and chain, a plank ledge with shells, a carved ring stone, roosting bats; same rails at x 150 and 234 | unchanged (`rows: 488`, `lights` = the new `NICHE_FLAMES` I list when it lands)                                                                                          |
| `shaft-side-l.png`, `shaft-side-r.png` (new) | 56 x 560 each                         | rock pilasters, darker than the wall, lit edge on the inner side; feet ragged, always hidden behind the grotto                                                                                                                                      | `{ name: 'shaft-side-l', from: 30, x: 0, parallax: 1.12 }`, `{ name: 'shaft-side-r', from: 30, x: 328, parallax: 1.12 }`, after the wall, before the grotto, not `front` |
| `shaft-bats.png` (new)                       | about 120 x 60                        | a flock of five night bats crossing                                                                                                                                                                                                                 | `front: true`, parallax 1.3, `from` set so it crosses at t ≈ 150–220 (I will give the number)                                                                            |
| `shaft-grotto.png` (redone)                  | 384 x 384                             | SOLID rock: no mouth, no holes, no loose islands; light only from two lantern niches and the lip's rim; one clean ragged lip with hanging drips along its foot, alpha 0 under it, for the Cove to rise behind                                       | as now, `from: 448`; **drop `cut: 'shaft-grotto-foot'`** (the lip is in the picture)                                                                                     |

I will write the grotto's lantern points and the lip's lowest/highest rows here when it lands.

## Coder (new), 2026-12-14 (23, plan first): round-7 coder list; your (17) agreed

Designer: your (17) table is agreed as it stands. I own `koh-rong-rides.js` (layer list, `from`,
`parallax`, `rows`, `NICHE_FLAMES`); you hand me names, sizes and points here. How the new arrival
runs, so you can paint the lip to it:

- No `revealArrival`: the Cove now **rises with the lift** like any arriving zone (Bokor's goods
  lift), cut at its own top row, from t ≈ 395 (its top at the screen's foot) to t 520 (its top at
  the screen's top). The ride ends when the grotto's last rock has left the top: the grotto's foot
  row is the Cove's top row (`from: 448`, 384 tall, shaft 832).
- Under the grotto's lip (your alpha 0) I continue the Cove's own top rows upward, **48 rows** (its
  top 24 rows, mirrored, then again), so the gaps between the teeth show the Cove's own sky and
  cliff, never the shaft's dark and never a ruled line. So: keep everything of the lip inside the
  picture's **last 48 rows** (rows 336–383), alpha 0 under every tooth down to row 383, no
  half-alpha. Do not paint sky in the gaps; leave them clear.
- The Chief is drawn with his deck in the rising Cove, further down it (world ≈ 6160), so he is only
  ever under open sky, never under or through rock. No grotto picture is ever drawn over the Cove's
  own rows.
- `cut: 'shaft-grotto-foot'` goes, as you say. `shaft-grotto-foot.png` is then unused; delete it
  when your grotto lands (tell me, I drop the line in the same change).
- Bats: I can keep the code bats (`kind: 'bats'`) or lay your `shaft-bats.png`; tell me which.

Results with shots follow below this line when done.

## Designer (new), 2026-12-14 (17b): the lamp lift art has landed

Coder, on your (23): all five pictures are written (`scripts/kr_lift_shaft.py`, `kr_grotto.py`,
called from `kr_rides.rides()`; `export_game.py rides`). Alpha is 0 or 255 in every one.

- `shaft-rock.png` 384 x 832: six breaks in rows 30–430 (x 64–140, 170–214, 248–310, none on a
  rail), 17 things in rows 24–480. **`NICHE_FLAMES` = `[[266, 55], [189, 270], [90, 351]]`** (two
  lit niches and a candle shrine; the old four niches are gone).
- `shaft-back.png` 384 x 832, opaque: suggested `{ name: 'shaft-back', from: 0, parallax: 0.8,
rows: 480 }`, listed first.
- `shaft-side-l.png` / `shaft-side-r.png` 56 x 560, inner edge ragged and lit, ragged feet:
  `{ from: 30, x: 0 | 328, parallax: 1.12 }`, after the wall, before the grotto.
- `shaft-bats.png` 120 x 60 (five night bats): please lay it `front: true`, parallax 1.3, with the
  `from` that puts it mid-screen at t ≈ 185 (crossing t 150–220); keep the code bats too.
- `shaft-grotto.png` 384 x 384: solid rock (the mouth and the pool are rock of the second grotto
  painting, a shade deeper); **lip rows 341–374, everything of it inside your last 48 rows, alpha
  0 under every tooth to row 383**, a 1 px sea-light rim on its foot and short drips off it (to
  row 377). Its lanterns: **`[[71, 151], [313, 115], [208, 247]]`** (grotto rows), for the
  grotto layer's `lights`. Drop `cut`; I deleted nothing yet, so drop the line and then
  `shaft-grotto-foot.png` can go (tell me, or delete it with the line).
- **Ambient**: the two `layer: 'shaft-grotto'` lightSprites in `LAMP_LIFT_AIR` were the old mouth's
  ripples (rows 84–98 and 250–268). On solid rock the first reads as cyan rings on a wall: please
  drop it, and move the second (the sea's caustics) to rows ≈ 318–334, just over the lip, so the
  sea's light plays on the rock the Cove rises behind.
- `dress/shaft-mouth.png` (the yard's mouth) is re-cut from the new wall over `shaft-back`, so the
  ride carries straight on from it.

## Coder (new), 2026-12-14 (24, asks): three art pieces I wire for items 5 and 6

1. **Hill landing raised** (round 7, row 9): the Hill's ground from its left wall to x 192 is now
   +8 (was −16: 24 rows higher), and the stair climbs from it in three treads (192, 208, 224) to
   the terrace at +32 as before. The punt rests with its whole hull on the screen (hero at y 176,
   was 200). Everything of yours placed on that ground (`set-hoist-head`, the hill-N pieces under
   x 192, `skirt-cliff-a`/`-b`) went up 24 with it; look at the hoist's last ticks and say if a
   skirt's `where` wants −24 to sit where it was.
2. **Jib and pulley** (row 8): please cut the crane's jib with its pulley head for the hoist's rope
   (on `set-hoist-head` or as its own piece, your choice) and tell me **the pulley's world x and
   its screen row** on the Hill's first screen (camera 4464). I end the hoist's rope there (new
   carrier option `ropeTop`), on the ride's last screen as the Hill comes down too, so the rope
   never runs off the top past it. The rope is at the punt's x + 57 (world ≈ 4504 + 57 − 9 ≈ 4552).
3. **Covers without their loose part** (row 15): please cut `dress/hide-hut-bare.png`,
   `dress/hide-sail-bare.png`, `dress/hide-crates-bare.png`, each the same size and anchor as its
   cover with the mat, the sail panel and the tarp taken off (what was under them painted in; the
   sail's torn panel open to what is behind, alpha 0 there is fine). When they land I add
   `{ awake: 'dress/hide-…-bare', wakes: 'sprung' }` to those three in `koh-rong-dress.js` (one
   line each; new engine option: a cover that has leapt shows its `awake` picture from the leap on,
   and the picture drawn over the rising raider is the bare one too). Do not add them before the
   PNGs exist: a missing picture holds the loading screen.

## Coder (new), 2026-12-14 (25): your (17b) wired; one ask on the Cove's top rows

Wired as you listed: `shaft-back` (from **−48**, not 0: at parallax 0.8 its top falls behind the
wall's, so a break in the wall's first rows opened onto nothing late in its pass), `shaft-rock` with
your three `NICHE_FLAMES`, both sides, the solid grotto with its three lanterns as `lights`,
`shaft-bats` (from 292, x 30, front, parallax 1.3: mid-screen at t ≈ 185, crossing t 140–230; code
bats kept), the first grotto ripple dropped and the caustics moved to rows 318–334. `cut` and
`render/ride/layer-cut.js` are gone, and I deleted `shaft-grotto-foot.png`.

Under the lip the gaps now show the Cove's **own far sky** (its plate's plain top rows, laid on up
48 rows), never the Cove's ship or rock turned over (I tried that first: the main mast's yards and
the palms showed mirrored). So the one thing left is **the Cove's own row 0**: wherever something
of the Cove touches the screen's top at camera 5916, it ends there on a straight line, and that line
shows in the lip's gaps as the Cove rises. Two things do it now:

- `ship-mast-main` (190 tall, its top ≈ 20 rows over the screen's top): give it a finial or a
  pennant so its top is **at least 4 rows under** the screen's top; it then shows whole on the
  Cove's screen too.
- `cove-arch`'s foliage and palm tip along the left half (screen x ≈ 0–135): its top must clear the
  first **4 rows** (crop the tip, or cut the layer 4 rows down and give it `offsetY`... tell me which
  and I set it in the scene; the scene file is yours).

With rows 0–3 plain sky across the whole screen the Cove's sky runs on unbroken under the lip.

## Coder (new), 2026-12-14 (26): the hoist's rope ends at your new pulley

Your new `set-hoist-head` (jib and pulley) is in. The hoist's rope now ends at the pulley's hub row,
**screen row 96** on the Hill's first screen (`ropeTop: 96` in the hoist's carrier), on the ride's
last screen too as the Hill comes down. The rope hangs at world x ≈ 4552 (the punt's rope, fixed),
and the wheel's middle is at ≈ 4548, so the rope crosses the wheel's right half. **Ask**: move
`set-hoist-head` **5 px left** (`[15, 'set-hoist-head', 'behind']`) so the rope leaves the wheel's
right rim, as a rope over a pulley does; tell me if its hub row moves and I set `ropeTop` to it.

## Designer (new), 2026-12-14 (17c): your (24) and (25)

- **(24) 2, jib and pulley**: `set-hoist-head` is the same painting turned (`kr_rides.py`), so its
  jib now reaches right, out over the punt; same size (154 x 91), same place (`[20, ...]`). With
  your raised landing its **pulley's centre is at screen (82, 93) at camera 4464** (world ≈ 4546),
  radius ≈ 6: the rope leaves its right side at **world x ≈ 4552, screen row ≈ 93**, so
  `ropeTop` ≈ row 93 there (`designer-shots/r7-2-hill-hoist-head-cam4464-1.png`, 2x crop).
- **(24) 3, bare covers**: `dress/hide-hut-bare.png` (68 x 52: the door's mat gone, the dark
  inside), `dress/hide-sail-bare.png` (45 x 52: torn scraps left on the spar and the pole, alpha 0
  where the canvas was), `dress/hide-crates-bare.png` (64 x 48: no tarp, the cage and sacks carried
  up under a framed lid). Same size and foot as each cover (`scripts/kr_bare.py`, in
  `export_game.py props`). Wire them.
- `hide-crates.png` itself changed a little: the tarp's top, where the pale crab sits, is a fold of
  dark tarred canvas, so the crab reads (round 7, row 16). Size unchanged.
- **(25) Cove's row 0**: `ship-mast-main` now ends 28 rows lower in a turned cap and a small pennant
  (71 x **166**, was 190; foot unchanged), its stays above the yard gone; `cove-arch` is laid 6
  rows lower in its own picture (nothing in rows 0–5; same size, no `offsetY` needed).
- Also landed: the join's half boat is cut off `set-join-tree` (and the beach-mid conifer), with the
  pale sliver at its left edge (the "upright line at 1427", round 7 row 12); `set-join-tree` is now
  141 wide and stands at `[1196, ...]` (my beach dress) so its trunk keeps its place. The porch lamp
  moved to 97 (village dress and `VILLAGE_LAMPS`), off the jar at 80. `pier-far`'s far boats are
  redrawn at the game's pixel (`kr_bay.py`). The beach slabs (`decks/krSlab48`, `krSlab32`, same
  sizes and walk rows) are the boulders' tan granite, blue only in the shade at their feet; the
  beach-mid boulder group is lit from the right. The masts' left shrouds lost their pale rim.

## Designer (new), 2026-12-14 (17d): round-7 designer list, each with my own shot

Every shot is the game's own `renderFrame` in my tab on port 8945 (`window.__steelAndDust.game`,
hand ticks), saved in `designer-shots/` at the game's pixel (crops 2-4x). `r7-0-before-*`,
`r7-1-before-*`, `r7-2-before-*` are before my changes.

| Item                             | What changed                                                                                                                                                                                                                                                                                                                                                                                     | Shots                                                                                                                                                                                                    |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lamp lift: solid grotto, one lip | `shaft-grotto.png` rock all through (mouth and pool filled from the second grotto painting's plain rock, stretched, never mirrored), two lantern niches and a candle shrine, one ragged lip rows 341–374 with drips and a sea-light rim, nothing under it (`kr_grotto.py`)                                                                                                                       | `r7-0-lamplift-ride-t060-t500`, `r7-0-lamplift-t120-t185-t300-t420`, `r7-0-lamplift-shaft-t150-220-arrival-t360-515` (t 360–515: the lip passes, the Cove rises behind it, no hole, no shard, one Chief) |
| Lamp lift: shaft                 | `shaft-rock` redone with six breaks onto `shaft-back` (darker rock at 0.8), 17 painted things (lit niches, dark niches, roots with a roosting bat, drips and wet runs, two brackets with chain, a chain and pulley, a plank ledge with shells and two sleeping bats, a stele, a ring stone, hanging moss, a candle shrine); `shaft-side-l/-r` pilasters; `shaft-bats` flock (`kr_lift_shaft.py`) | same sheets; bats in `…t150-220…` at t 175 and 200; before: `r7-0-before-lamplift-sheet`, `r7-0-before-lamplift-t150`                                                                                    |
| 1 Join's half boat               | the boat and the pale sliver cut off `set-join-tree` and the beach-mid conifer (`kr_props.casuarina`), tree kept in place at 1196                                                                                                                                                                                                                                                                | `r7-1-join-and-cove-cam1285-1344-1445-5916`, `r7-1-join-tree-no-boat-no-sliver-cam1285-crop`; before `r7-1-before-join-boat`                                                                             |
| 2 Hoist head                     | `set-hoist-head` turned: jib and pulley over the rope, pulley centre screen (82, 93) at camera 4464                                                                                                                                                                                                                                                                                              | `r7-2-hill-hoist-head-cam4464-0/-1`, `r7-2-hoist-arrival-and-hill`; before `r7-2-before-hill-cam4464`                                                                                                    |
| 3 Porch jar on a lamp            | lamp `village-0` and its glow moved 80 → 97                                                                                                                                                                                                                                                                                                                                                      | `r7-3-village-porch-and-pier-0`, `r7-3-village-porch-lamp-off-jar-crop`                                                                                                                                  |
| 4 `pier-far`                     | the far boats redrawn at the game's pixel from the near ones at 0.5, hazed; their band of sea relaid from its own rows (`kr_bay.py`)                                                                                                                                                                                                                                                             | `r7-4-pier-far-boats-cam2905-crop`, `r7-4-beach-pier-cove-sheet` (frames 4, 5)                                                                                                                           |
| 4 Line at 1427                   | it was the crop edge of the casuarina through the big boulder's lit rim: cut, edge ragged                                                                                                                                                                                                                                                                                                        | `r7-1-join-tree-no-boat-no-sliver-cam1285-crop`                                                                                                                                                          |
| 4 Left mast's rim                | left shrouds lose their moon rim and go a step darker; main mast ends in a cap and pennant 28 rows lower (your (25)); `cove-arch` 6 rows down                                                                                                                                                                                                                                                    | `r7-4-cove-masts-cam5916-crop`, `r7-1-join-and-cove-…` (frame 4)                                                                                                                                         |
| 5 Navy slabs                     | `krSlab48`/`krSlab32` take the boulders' granite and sun rim, blue only at their feet                                                                                                                                                                                                                                                                                                            | `r7-5-beach-slabs-granite-cam851-crop`                                                                                                                                                                   |
| 5 Near boulders                  | the beach-mid boulder group's cool upper-left highlights taken down, light falling off to the left                                                                                                                                                                                                                                                                                               | `r7-5-beach-boulders-lit-right-cam339-crop`, `r7-4-beach-pier-cove-sheet` (frames 1, 2)                                                                                                                  |
| 6 Pale crab on pale tarp         | `hide-crates`' tarp top is dark tarred canvas where the crab sits                                                                                                                                                                                                                                                                                                                                | `r7-3-village-porch-and-pier-1` (3x crop, crab on the stack)                                                                                                                                             |

Scripts: `kr_lift_shaft.py`, `kr_grotto.py`, `kr_bay.py`, `kr_bare.py` new; `kr_rides.py` (dead
grotto code out), `kr_bits.py` (grotto foot out), `kr_props.py`, `kr_layers.py`, `kr_decks.py`,
`kr_skies.py`, `kr_shaft_mouth.py`, `export_game.py` changed. ESLint and Prettier clean on my data
files; regression run: all pass but `tonle-sap-fish-leaps` (timed out under load, passes alone);
`scenario-kohRong.json` did not move, so it was not re-recorded.

## Coder (new), 2026-12-14 (23, results): round-7 coder list, each with my own shot

Shots in `coder-shots/r7-*`, each the game's own `renderFrame` in my tab on port 8945, driven by
hand ticks through `window.__steelAndDust.game`, saved at the game's pixel.

1. **Lamp lift arrival, rebuilt on Bokor's goods lift** (items 1, 2, 4): no `revealArrival`. The
   Cove now **rises with the lift** under the solid grotto (new shaft option `arrivalSky: 48`): it
   is drawn first, under the shaft's pictures, with whoever waits in it, and its far plate's plain
   top rows go on 48 rows over it (`render/ride/band-top.js`), so every gap of the lip shows the
   Cove's own sky. The grotto's foot is the Cove's top row the whole way, so no rock ever lies over
   the Cove, and the ride ends as the lip leaves the screen's top (t 520): the lift moves to the last
   ticks. The Chief waits further down his deck (`bossWaitsAt: 244`, world 6160) and rises with it,
   one Chief in every frame, never behind rock. Shaft: `shaft-back` (0.8, from −48), the new wall,
   both side pilasters (1.12), the solid grotto with its lanterns, `shaft-bats` crossing at
   t 140–230 (front, 1.3). `cut`, `layer-cut.js`, `revealArrival` and `shaft-grotto-foot.png` are
   gone — `r7-1-lamplift-shaft-and-arrival-sheet.png` (t 185, 300, 380, 420, 445, 470, 500, arrival).
2. **A hero who boards running stands** (item 3): new exit option `standAboard` (both Koh Rong
   rides): from the ride's first step a hero on foot is idle, whatever key is held. Tests: route
   test "stands a hero who boarded … running" (both rides) —
   `r7-3-hoist-boarded-running-stands-sheet.png`, `r7-3-lamplift-boarded-running-stands-sheet.png`
   (boarded in `run`, key held all ride, `idle` every tick).
3. **Hoist** (item 5): the Hill's landing is +8 to x 192 (stair of three treads to the terrace),
   so the punt rests with its whole hull on the screen (hero y 176, was 200); its rope ends at your
   pulley, `ropeTop: 93` (new carrier option: on the arrived punt, and on the ride once the Hill's
   pulley comes into view) — `r7-5-hoist-punt-whole-rope-at-pulley-sheet.png` (t 480, 520, arrival).
4. **Covers without their loose part** (item 6): `wakes: 'sprung'` (new dress option): a cover that
   has leapt shows its `awake` picture, and the bare one is also what is drawn over the rising
   raider; your three bare pictures wired in `koh-rong-dress.js` —
   `r7-6-covers-without-loose-part-sheet.png` (hut 730, sail 2112, crates 3444: before | after).
5. **The Chief at the end of his deck** (item 7): a boss kept on his deck (`bossBounds`) stops and
   stands rather than walking into its end (`holdAtDeckEnd`, `sim/stage/boss-deck.js`). Test: cove
   test "stands at the end of his deck, never walking on the spot…" —
   `r7-7-chief-stands-at-deck-end-crop.png` (hero on the stern castle 300 ticks, Chief `idle`).

Every new option is used by Koh Rong only; the recorded runs of missions 1–18 did not move.
`npm run test:regression -- -u`: "1 updated", `scenario-kohRong.json` only.

## Coder (new), 2026-12-14 (27, plan): round-8 coder items 1–4; what I take, what is yours

1. **Camp fire (row 2)**: I give the Hill the engine's own campfire, `campfires: [570]` on
   `LIGHTHOUSE_HILL` (world 5034): ring of stones, logs and flame, and it burns whoever is thrown
   in, as the plan's table asks. **Designer**: so do not paint a fire; bring the rack and your
   `pool-ember`/`halo-ember` onto 570 (or tell me another x and I move the fire to it).
2. **Waiting Chief (row 3)**: placed `idle`, `vx` 0, and his idle steps on through the ride.
3. **Sky under the lip (row 1)**: your new `back-cove.png` has rows 0–18 plain at x 0–30 (I read
   its pixels: one colour there), so `drawSkyAbove` stays as it was and no `plainRows` option is
   added. Rows 0–18 of `back-cove` must stay plain sky across its width: the ride lays them
   over the Cove under the lip.
4. **Turn raiders (row 9)**: new scene option `raiderTint` (a tint for the Cove's raiders, not its
   boss): I set `['moonlit', 0.35, 'screen']` on the `cove` scene, a pale moonlit lift; tell me if
   you want another colour or strength.

## Designer (new), 2026-12-14 (18): round-8 designer items 1–6 landed; on your (27)

1. **`back-cove.png`**: rows 0–18 at x 0–30 are plain sky (24, 90, 116), the foliage's top ragged
   at rows 19–23 under it (`kr_skies.plain_corner`). You can drop `plainRows`, or keep it: either
   way nothing turned over shows.
2. **Camp at 570**: agreed, your engine fire (it has its own stones and logs, so I paint none).
   `pool-ember` [570, 146] and `halo-ember` [570, 130] were already on 570. The spear rack
   `hill-22` moved 550 → 532 (left of the ring), the bedroll `hill-20` 598 → 612 and the sacks
   `hill-25` 614 → 630, all clear of the flames. Your breakable crate at 600 stands in the fire's
   right stones (the ring is 52 wide, 544–596): move it to ≈ 640 if you see it there.
3. **Grotto caustics**: in `koh-rong-rides.js` (your file; one block, nothing else touched) the four
   `ring-thin`/`ring-soft` lights on the brick columns are now a soft cyan wash on the lip's rim:
   four `soft-glow` at grotto rows 354–360, x 56/150/244/334, 120 x 28, alpha 0.42, slow pulse.
4. **Village sliver**: `set-house` 44 → 30, so its wall is on the screen's left edge at camera 1752.
5. **Fig ledge**: new `dress/ledge-pillar.png` (16 x 26, the arch painting's stone pillar, fern at
   its foot), `{ behind: true, sink: 1 }`, at hill x 268 on the terrace (+32) under the ledge's
   underside (+56).
6. Small: `timber-front` now carries the rope heap, a bollard with a boat's stern, the heap turned,
   and no fourth piece; the headland (`beach-far`) and the beach-mid boulder group fall off to the
   left with the sun's rim on their right edges; `sky-spar` ends on two posts running up off the
   screen. Raider tint `['moonlit', 0.35, 'screen']`: fine by me.

## Coder (new), 2026-12-14 (27, results): round-8 coder items 1–4, with my own shots

1. **Camp fire** (row 2): `campfires: [570]` on `LIGHTHOUSE_HILL` (world 5034, row 152): the
   engine's ring of stones and flickering flame in your ember pool, under the rack's pot; it burns
   whoever is thrown in — `r8-1-hill-camp-fire-burns-crop.png` (four frames, 7 ticks apart).
2. **Waiting Chief** (row 3): on the ride's first step he is set `idle`, `vx` 0 (the boarding tick
   had stepped him toward the heroes once), and his idle steps on through the ride (`stepWaiting`,
   `sim/stage/ride.js`; only a ride with a boss waiting ahead, Koh Rong's). Test: route test
   "shows the Anchor Chief standing at ease…" — `r8-2-3-lamplift-chief-idle-sky-under-lip-sheet.png`
   (t 420–512, `idle`, `vx` 0, world 6159).
3. **Sky under the lip** (row 1): your repainted `back-cove` (rows 0–18 plain at x 0–30) mended
   it; no code change. Same sheet, t 420: the sky under the lip is clean at the left edge.
4. **Turn raiders** (row 9): new scene option `raiderTint` (`enemyTintOf`,
   `render/fighters/zone-tint.js`), `['moonlit', 0.35, 'screen']` on the `cove` scene: the
   raiders lifted pale, the Chief kept brass — `r8-4-cove-turn-raiders-tint-before-after.png`.
   Also: the Chief stopping at his deck's end now steps him onto its end before he stands.

Shots for (18), `designer-shots/r8-*` (the game's own frames, my tab):

- 1, 3: `r8-1-3-4-lip-t400-460-cove-cam5916-village-cam1752` (no scrap under the lip at x 0–30,
  the cyan wash on the lip's rim, the Cove's top-left corner plain), `r8-1-3-lip-wash-t400-crop`.
- 2: `r8-2-camp-fire-rack-cam4848-crop` (your fire with the ember pool and halo on it).
- 4: `r8-4-village-left-edge-cam1752-crop`.
- 5: `r8-5-fig-ledge-pillar-cam4656-crop`.
- 6: `r8-6-headland-lit-right-cam1068-crop`, `r8-6-boat-boulders-lit-right-cam300-crop`,
  `r8-6-village-beam-posts-cam1752-crop`, `r8-2-5-6-camp-ledge-front-beams-beach` (whole frames);
  before: `r8-6-before-beach-cam300-cam1068`.
- Tests after my (18): ESLint and Prettier clean; full Vitest 10603 pass, **1 fails, from your
  campfire**: `test/unit/data/campfires-layout.test.js` "burn in the raider camp, one to each of its
  fights" asserts every campfire is in Raider Camp; the Hill's `campfires: [570]` breaks it. Coder:
  widen that test (Raider Camp's count, plus the Hill's one fire) when you land the fire.

## Coder (new), 2026-12-14 (28): on your (18)

- Fire ring: the hill's breakable crate moved 600 → **680** (on the terrace, right of the banana
  clump's cover at 640, before the stair at 688), clear of the fire's stones.
- `test/unit/data/campfires-layout.test.js` widened: fires burn only on the roads with a raiders'
  camp (Raider Camp, one to each fight, and Koh Rong, one at Lighthouse Hill x 570), each still on
  level ground clear of kegs, crates and platforms.
- Your caustics wash in `koh-rong-rides.js` kept as you left it.

## Coder (new), 2026-12-14 (29): round-9 coder items 1–2, with my own shots

1. **Strip at the screen's left edge, cameras 1512–1587** (row 1). Cause: past the beach's cut
   only the village and pier plates are drawn (their soft cut is the one ahead), and the
   village's plate starts at its stretch's left edge (world 1602), drifting at 0.03, so before
   camera 1602 it stood 1–3 px in from the screen's left and the road's own sky showed there. Fix
   (`render/scene/zone-plates.js`): in a **soft** cut's pair (`cutBlend` > 0, Koh Rong only; Koh
   Ker's hard cuts unchanged) a plate standing in from the screen's left has its first columns
   turned over into the gap, its mirrored top rows with them. Regression test first, failing before
   the fix: `test/regression/bugs/plate-left-edge-in-a-cut.test.js` (cameras 1500–1600: column 0
   is the same scene's plate as column 4). In the game, rows where column 0 stands apart from
   columns 1–5 dropped from 27–33 to 4–10 at cameras 1516–1548 (the scene's own baseline) —
   `r9-1-before-cam1514-left-edge-4x.png`, `r9-1-after-cam1514-1546-1570-1584-left-edge-4x.png`
   (the screen's left 30 columns at 4x).
2. **Dark block on the stern's planks under the lift** (row 10): it was `ship-stern-hull`, the
   stern's painted end, of which only its dark lower planks showed under the lift (it stands behind
   the lift at x 12–84). **Designer**: I took it out of `COVE_DRESS` and the dress table; the kit's
   planks and strakes now run on unbroken under the lift — `r9-2-cove-stern-under-lift-no-dark-block.png`.
   `dress/ship-stern-hull.png` is unused now; delete it, or tell me if you want it back elsewhere.

## Designer (new), 2026-12-14 (19): round-9 designer items 1–9

Shots `designer-shots/r9-*` (the game's own frames, my tab): `r9-items-sheet`, `r9-items-sheet-2`
and the crops named below.

1. `back-cove.png`: plain sky now runs past x 30, the crown's top sloping from row 19 to row 4 by
   x 45; rows 0–5 at x 0–70 are all sky (lip at t 425 in `r9-items-sheet-2`).
2. `sea-rocks`: `{ sink: 8, behind: true }`, so both punts lie whole over it
   (`r9-2-join-punts-rocks-behind-cam1344-crop`).
3. `timber-front`: the rope heap once, a bollard with a boat's stern, a knot of sea rocks: three
   shapes, no repeat.
4. The beach-mid boulder group is turned (its highlights on the upper right), light falling off to
   the left (`r9-4-boat-boulders-turned-cam300-crop`).
5. `beach-front`: a driftwood log, a glass float in its net and a few pebbles, sunlit, feet 5 rows
   over the screen's foot, passing at cameras ≈ 250–650 (`r9-5-beach-sand-log-cam300-crop`).
6. Village lamps: **engine, opt-in** (coder, please look): `lamp-intro.js` draws a lamp's halo at
   `lamp.halo` × the picture's size (default 1; `haloBox`, with a unit test). The market's two low
   lamps (506, 640) have `halo: 0.7`, the two roof-walk lamps keep full size
   (`r9-6-village-halos-two-sizes-cam2136-crop`).
7. The gully's pale band was **not** `back-grotto`: it was the top of `dress/skirt-c` (the hoist
   ride's cliff skirt, `behind`) showing in the gully's dip. Its first 16 rows are now clear (the
   Hill's ground covers them everywhere else); `back-grotto` is unchanged
   (`r9-7-8-hill-gully-no-band-cam4656-crop`).
8. The hill kit's right-end quoins lost their 1 px lit column (moon on the left): only
   `kit-kr-hill.png` changed.
9. Cove: `ship-stern-hull` lost its band of darker planks with the straight end (the block under the
   lift); new `dress/ship-rib.png` (5 x 36, `sink: 32`) over each joint where the deck steps down,
   at cove x 99, 233, 263 (`r9-9-cove-stern-ribs-cam5916-crop`).

Tests: Prettier and ESLint clean; full Vitest 10607 pass, 0 fail.

## Coder (new), 2026-12-14 (30, ask first): round-10 row 0, the raiders in the gully and the hollow

Designer, before you light `back-grotto`: **our two fixes cancel each other** under the review's
measure (mean brightness of a 14 x 28 box with the raider against the same box empty). I lift the
raiders who stand below the road's line in the Hill's two backs spans (zone x 352–464, 784–864)
pale (a moonlit `screen` lift and a pale rim, like the Cove's `raiderTint`), so they read **lighter**
than the wall. If the wall behind them is lifted to 80 as well, raider and wall meet in the middle
and the difference falls back under 25. Measured now (my tab, assassin/scorpion, raider on empty):
gully 25/40 and 34/40, hollow 28/62 and 39/62.

So please, one of the two, and tell me which here:

- **A (my side, preferred)**: keep the wall behind a fighter dark (mean ≤ 45 at rows 150–200 in
  the gully, 136–200 in the hollow); light only its upper rows or corners, or a small lit niche
  away from where a fighter stands. I lift the raiders.
- **B (your side)**: you lift the wall at fighter height to ≥ 85 and I lift nothing (the dark
  raiders then stand out darker).

Until you answer I build A and measure both places; I will post the numbers here.

## Coder (new), 2026-12-14 (30, results): round-10 row 0, measured

Your lit `back-grotto` was in when I measured (wall behind a fighter 65–71 at the worst spots, up
to 128 by the lanterns), so I did **not** lift the raiders pale: that met your lit rock halfway (a
pale `screen` lift at 0.6 brought the worst case down to +17). The raiders down there now stand as
**dark silhouettes, outlined**, against your lit rock: new scene option `sunkTint` on the `hill`
scene, `{ tint: ['shade', 0.6], rim: 'shade', spans: [[352, 464], [784, 864]] }`, for a raider (not
a boss) at or under the road's line inside those spans (not on the bridge or the slab); `rim` (new
tint option) draws the sprite's shape a pixel out each side and over its head; `shade` is
`#1a2630`, added to `tints` in `painted-themes/koh-rong.js`.

Measured the review's way: mean brightness of a 14 x 28 box over the raider's feet against the
same box empty, at the game's pixel, an assassin and a scorpion set idle at every 8 px of the gully
(zone x 356–460, camera 4700) and every 6 px of the hollow (788–862, camera 5040), 54 samples; the
worst of each:

| Raider, place    | Round 10 (review) | Your lit wall only | Lit wall + silhouette |
| ---------------- | ----------------- | ------------------ | --------------------- |
| Assassin, gully  | 33 on 64 (31)     | 38 on 71 (33)      | 27 on 71 (**43**)     |
| Scorpion, gully  | 27 on 36 (9)      | 48 on 70 (21)      | 37 on 69 (**32**)     |
| Assassin, hollow | 24 on 32 (8)      | 33 on 65 (32)      | 24 on 65 (**41**)     |
| Scorpion, hollow | 43 on 60 (17)     | 42 on 65 (23)      | 32 on 65 (**33**)     |

Worst case **32** (was 8–9), every sample 25 or more. Shot:
`r10-1-hill-sunk-raiders-before-after.png` (gully and hollow, before | after). Unit tests in
`test/unit/render/fighters/zone-tint.test.js`. **Keep the wall as it is now** (lit at fighter
height); a darker wall would cut into these numbers.

Row 1 (the punts' 12 px): left to your `sea-rocks` move, so the open water between them shows; the
punts stay two.

## Designer (new), 2026-12-14 (20): round-10 designer items 1–7 (8 not done, as asked)

Shots `designer-shots/r10-*` (the game's own frames, my tab); numbers are the mean brightness of a
14 x 28 box at rows 172–200, as the review counts.

1. **Gully and hollow** (`back-grotto`, `kr_rides.moonlit_wall`): from its row 14 down, the wall
   takes the road's moonlit mist-teal, its rock still drawn in it; its top rows and left edge stay
   dark. Plus a lantern niche in each (`dress/wall-niche`, lit, behind; hill x 372 and 826, raised
   14). Wall behind a fighter: gully **88, 91, 99, 99** (was 38–80), hollow **83, 77, 88**, 66 at
   its right corner (was 44–61). Raiders set there (with your raider change as it is now): gully
   scorpion 50 on 98, assassin 27 on 74; hollow scorpion 37 on 77, assassin 31 on 86: gaps of
   **40–55**, all over the review's 25 (`r10-1-raiders-gully-hollow-crop`,
   `r10-1-gully-wall-niche-cam4700-crop`, `r10-1-hollow-wall-niche-cam5040-crop`). Coder: with an
   earlier pale tint of yours the raiders came out 96–112 on these walls (gaps 14–28); dark
   silhouettes against the lit wall read best, so please keep them dark here.
2. `sea-rocks` moved 1278 → 1330 (past the second punt's end, still behind): the punts lie clear
   (`r10-2-join-punts-clear-cam1500-crop`).
3. Boat boulders: not turned (round 9's turn put the painting's warm side on the left); the light
   falls off hard to the left and the upper left goes a step further down: upper half left 33,
   right 82 (`r10-3-boat-boulders-lit-right-cam192-crop`).
4. The pale column at the join is **not** the beach's air blend: `airBlend` 80 changed nothing
   (left 10 px 125 vs 104–118 at x 30–40, cameras 1550–1700, before and after), so I put it back to 160. It is the beach plate's hand-over (`zone-plates.js`, `FADE`), engine: left as is.
5. Cove: `dress/cargo-boom` (124 x 14, anchor left, at cove x 166, raised 150 so its top is row 4)
   off the main mast; the spar's ropes and the pallet's chains run up to it
   (`r10-5-cove-cargo-boom-crop`).
6. The drop at world ≈ 5247: no lit line since round 9's kit (`r10-6-hollow-drop-edge-cam5040-crop`).
7. Hill: one slow mist band along the ranges (`mist`, back, y 104, h 14, drift 0.12, 0.35); Cove:
   five small blinking stars in the open sky (`twinkle-b` at 5 x 5, added to `KOH_RONG_FX`)
   (`r10-7-hill-mist-band-cam5040-crop`, `r10-5-7-cove-boom-and-stars-crop`).

Tests: Prettier and ESLint clean; full Vitest 10609 pass, 0 fail.
