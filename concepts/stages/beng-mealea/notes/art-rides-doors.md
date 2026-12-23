# Beng Mealea art review: rides, doors and mocks

Every painting below was opened at full size (and the small ones again at game scale). Paths:

- R1 = `~/ComfyUI-Shared/output/beng-mealea/<name>_00001_.png`
- R2 = `~/ComfyUI-Shared/output/round-2/beng-mealea/<name>-r2[b]_00001_.png`
- PK = `~/ComfyUI-Shared/output/preah-khan-kampong-svay/pk-door-end*_00001_.png`,
  `~/ComfyUI-Shared/output/round-2/preah-khan-kampong-svay/pk-door-end-tall-r2[b]_00001_.png`

Sizes: 16:9 = 1368 × 768, 1:1 = 1024 × 1024, 9:16 = 768 × 1368, 21:9 = 1568 × 672. All boxes
below are `(left, top, right, bottom)` in painting pixels. Game units as in `prompts.md` "Sizes":
**w** world pixel, **s** sprite pixel = half a w. The hero is 60 s (30 w) tall.

Previews I made, all in `/private/tmp/claude-501/s/435537941025/scratchpad/understand/`
(scratch, can vanish): `raft-game-scale.png`, `hoist-game-scale.png`, `dugout-game-scale.png`,
`doors-existing.png` (the game's accepted doors side by side), `door-zoom.png`, `pk-door-zoom.png`,
`heap-zoom.png`, `gear-head.png`, `mc-left.png` / `mc-right.png` (causeway mock zoomed).
Probe scripts there too: `probe.py` (background, box, edge contact, near-black share), `base.py`
(bottom row per 40 columns, rows painted edge to edge), `doorway.py` (the doorway box the way
`tools/side_doors.py doorway()` finds it).

## The picks at a glance

| Asset              | Pick                                                                       | Usable as is?                      | New art?                                                    |
| ------------------ | -------------------------------------------------------------------------- | ---------------------------------- | ----------------------------------------------------------- |
| `bm-raft`          | `bm-raft-r2` (+ fixes)                                                     | stand-in only                      | **yes**, recommended                                        |
| `bm-dugout`        | afloat from R1 `bm-dugout`, wreck from `-r2`                               | yes, after lifting the hull's dark | no (nice to have)                                           |
| `bm-hoist`         | `bm-hoist-r2b` (+ recolour)                                                | yes, after recolour and gong fix   | optional (richer take)                                      |
| `bm-hoist-gear`    | R1 (only take)                                                             | pieces yes, colour no              | recolour, or new art for colour                             |
| `bm-door-end`      | `bm-door-end-b`                                                            | **yes**                            | no                                                          |
| `bm-door-end-tall` | reject                                                                     | no (doorway too small)             | no (not needed)                                             |
| start door         | whatever Preah Khan cuts: `pk-door-end-b` best                             | yes, turned round and tinted       | no                                                          |
| mocks              | causeway R1, field R2, roofs R1, section R1; passages and heap R1 are weak | look only                          | passages/heap mocks would need a re-run if the look matters |

## Row per asset

| Asset                                           | Takes looked at                                                                                      | Pick                                                                                          | Why                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Problems in the pick                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | How to cut / key                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Needs new art?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ----------------------------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bm-raft`                                       | R1 `bm-raft`, R1 `bm-raft-b`, `bm-raft-r2`, `bm-raft-r2b`                                            | `bm-raft-r2`                                                                                  | The only whole take with no black in the deck band. R1 and R1-b run off the **left edge** (496 and 453 painted px in the 3 left columns) and their water band touches the bottom edge; R1-b and `-r2b` paint the bamboo ends as a row of **black rings** (reads as a dark chain at game scale).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | (1) the pulley is an **eight-spoke wheel with handle tips past the rim** (box 544,76–785,339): reads as a ship's helm or a dharma wheel; (2) post too tall: wheel top 500 px over the deck = 68 w (plan: 40 w); (3) everything is yellow-green bamboo, no honey-gold sawn timber; (4) no rope through the pulley; (5) the lamp is lit (flame ≈ 1178–1200, 421–458) where the plan wants it unlit; (6) **pink-white ripples** under the waterline, rows 640–700 (e.g. 246,209,242 and 238,135,199): `pure()` will not key all of them, so they would stay as pink fringe; (7) thin: 62 px band = 8.5 w at deck 144 w.     | Background ≈ (203,20,115). Crop rows ≥ 640 away first. Deck runs x 153–1208 at row 600 (1055 px), top plank row 576, band 576–638. Boat kinds are drawn **1 px = 1 w**, so scale 144 / 1055 = **0.1365** (the table's `key 0.3` is in s; halve it, see PK `rides.md` 1.1). Fixes: replace the wheel with the small face-on pulley wheel of `bm-hoist-gear` (884,632–1011,763) or `bm-raft-r2b`'s wheel (583,159–760,339, no handle tips, ×0.952 to r2's scale) set ~290 px over the deck top (= 40 w); recolour the top plank row (576–592) to the honey-gold ramp; paint out the flame. Result ≈ 150 × 50 px.                                                                                                                                                                                                                                                                                                                                                                              | **Yes, recommended** (it is the mission's first device and the weakest art here). Prompt idea: "one flat raft of honey-gold sawn planks lashed on two layers of fat yellow-green bamboo with tan rattan rope, one squared honey-gold timber post in its middle with a wooden pulley block on top (two cheek boards with a grooved wheel inside, no spokes), a thick rope through the block cut off on both sides, an unlit clay lamp on a bamboo pole at the right end, ends of the bamboo poles cut flat, nothing below the waterline, no water, no ripples". |
| `bm-dugout`                                     | R1 `bm-dugout`, `bm-dugout-r2`, `bm-dugout-r2b`                                                      | afloat: R1 left piece; wreck: `-r2` right piece                                               | R1's afloat is the only one that reads at 88 w: pale worn rim, honey-gold plank ends, rope coil at the stern, raised prow right and stern left. R1's overturned one is a **featureless lens** (reads as a rock or leaf). `-r2`'s overturned hull reads as a hull. `-r2b` has two afloat boats and no wreck, and the darkest hulls (median 9,30,44; 50 % of its pixels under luminance 30).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Both hulls are **near black**: R1 afloat median (39,50,48), 31 % of pixels under lum 30; r2 wreck median (45,55,62), 28 %. Rule: shade deep blue-green, never black. R1's planks stand as vertical strips inside the hull (the inside is seen a little); there is no level plank deck: the raiders' walk line is the rim. The wreck has a pole above and one below it (keep the one below as "floating beside it", drop the top one or keep it: both are fine).                                                                                                                                                          | Background ≈ (195,59,159). Pieces: afloat **(36,305)–(715,452)** in R1, wreck **(716,342)–(1347,451)** in `-r2` (pole above at y≈362–376, pole below y≈436–448, x 752–1240). Boat kind 1 px = 1 w: afloat 680 px → 88 px means **0.129**; scale the wreck so its hull is also 88 px wide (it is a `wreck` of the same kind). Lift the darks: e.g. pixels under lum 45 move 40 % toward deep blue-green (34,70,66), keep the outline row. Hull 147 px tall → 19 w.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | No. Nice to have: "...hull of mid olive-brown weathered wood, not dark, with a level deck of four honey-gold planks across its middle whose top edge is one straight line" if the dark lift looks muddy.                                                                                                                                                                                                                                                                                                                                                       |
| `bm-hoist`                                      | R1 `bm-hoist`, R1 `bm-hoist-b`, `bm-hoist-r2`, `bm-hoist-r2b`                                        | `bm-hoist-r2b`                                                                                | Flat (no deck top), whole, open (no cage), and the proportions fit the plan: whole piece (87,167)–(920,856) at deck 806 px → 0.248 gives **207 × 171 s** (plan 210 × 190 s), beam ≈ 64 w over the deck. R1 and R1-b are the richest (honey-gold planks, timber beam in -b) but both draw the **deck's top surface in perspective** (rejected by the flat rule); R1's ropes run up off the top edge (would be fine) but R1-b's ropes run **down** from the pulley to the rail. `-r2` is flat too but its deck is one thin plank row (8 s at game scale), posts stick out under the deck with **black square ends**, and the frame is squat (beam 44 w).                                                                                                                                                                                                                                                                                                                            | (1) all yellow-green bamboo, the top plank row too: no honey-gold timber; (2) the gong (≈625,365–795,530) has a **black hole** in its middle (≈ centre 705,440, r≈30): fill it with a raised bronze boss; (3) the "pulley block" is a ribbed drum (435,165–580,325), acceptable as a block; no ropes (they go up in code, as planned); (4) the lamp hangs on a rope loop off the left post (≈90,290–290,470), sound; it is unlit, as asked.                                                                                                                                                                              | Background ≈ (202,26,122). `purekey`, then scale **0.248** (deck x 112–918, top row ≈ 760, plank row 760–790, bearer 790–856). Recolour the plank row and the bearer with the honey-gold ramp (keep the bamboo posts yellow-green: that is the plan's mix). Cut the gong out as its own piece so it can swing (`bm-lamps` swings the stage gong; this one can swing the same way).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Optional. If the user wants it richer: "...a deck of honey-gold sawn planks on two squared honey-gold bearers, end posts and cross beam of squared honey-gold timber, a wooden pulley block in the middle of the beam, a bronze gong with a raised round boss..." (R1's colours with r2b's flatness).                                                                                                                                                                                                                                                          |
| `bm-hoist-gear`                                 | R1 `bm-hoist-gear` (only take)                                                                       | R1                                                                                            | Only take; every piece asked for is there and whole except where ropes leave the top edge (allowed: they go on up in code).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | (1) **every piece is drab sage/teal-green** (median 62,96,94): no honey-gold timber, no blue-grey sandstone, no tan rope; (2) no head frame as described: the top-middle piece is a **double rope drum between two legs with a crank** and near-black slots (see `gear-head.png`); usable as the hoist hall's winch, or as a stand-in head frame with the crank cut off; (3) wheels have 8 spokes, not 6 (fine); (4) the counterweights' rope knots are cut by the top edge (fine, the rope goes on in code).                                                                                                            | Background ≈ (205,28,109). Pieces (painting boxes): counterweight A **(32,0)–(259,383)**, counterweight B **(284,0)–(523,383)**, drum/"head frame" **(540,32)–(943,383)** (crank from x≈880), big wheel A **(1016,24)–(1351,367)**, big wheel B **(1016,416)–(1351,755)**, small wheel A **(888,260)–(1011,383)**, small wheel B **(884,632)–(1011,763)**, winch A **(24,480)–(451,763)**, winch B **(576,480)–(923,763)**, rope coil **(408,648)–(559,763)**. Each piece its own scale (s): counterweight 80 × 112 s → ≈0.37; head frame 160 × 100 s → ≈0.4; winch 100 × 72 s → ≈0.23; wheels 48 and 24 s → ≈0.14 and ≈0.19. Recolour timber and rope by lightness onto ramps (the way `tools/side_doors.py unpurpled()` maps a lamp to timber): timber `[(58,42,34),(90,62,42),(138,98,56),(184,137,90),(216,180,124)]`, rope a tan ramp; leave the stone blocks in the counterweight boxes (rows ≈190–260 of pieces 1–2) blue-grey. Lift the drum's near-black slots to deep blue-green. | Recolour first. New art only if the recolour reads false; prompt idea for the missing piece: "a head frame: two stout honey-gold timber legs leaning together like a narrow A, joined by a cross beam, with two wooden sheave wheels side by side on top, seen exactly from the side".                                                                                                                                                                                                                                                                         |
| `bm-door-end` (end door)                        | R1 `bm-door-end`, R1 `bm-door-end-b`, R1 `bm-door-end-tall`                                          | **`bm-door-end-b`**                                                                           | Passes the door rule as the game's accepted doors do (compare `banteay-srei.png`, `koh-ker-in.png` in `doors-existing.png`): steps on the far left rising to the plinth, the **only doorway** in the left gable wall under a leaf-scroll gable between two slim columns, the long wall turning away right with a blind window of balusters and no door, a lit clay lamp on a bracket. **One flat ground line**: bottom row 863–864 for every 40-column run from x 104 to 904; nothing under the steps; nothing touches the edges (box 104,159–919,864). Plinth is rust-red laterite with moss, walls grey-buff with green and rust patches: the closest to the brief. Doorway inside is warm dark brown on the left jamb, not flat black. R1 `bm-door-end` is the same building but on a **mint-green background (155,197,151)** with a **laterite ground strip across the whole picture from row 875 down**, a near-black band under it, and a grey-green plinth (not laterite). | (1) the lamp is **lit**: flame ≈ **(558,595)–(572,622)**. Beat 3 of the court says the gate's lamp is unlit until the beaten Ap lights it: paint the flame out (the clay bowl below it stays) and draw the flame later with `bm-fx-flame`; (2) the magenta is a dusky pink-purple (187,80,156): `kulen_cut.pure()` catches it (green < 100, r−g 107, b−g 76), so it keys; (3) the doorway's dark is uneven, so give its box by hand; (4) the plan's "about 170 × 190 s" cannot be kept: a doorway the hero runs into is DOOR_HEIGHT 80 s, which makes this building ≈ 412 × 357 s (as tall as `koh-ker.png`, 344 × 360). | Cut like `concepts/stages/koh-rong/scripts/kr_door.py` (see "Cutting the end door" below): `side_doors.door('bm', None, DOORWAY, painting)` with **DOORWAY = (376, 532, 432, 690)** (dark from x 376, left jamb dark brown 376–398, core 400–430; top row 532; sill row 690). Scale = min(80/158, 360/705) = **0.506**. `without_band` is harmless here (widest row 80 % of the picture). Then tint toward the court's blue hour with a silver-aqua rim on the left edges (plan "Mood and light"; `bs_door.py` rims with `bs_art.rimmed`).                                                                                                                                                                                                                                                                                                                                                                                                                                                  | No.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `bm-door-end-tall`                              | R1 only                                                                                              | reject                                                                                        | Building 315–1104 = 789 px tall around a doorway ≈ 135 px tall: `side_doors.door` caps the sprite at MOST_HEIGHT 360 s, so the doorway would come out ≈ 62 s, no taller than the hero. Otherwise good: lotus-bud tower, one doorway, flat base 1096–1097.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | A few loose orange specks left of the steps (x 60–100, rows 1095–1104), which `main_part` would drop anyway.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | No.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| start door (Preah Khan's end door turned round) | PK `pk-door-end`, `pk-door-end-b`, `pk-door-end-tall`, `pk-door-end-tall-r2`, `pk-door-end-tall-r2b` | **`pk-door-end-b`** (the Preah Khan builder's own picks say `pk-door-end-b` or `pk-door-end`) | Whole, flat base (rows 855–861), steps at the left up to the doorway in the left gable, lit lamp in a niche beside it, laterite and blue-grey stone. Both 1:1 takes have a **second doorway** at the right end under the tower; in a way-in it is off screen (the left screen edge cuts the turned-round building at `opening` + 40 px, `SHOWN_PAST_DOORWAY`), so it does no harm.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | **`pk-door-end` (not -b) trap**: its plinth spans x 34–988 = 93 % of the picture, and `side_doors.without_band` (BAND 0.9) would erase rows 744–844, the whole plinth and steps. Pad it with magenta (e.g. to 1200 px wide) before cutting, or skip `without_band`. `-b` spans 87.5 %, just under. The tall takes: R1 has a thin ground line across the bottom; `-r2` has steps at both ends and a **lamp floating in the air** left of the porch (≈120–140, 800–840); `-r2b` has a ground strip edge to edge; all three are smaller in the frame.                                                                       | Doorway boxes I measured: `pk-door-end-b` **(276, 528, 340, 706)** (scale 80/178 = 0.449 → ≈ 403 × 316 s); `pk-door-end` **(266, 518, 322, 700)**. For Beng Mealea: take the sprite Preah Khan writes (`assets/sprites/props/doors/<pk>.png` and `<pk>-out.png`, kind `<pk>Door`/`<pk>DoorOut`) and make a green-gold morning twin the way `concepts/stages/koh-rong/scripts/kr_entry_door.py` made `bokor-out-dusk.png`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | No.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

## Cutting the end door

A sketch in the shape of `kr_door.py` and `bs_door.py` (both import `tools/side_doors.py` and run
with `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`):

```python
PICK = 'bm-door-end-b'
# the doorway: its dark runs from 376 (a dark-brown left jamb to 398, near black 400-430) and from
# row 532 to the sill at 690
DOORWAY = (376, 532, 432, 690)
# the bracket lamp is lit in the painting; the gate's lamp is lit in code when the Ap is beaten
FLAME = (558, 595, 572, 622)


def door():
    path = Path.home() / f'ComfyUI-Shared/output/beng-mealea/{PICK}_00001_.png'
    values = np.asarray(Image.open(path).convert('RGB')).copy()
    left, top, right, bottom = FLAME
    values[top:bottom, left:right] = WALL_SHADE  # sample the wall right of the lamp, e.g. (92, 70, 60)

    return side_doors.door('bm', None, DOORWAY, Image.fromarray(values))
```

Then `side_doors.save(sprite, side_doors.OUT / 'beng-mealea.png')` and the mirror to
`beng-mealea-out.png`, and a `DOORS` entry in `src/data/doors.js`:

```js
  // Beng Mealea's last standing gate, on the court's right shoulder
  // (concepts/stages/beng-mealea/scripts/bm_door.py)
  bengMealeaDoor: { file: 'beng-mealea', width: …, feetY: …, opening: [...], steps: [...] },
```

with the numbers the script prints; the mission spec says `endWall: 'bengMealeaDoor'`. If the R1
green take is ever wanted instead: flood the green (155,197,151, std ≈ 1) from the four corners to
(255,0,255) with a tolerance of ≈ 20, set rows ≥ 875 to magenta (as `kr_door.py`'s `GROUND_LINE`),
and use DOORWAY ≈ (395, 520, 451, 700).

## The start door, turned round and tinted

`src/data/missions/props-layout.js` picks the way in from `spec.entry` and a light key:

```js
const ENTRY_LIGHTS = {
  entryAtNight: 'NightOut',
  entryInMist: 'MistOut',
  entryAtDusk: 'DuskOut',
  entryAtDawn: 'DawnOut',
};
```

and `src/data/door-sprites.js` lists each tinted twin by hand:

```js
kohRongDoorDawnOut: { ...BY_KIND.kohRongDoorOut, file: 'doors/koh-rong-out-dawn.png' },
```

So Beng Mealea needs `entry: '<pk>DoorOut'` plus either `entryAtDawn: true` with a file
`<pk>-out-dawn.png` tinted green-gold (simplest, no code), or a new key `entryInMorning:
'MorningOut'`. Tint script: copy `kr_entry_door.py` (`SUN`, `SHADE`, `SHADOW_LUMA`), with a
green-gold sun near (245, 240, 190)/255 and a jade shade near (40, 86, 78). **Dependency**: Preah
Khan's door is not cut yet (its worktree has no `pk` door in `assets/sprites/props/doors/` and no
`DOORS` entry); until it is merged, use an existing `*Out` door as a stand-in.

## Code from Preah Khan that the rides lean on (read only, uncommitted there)

The Preah Khan worktree (`preah-khan-kampong-svay-ac5eb2`) is building the same kind of crossing:
a rope ferry `raft` kind (`build/understand/rides.md` section 2: `raft: { file: 'pk-raft.png',
width: 96, deckLeft: 2, topY: 20 }`) and poled raider boats. Its uncommitted `src/data/boats.js`
adds, per kind, `wreck`, `raceSpeed`, `crew`, `quiet` (no spray, its own `wake`) and `poled` (keeps
off the banks), with `wreckOf(kind)`; `src/sim/hazards/raider-boats.js` reads `poled`/`raceSpeed`,
`src/sim/brains/enemy/leap.js` lets raiders leap from a `quiet` deck. Beng Mealea's kinds would
then be:

```js
bmRaft: { file: 'bm-raft.png', width: 144, deckLeft: …, topY: … },          // ≈ 150 × 50 px
dugout: { file: 'bm-dugout.png', width: 88, deckLeft: …, topY: …, poled: true, quiet: true, wreck: 'dugoutWreck' },
dugoutWreck: { file: 'bm-dugout-wreck.png', width: 88, deckLeft: …, topY: … },
```

Risk to say to the user: missions 23 (Preah Khan) and 24 (Beng Mealea) both cross water on a
rope-ferry raft one after the other. The two rafts look alike (bamboo, a post at each end in
PK's, a pulley post in ours).

## The mocks: what to build toward

None is cut. Darkness numbers are the share of pixels under luminance 30; the user's target
(`concepts/stages/tile-reference/5-user-terrain.webp`) has 15 % (outlines and shade only) and a
mean luminance of 94, with warm brown and purple-brown stone (#7c6756, #b4714e, #4b3841), warm gold
(#deb966), teal sky (#386a79, #83c6d1) and bright yellow-green moss (#ecec84). Every mock below is
cooler, greener and less saturated than that: when building, push the moss highlights toward
yellow-green, keep warm amber lamp pools, hang roots and creepers under every ledge.

### Naga Causeway: R1 `bm-mock-causeway` (pick)

Takes: R1, `-r2`, `-r2b`. Both round-2 takes draw the moat **cut open like a fish tank** (columns
running down into a water section with lotus on the bed, dark earth wedges in both bottom
corners; 17–18 % near-black): wrong for a side scroller, the same failure Preah Khan rejected
(`pk-moat-water` R1). `-r2b` does have every story piece in the right order (bank, stair, rail,
lamp, pontoon between column tops, buffalo with egret, raider raft with stake fence), so it is a
good **order** reference.

R1, left to right (painting rows; 1 block ≈ 50 px at this scale, the hero ≈ 70 px):

- **Heights**: earth bank with warm laterite paving at **y≈527**, a short stair up to the
  causeway at **y≈477** on round columns standing in the water, the terrace at the right at
  **y≈417**, a stone beam across the second gap at **y≈380**, the bamboo pontoon down at
  **y≈545** between two column tops, the raiders' raft moored at **y≈590**. Six walk heights in
  one screen: copy that spread.
- **The rail**: the naga's body runs along the back of the causeway as a moss-topped balustrade
  with a carved band under it, and rears into the seven-hooded fan at the stair (behind the
  fight). The terrace has its own rail end at the right.
- **Life and story**: a buffalo wallowing with only its back and head out, an egret on a lotus
  leaf, cream lotus flowers on tall stems, two lit lamps on the raiders' raft, a stake fence on
  the raft, dark fern silhouettes across the bottom edge.
- **Far**: the whole temple across the water in pale mist-grey with towers and long galleries,
  on a low far bank; big trees frame the top corners (warm brown trunks, deep green crowns);
  reflections in jade water.
- **Colour**: blue-grey stone (#54575d, #313145) with moss tops (#718054), warm laterite and
  honey timber as the warm accents, jade water (#68b180, #407f5b), cream sky (#f6f1d1). 11 %
  near-black, mean luminance 98: the closest mock to the target's brightness.
- **Do not copy**: the black earth wedge in the bottom-left corner; the cream sky (plan: washed
  pale blue with cloud towers); the stone beam standing in for the old plank (the old span must be
  silver-grey timber); the raft's fence reading as a cage; laterite paving topped with grass on
  the causeway itself.

### Rubble Field: `bm-mock-field-r2` (pick)

Takes: R1, `-r2`, `-r2b`. R1 is flatter but its lower third is a **grid of identical square
blocks**, the library sits on the timber deck itself, and the scaffold carries a **ladder** on top.
`-r2b` has a **hanging rope with a loop from the derrick** (reads as a noose), big black areas
(32 % near-black) and a ladder ramp again.

`-r2`, left to right:

- **Heights** (five): the paved court under the boardwalk at **y≈670** (the hero fights here,
  between the posts), the honey-gold boardwalk on posts at **y≈545**, the gate path at
  **y≈470–500**, the terrace slab on four square pillars at **y≈380** with the library on it
  (balustered windows, arched doorway, a fern at each corner), the gallery wall's top at
  **y≈190**.
- **Left**: a small stone gate pavilion with a dark doorway and two lit lamps on poles at its
  foot.
- **Right**: a two-storey bamboo scaffold braced with crossed ropes, a short deck joining it to
  the boardwalk, a plank stack; lamps on the gallery's top.
- **Back**: giant trunks in warm brown, pale green-cream daylight between them brightest at the
  upper left: the leaf-filtered light the plan asks for.
- **Colour**: deep moss greens (#344d4e, #445c54, #5d7b62), pale straw lights (#d4d5a8), honey
  timber; 21 % near-black (under the deck and the bottom-left corner).
- **Copy**: the fight under the boards with posts every few blocks, the library on its terrace
  above the fight, the rope-braced scaffold, ferns and moss on every ledge, lamps at the gate.
- **Do not copy**: the boardwalk and court drawn with their **tops seen** (planks run into the
  picture); the grey stair drawn diagonally with its treads seen (the game's stair is 8 w steps);
  the plank ramp on the scaffold that reads as a **ladder**; stone pillars standing on the timber
  deck; the black bottom-left corner. From R1 take one thing: its silver-grey plank ramp on
  trestles is the right look for **old timber**.

### Gallery Roofs: R1 `bm-mock-roofs` (only take; usable)

- **Light**: the best warm-on-cool picture in the group: a warm gold-cream sky (#fbf0cd, #e1c687)
  brightest at the upper left with orange-gold haze behind the left tree, tops and crowns lit
  gold, faces in cool blue-grey shade (#22323d, #2b3e48). Copy this split.
- **Left to right**: a corbelled tower stump at the left edge; roof one at **y≈300** with the hero
  running and a **giant fig astride it**, its roots pouring down the roof's face; a broken bay with
  **silver-grey planks falling** into it; roof two at **y≈375** with a second fig astride, the
  raiders' **roof camp** (tarp lean-to, a low fence, crates) and a lit lamp on a pole; under both
  roofs the gallery wall with pillars and balustered windows; at the right a **heap of fallen
  blocks with a giant tree on it**.
- **Do not copy**: the gallery's inside painted dark navy (#162030; 17 % near-black): the plan's
  inside is mid-bright and cool (`bm-pass-back`); the roofs as flat walls of square blocks (they
  are curved stone roofs carved like tiles, at three heights); the fallen trunk lying on the
  gallery floor (it must bridge a roofless bay at roof height).

### The Passages: R1 `bm-mock-passages` (only take; weak)

- **Copy**: the row of rounded corbel stones along the top, square pillars with capitals, the
  back wall with balustered windows glowing pale green, warm lamps on bamboo poles, the low amber
  stake fence of the camp, a heap of fallen blocks under the first gap, and the **hoist at the
  right**: a honey-gold plank deck in a rope sling hanging in a shaft. Its slate blues (#6683a5,
  #4d698a) are the right palette for this zone.
- **Do not copy**: the vault's gaps as **huge flat white-cyan shapes** (#d7eae7, 14 % of the
  picture: they read as blank paper, not small gaps with shafts); the lower 40 % as a grid of
  identical square tiles; black behind the pillars (≈ 20 % near-black); no flooded stretch worth
  the name (a thin cyan line), no roots.

### The Fallen Sanctuary: R1 `bm-mock-heap` (only take; composition only)

- **Copy**: the **U of heaps**: heaps of fallen blocks rising high at both sides and behind, five
  giant **pale-trunked trees** (#778f8c) standing on top of the heaps with roots splayed over the
  blocks, against a deep teal sky with stars and fireflies; a level floor in the middle at
  **y≈670**; a left shoulder stepping up to **y≈445**; two pillar stumps with lintel caps as
  ledges at **y≈490**; two bamboo thickets on the floor; warm lamps on poles; the gate pavilion on
  the right shoulder at **y≈560** with a stair on its left.
- **Do not copy**: the darkness (mean luminance 54, the heaps nearly black #14222b, #070d11; the
  plan says mid-bright to the bottom edge); a **red L-frame with a bell hanging from it that reads
  as a gallows** (the hoist head must be the honey-gold head frame); the Ap painted as a **ghost
  woman with a white body** under her hair (she is a head and hair only); the leaning pillars
  painted as a bamboo A-frame lashed with red rope (they are two stone pillars); the grid floor.

### Over and under: R1 `bm-mock-section` (pick, weak)

Takes: R1, `-r2`, `-r2b` (all 1568 × 672).

- **R1** keeps the plan's colour split: the roof ridge at **y≈210** in warm gold (#cb9c5d,
  rounded roof stones) against cream sky and trees, the gallery below in cool blue (#385460,
  #253547) with pillars, fallen blocks, three **slanting shafts from the upper left**, three
  floor lamps, the bamboo scaffold at the left (X rope bracing) and the **hoist hanging on four
  ropes** at the right.
- `-r2` / `-r2b`: the roof is a flat green moss wall, the trunk lies along the walk as an
  obstacle, black grid-shaped shadows under the scaffold and the hoist, 22 % near-black. `-r2b`
  has the cleanest scaffold (two decks, rope ties, **no ladder**): use it as the scaffold's shape
  reference.
- **None** shows what the picture is for: the **same holes seen from both sides**. In every take
  the shafts start halfway down the wall instead of at a gap in the roof, no roots hang through,
  and the gallery's inside is near-black. R1 also shows the roof's top surface, a trunk sunk into
  black holes, a silver plank patch seen from above, a ladder on the scaffold and a grid floor.

## What the group is missing

1. **A raft fit to ship**: whole, flat, honey-gold planks on bamboo, a pulley **block** (every
   take paints an eight-spoke wheel that reads as a ship's helm or a dharma wheel), a rope
   through it, an unlit lamp, nothing painted below the waterline.
2. **A dugout with a light hull and a level deck line**; the only readable wreck is `-r2`'s.
3. **A flat hoist in honey-gold timber**: every flat take is all green bamboo; the honey-gold
   takes show the deck's top. Every gong has a black hole instead of a raised boss.
4. **A head frame** for the rim of the shaft (two legs, two sheaves on top): the gear sheet's
   piece is a drum winch. And **colour** on the whole gear sheet.
5. **A start door** cut by Preah Khan (dependency), and its green-gold twin.
6. **Mid-bright mocks of the Passages and the court**, and a section that joins the two levels
   by their holes, with roots hanging through. If the zone mocks are worth another pod hour,
   re-run those three with "the floors and walls mid-bright, no black, the gaps small, no grid
   of square tiles" said twice.
7. No painting here shows the **ferry stages** or the rope's ends (not in this group, but the
   raft needs them to read as a rope ferry).
