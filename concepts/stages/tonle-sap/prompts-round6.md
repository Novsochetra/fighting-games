# Tonle Sap, round 6: the Crocodile King's frames and four pieces made to match

27 Krea jobs in `scripts/batch19.json` (names `r6-…`), for what round 5 and the review of the whole
stage left open: the Crocodile King's animation, the fig's crown over Croc's Pool, a boardwalk tile
without its chevron, a sunk raider boat that is the sailing one, and a damaged gyrocopter that is
the real one. Run them on the RunPod pod as round 5 was:
`COMFY_URL=https://<pod>-8188.proxy.runpod.net python3 scripts/gen.py scripts/batch19.json`, then
`python3 scripts/fetch.py batch19`. Run `scripts/batch19-test.json` first: its three jobs, the
crocodile standing on two seeds and his first crawl step, show whether the whole animal fits and is
round 5's, before the other twenty-four are spent.

Painted on the pod on 2026-12-02; what came out is in "Results" at the end, and the keepers are cut by
`tools/tonle_sap_round6.py` into `game-size/r6/`. Every "pass" below says what was looked for.

The rules of rounds 4 and 5 hold: paint it lit and tint it in code (no keyed job says "night"), one
thing in every frame, and Krea's pink set to the key colour before `painting_layers.py key`. No job
this round paints light, so none sits on black. The three tile jobs are whole paintings like
`ground2`, with no `magenta`.

Sizes on the pod: a `21:9` painting is 1600×688 and a `16:9` one 1400×784. "At ×2" is the fighters'
density, the sheet's pixels twice the game's.

## What the art we have says

Measured with PIL from the PNGs named, not guessed.

### The crocodile round 5 drew

From `game-size/r5/r5-croc-poses-a.png`, `-b`, `-c` and `r5-croc-bite.png`. Round 6 must draw this
animal, so every crocodile prompt starts with round 5's own words for it and then names what Krea
painted from them.

| Feature                 | What is painted                                                                                                     | Colour                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Head and flanks         | dark khaki-olive                                                                                                    | `#6c540c`, `#604800`            |
| Back and tail           | dark bronze-brown armour plates, one row of big pointed scutes from neck to tail tip, near-black between the plates | `#3c240c`, `#48240c`; `#0c0c18` |
| Glints on the plates    | burnt orange                                                                                                        | `#90300c` to `#a8600c`          |
| Lower jaw and throat    | pale cream, the strongest light shape on him                                                                        | `#e4cc9c`, `#f0d8a8`            |
| Belly                   | cream plates in `-c`, a dusty tan in `-a` and `-b`                                                                  | `#d8b484`; `#a88454`            |
| Front legs              | a broad bright gold band on the near wrist, a duller copper one on the far wrist                                    | `#e4a800`; `#c06c0c`            |
| Eye                     | small, golden-amber, a black slit, under a heavy brow                                                               | `#facd01`, `#b06e08`            |
| Teeth and claws         | ivory, the teeth showing along the shut jaw                                                                         | `#fcf0cc`                       |
| Mouth (open, `-c` only) | dark red to salmon                                                                                                  | `#9c6054`                       |
| Top edges               | pale sky-blue rim light on the scutes and the snout                                                                 | `#84d8fc`                       |
| Crown, scars            | none                                                                                                                |                                 |
| Facing                  | right, strict side view                                                                                             |                                 |

His build is long and low. The one animal drawn whole is about 750 px long and 185 px high at the
back in the 0.96 cut, with its tail raised; the head is a quarter of the length, the legs short and
thick, the belly just off the ground.

Three things about those sheets decide this round:

- **A row of four cells cannot hold him.** A cell of a `21:9` row of four is 400 px wide and Krea
  draws him about 780 long, so each cell got his front half: four heads in `-a`, three in the bite,
  four in `-c` (where the water hides the rest). The only whole crocodile is in `-b`, top left, and
  it runs over two cells. Round 6 asks for one animal a painting, or two.
- **Round 5 was cut two to three times too big.** At 0.96 a head alone is 230 to 300 px long. A
  192×80 frame holds the whole animal 180 px long, so at ×2 the head is about 90. Round 6 is cut at
  about 0.26 (one a painting) or 0.5 (two), and `-c`'s dive, rise, roll and swim must be cut again
  to the same head length before they sit beside the new frames. The rise is then taller than 80 px:
  its frame is its own, the bottom under the swell.
- **The words carry the design, not the seed.** Three sheets on three seeds (2501 to 2503) drew one
  crocodile from one phrase, and round 4's two seeds of one prompt came out nearly the same picture.
  The hues still wander (`-b` is more orange, `-c` more yellow), so every frame is folded to one
  palette.

The boss sheets of rounds 1 to 3 (`boss2.png`, `boss-poses2` to `4`, `boss-rise.png`) are another
animal: bright green, yellow belly, turned three-quarters toward us. They do not mix with these.

### The four pieces to match

- **Fig, `assets/backdrops/tonle-sap/pool-near.png` (360×216).** The crown is a band on rows 42 to
  60, columns 137 to 307: 170 px wide and 18 rows tall. The trunk reaches it at columns 190 to 220,
  rows 56 to 62, leaning right, with one limb out to column 257. Leaves `#1b293d`, `#1d3141`,
  `#233f46`, `#30595b`, mid `#51708c`, moonlit tops `#89a8ad` and `#b2c6c0`, shadow `#0f0a13`; limbs
  dark red-brown `#3d1a27`, `#45232c`; trunk orange-tan `#c68a52`, `#b97648`, `#7e4e3c`, highlight
  `#edcc83`. The fig is `r4-forest-shrine` at 0.1875 of its painting (0.25, then 0.75 in the strip),
  with no night tint: its colours are the painting's own. That painting ran the crown off its top
  edge, which is why the strip has only a band.
- **Boardwalk, `assets/backdrops/tonle-sap/ground.png` (137×72).** Rows 0 to 1 far water, 2 to 12
  the deck's top (grey `#6d6564` at the back to `#827d78` at the front), 13 to 15 the plank ends
  (`#2f2724`), 16 to 17 shadow, 18 to 25 the beam (`#372924` to `#4d3932`), then pilings and water
  (`#0d2928`, `#255142`, `#2f5d66`) with the water line at rows 55 to 57. A plank is 9 to 10 px
  wide. The tile is the whole width of one painting (`ground2`, at 0.1), so the painting's one
  vanishing point comes round every 137 px: the gap at column 68 is upright and the gaps at the ends
  lean up to 7 px over the deck's 11 rows. The four pilings, 10 to 11 px wide, are centred on
  columns 11, 48, 86 and 125: 37 to 39 px apart inside the tile and 23 across the seam.
- **Engine boat, `assets/sprites/boats/speedboat.png` (140×56), facing right.** Hull on columns 16
  to 139, rows 36 to 53: about 120×18, seven times as long as deep, chestnut planks (`#492417`,
  `#50291b`, lights `#824826`; `#693316` and `#7f5136` before the night tint). A grey iron rail
  along its top (`#84899f`, `#434857`) and two riveted iron patches on its side, at columns 49 to 60
  and 79 to 97. The bow rises to a point at column 139, row 32, capped pale grey. The front two
  thirds are bare deck. At the stern: a dark iron engine like a round-topped drum with pale ribs
  (columns 18 to 40, rows 18 to 36), a bent pipe behind it, a pole down to a three-blade propeller
  at columns 0 to 5, and a thin mast at column 40 from row 0 with a ragged black flag flying back
  over the engine (columns 18 to 40, rows 4 to 15). No stripes, cabin or windscreen.
  `speedboat-wreck.png` has a twin-port engine, a lighter orange hull (`#915d32`), a blue-grey rail
  (`#5f718e`) and no flag, mast or propeller.
- **Gyrocopter, `assets/sprites/lake/gyro.png` (3 × 72×62), facing right.** Cut from
  `game-size/pod-gyro.png` (batch 15, seed 2302, painted on the pod facing left) at 1.6 and
  mirrored; each machine is only 44×38 px in that file. An open cage of dark brown struts and grey
  iron round one seat, no closed hull, no engine showing. The pilot sits upright, a bright red krama
  round his head and neck (`#761018` in the source). A small pale blue windscreen at the nose. At
  the back a pale cream canvas fin shaped like a rounded leaf (`#dec19a`, `#f1d4a6`) with a brown
  patch in its middle. Under the cage a round brown rope net of bombs with a small dark wheel on
  each side. On a short mast a thin two-blade grey rotor with rusty tips, as wide as the machine.
  The body is 57 px from nose to fin and sits in rows 22 to 61; the rotor is in rows 0 to 21, and
  `steady_body` keeps one body under all three rotors. `r5-gyro-hit-match` drew a closed riveted
  hull, a pilot with a large head, an engine and wheels on legs.

## The Crocodile King: keeping him one animal

Krea has no reference image and cannot hold a design across small steps. What it can do, from round
5: repeat one animal from one phrase, and repeat one pose across the cells of a sheet. The 17
crocodile jobs are built on that.

1. **One animal a painting, or two. Never four.** He then fits whole, snout to tail tip, with the
   tail asked straight and level, so code can sway it.
2. **The same words in every job.** The design (round 5's phrase, then the measured features), the
   framing and the style are one block, identical in all 17; only the pose clause differs.
   `batch19.json` was generated from one copy of each block.
3. **The same seed for the twelve singles (2602).** With the noise and four fifths of the words
   shared, a change of pose should move the animal and little else. `r6-croc-stand-b` is the master
   on seed 2601: run the two masters first and compare them (see "Before running").
4. **Tested on the pod (2026-12-02).** The first test ran on 2601 for the singles: seed 2601 drew
   the crocodile too big, his tail off the picture's left edge in `stand` and `crawl-a`, and 2602
   ran his tail tip against the edge. Asked to keep him to two thirds of the picture's width with a
   wide margin each side, all three came back whole, on both seeds, and `stand` and `crawl-a` on
   2602 the same size and design. So 2602 is the shared seed and every single carries that framing
   clause. The crawl on 2602 moves its legs only a little: the code-built crawl matters.
5. **Poses, not steps.** Each frame is named by where the legs, head, jaws and tail are, and each
   differs from the next by something that reads at 192 px. Nothing is asked "a little further".
6. **Two frames in one painting where they should be nearly the same picture.** Krea copies a pose
   across cells: that ruined round 5's crawl and is what the bite wants (the lunge with jaws open,
   the same lunge with jaws shut). The crawl, the tail and the knock-out get a pair too, as their
   second take.
7. **The cut makes them one size and one palette.** One scale for all the singles, taken from the
   master (360 px long at ×2). Every other sheet is scaled until its head is the master's length.
   Every frame is folded to the master's 32 colours, set with its feet on row 150 of a 384×160 cell,
   and outlined. Within one action take both frames from one take, the singles or the pair, not one
   of each.
8. **One gamble.** `r6-croc-parts` asks for him in six loose parts. If it comes, legs, jaw and tail
   are turned in code and nothing can drift.

If the keys still do not hold: the heroes' runs were animated from one frame with PixelLab's
PixMiniMax (`assets/sprites/heroes/README.md`), and the master could be too. The earlier batches'
`init` and `denoise` (image to image, on the Mac) are not used here: both tries on the boat, at 0.7
and 0.72, drew another boat.

### What Krea draws and what code makes

| Animation        | Frames | From Krea                                     | Made in code                                                                                                                                                                                                    |
| ---------------- | ------ | --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Idle             | 4      | the master, `r6-croc-stand`                   | breathing: the rows of the body above the belly line stretched by 0, 1, 2 and 1 px at ×2, feet fixed, head and tail riding up with it; a blink of two dark pixels now and then                                  |
| Crawl            | 8      | `crawl-a`, `crawl-b`, the master              | the order a, master, b, master; each shown twice, the second time 1 px lower with the tail (the columns behind the hip) sheared 2 px up or down. Krea gives three keys; a true 8-step crawl needs the parts kit |
| Bite             | 5      | `bite-1`, `bite-2`, `bite-3`                  | master, wind-up held as the tell, the lunge moved forward by code with the bite flash, the snap, master                                                                                                         |
| Tail sweep       | 4      | `tail-1`, `tail-2`                            | master, wind-up held, the strike under the swoosh of `r5-croc-fx`, master                                                                                                                                       |
| Hurt             | 2      | nothing needed (`r6-croc-hurt` is an upgrade) | the master flashed white and shoved back 4 px with its front squashed 2 px, then tinted and 2 px back                                                                                                           |
| Knocked out      | 3      | `ko-1`, `ko-2`                                | the third frame is `ko-2` settled 2 px lower                                                                                                                                                                    |
| Dive, rise, swim | 1 each | round 5, `r5-croc-poses-c`                    | cut again to the master's head length; behind `pool-water`                                                                                                                                                      |
| Death roll       | 1      | round 5, `r5-croc-poses-c` frame 3            | spun in code with the spray ring                                                                                                                                                                                |

## The jobs

For each: what it is for, the painting, the size in the game and the cut, what a pass looks like,
wording to try if it drifts, and the prompt as it stands in `batch19.json` (the runner adds the
magenta ground's words to a job marked `"magenta": true`).

### The Crocodile King: one animal a painting (seed 2602)

#### `r6-croc-stand`

- **For:** the master. Idle (breathing made in code), the middle frame of the crawl, hurt (flash and
  recoil in code), the palette and the scale every other crocodile frame is folded and sized to.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the whole animal inside the painting with magenta all round, tail straight and level,
  strict side view (one eye, the tail not curling toward us), the colours of the table above, no
  crown. Judge it beside `game-size/r5/r5-croc-poses-c.png`: the same head.
- **If it drifts:** the tail is cut by the edge: put "with a wide margin, the animal only two thirds
  of the picture's width" after "alone in the picture". The tail curls toward the viewer: add "drawn
  flat like a cut-out, the tail a straight strip". Another crocodile (bright green, yellow belly):
  cut the prompt back to round 5's own words, dropping from "a dark khaki-olive head" to "short
  thick legs".

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, standing still on all four legs with its jaws shut, its legs straight down under its shoulders and hips, its belly just clear of the ground, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-stand-b`

- **For:** the same prompt on another seed: a spare master, and the test of how much the seed
  matters. Run it with `r6-croc-stand` before the rest.
- **Painting:** `21:9`, seed 2601, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game; as
  `r6-croc-stand`
- **Pass:** as `r6-croc-stand`. If the two are nearly one picture, the words carry the design and
  the singles will match on any seed; if they differ, the seed matters and the singles' shared seed
  is doing real work.
- **If it drifts:** if this one is the better master, change `2602` to `2601` in every other single
  before running them.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, standing still on all four legs with its jaws shut, its legs straight down under its shoulders and hips, its belly just clear of the ground, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-crawl-a`

- **For:** crawl, key 1: the wide stride.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the same animal as the master with the near front foot clearly ahead of the shoulder and
  the near hind foot clearly behind the hip: the two near feet farther apart than in the master by
  enough to read at game size.
- **If it drifts:** the legs do not move (round 5's failure): say it as a walk cycle, "walk cycle
  contact pose, front leg forward, hind leg back", or use the pair. Last resort: the parts kit, the
  legs turned in code.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, crawling in a wide stride with its jaws shut, its near front leg reached far forward and its near hind leg stretched far back behind its hip, its belly just clear of the ground, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-crawl-b`

- **For:** crawl, key 2: the legs gathered.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the two near feet close together under the belly, clearly unlike `crawl-a`; body, head
  and tail where the master has them.
- **If it drifts:** as `r6-croc-crawl-a`, with "walk cycle passing pose, the near legs crossing
  under the belly".

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, crawling with its legs gathered and its jaws shut, its near front leg pushed far back under its chest and its near hind leg stepped far forward under its belly so the two near feet almost touch, its belly just clear of the ground, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-bite-1`

- **For:** bite, wind-up: the tell before the lunge, held 20–30 ticks.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the whole body, weight back, head high and drawn back, jaws a little open: a silhouette
  a player reads as "about to strike", unlike the idle.
- **If it drifts:** it only opens its mouth where it stands: "rearing its head and chest up off the
  ground, front feet lifted, about to strike down".

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, coiled to strike, its body pulled back and crouched low over bent hind legs, its head lifted high and drawn back above its shoulders, its jaws opened a little so the front teeth show, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-bite-2`

- **For:** bite, the lunge with the jaws wide: the hit frame. Code moves it forward as it shows.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the whole body stretched long and low, jaws open at least 40° with teeth and a dark red
  mouth, the snout the farthest point right. Its length may pass 360 px: keep the scale, widen the
  frame.
- **If it drifts:** the jaws stay shut (round 5 twice): move the jaws to the front, "its jaws gaping
  wide open like scissors, lunging forward", or take frame 1 of `r6-croc-bite-pair`. The mouth keys
  out: its red was painted pink, so say "deep crimson mouth".

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, lunging forward in a bite, its whole body stretched out long, low and level, both front feet thrown forward off the ground, its head thrust far forward with the jaws gaping wide open like scissors, rows of ivory teeth and a dark red mouth, its long thick tail straight out behind it, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-bite-3`

- **For:** bite, the snap: jaws shut at the end of the lunge, then back to the master.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the same stretch as `bite-2`, chin down, jaws shut.
- **If it drifts:** it stands up again: use frame 2 of `r6-croc-bite-pair`, which is the lunge with
  only the jaws changed.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, at the end of a bite lunge, its whole body stretched out long and flat with its chest and chin down on the ground, its front legs stretched forward, its jaws clamped tight shut, its long thick tail straight out behind it, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-tail-1`

- **For:** tail sweep, wind-up: the tail raised. Round 5 drew this once by chance
  (`r5-croc-poses-b`, top left).
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game, up
  to 150 px tall at ×2 with the tail up; `key` at the one scale that makes `r6-croc-stand` 360 px
  from snout tip to tail tip (about 0.26; the same number for all twelve singles), feet on row 150
  of a 384×160 cell, fold to the master's palette, outline, night tint 0.4
- **Pass:** the tail lifted clear over the back in one curve, the body and head as the master.
- **If it drifts:** the tail stays down: "its tail raised high like a scorpion's". Or cut the round
  5 one (it is whole) at the master's head length.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, winding up a tail strike, braced on all four legs with its head held low and its jaws shut, its long thick tail lifted high behind it and curled up and back in an S, the tail tip higher than its back, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-tail-2`

- **For:** tail sweep, the strike: the tail swung round to the front, under the swoosh already in
  `r5-croc-fx`.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** the tail low and in front of the forefeet, the tip past the snout; the body bent, still
  read from the side.
- **If it drifts:** it draws the animal from above, or curled like a sleeping cat: drop this frame.
  The sweep is then `tail-1`, the master turned to face away, and the swoosh.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, striking with its tail, its body bent round in a tight curve and its long thick tail swung forward low along the ground, the tail lying in front of its front feet with its tip pointing right past its snout, its head low and its jaws shut, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-hurt`

- **For:** hurt, a real flinch. Optional: code makes hurt from the master (see the table), and Krea
  failed this pose twice (`boss-poses4`, `r5-croc-poses-b`).
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** head thrown up and back, jaws open, front feet off the ground: unlike the bite's wind-up
  because the jaws are wide and the eye is shut.
- **If it drifts:** none: keep the code hurt.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, flinching from a heavy blow, its head and neck thrown up and back, its jaws open wide in a roar of pain, its eye squeezed shut, both front feet lifted off the ground, its weight rocked back onto its hind legs, its long thick tail held straight out behind it low and level, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its feet on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-ko-1`

- **For:** knocked out, frame 1: going over.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** half on its side, cream belly showing toward us, near legs off the ground.
- **If it drifts:** it lies calm on its belly (as `boss-poses4` did): skip it and go from hurt
  straight to `ko-2`, turning the master 20° in code for one frame.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, knocked out and toppling over, rolled half onto its side with its pale cream belly turned toward the viewer, its two near legs lifted and hanging limp, its head dropped flat on the ground with the jaws hanging open and the eye shut, its long thick tail limp on the ground behind it, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, lying on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-ko-2`

- **For:** knocked out, frame 2: belly up. Frame 3 is this one settled 2 px lower in code.
- **Painting:** `21:9`, seed 2602, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game;
  `key` at the one scale that makes `r6-croc-stand` 360 px from snout tip to tail tip (about 0.26;
  the same number for all twelve singles), feet on row 150 of a 384×160 cell, fold to the master's
  palette, outline, night tint 0.4
- **Pass:** on its back, the cream belly the top line, legs in the air, head upside down, tail flat:
  the whole animal, on the raft's line.
- **If it drifts:** the belly-up pose comes side-on but cut in half: round 5's roll
  (`r5-croc-poses-c`, frame 3) is the same pose, front half only; use it behind the swell instead of
  on the raft.

```text
pixel art boss sprite, one huge Cambodian crocodile king alone in the picture, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, knocked out flat on its back, its pale cream belly plates on top, all four short legs sticking up in the air with the feet curled, its head upside down on the ground with the jaws hanging open and the eye shut, its long thick tail lying limp and straight on the ground behind it, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, lying on one flat level line, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

### The Crocodile King: two frames a painting (the second take of each action)

#### `r6-croc-crawl-pair`

- **For:** both crawl keys in one painting, so they share one light and one palette.
- **Painting:** `21:9`, seed 2603, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game, two
  cells of 800×688 in the painting; `key` at about 0.5, then scaled so the head is as long as the
  master's (about 90 px at ×2); cut in halves, feet on row 150 of a 384×160 cell, fold to the
  master's palette, outline, night tint 0.4
- **Pass:** two whole animals that never touch, the legs clearly apart in one and gathered in the
  other.
- **If it drifts:** the two frames are one pose twice (round 5's `poses-a`): keep the singles. One
  animal runs over the middle: add "a clear empty gap one head wide between them".

```text
pixel art boss sprite sheet, 2 frames side by side in one row of same size cells, the same huge Cambodian crocodile king in both frames, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, the whole body in both frames: frame 1 crawling in a wide stride, its near front leg reached far forward and its near hind leg stretched far back behind its hip; frame 2 crawling with its legs gathered, its near front leg pushed far back under its chest and its near hind leg stepped far forward under its belly so the two near feet almost touch; in both frames the jaws shut, the belly just clear of the ground and the long thick tail held straight out behind, low and level; a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, each crocodile whole from snout tip to tail tip inside its own half of the picture, the same size in both, a wide empty gap between them, never touching, the feet on one flat level line along the bottom of both frames, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-bite-pair`

- **For:** the lunge with the jaws open and the same lunge with the jaws shut. Krea repeats a pose
  across cells, which is what these two frames want.
- **Painting:** `21:9`, seed 2604, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game, two
  cells of 800×688 in the painting; `key` at about 0.5, then scaled so the head is as long as the
  master's (about 90 px at ×2); cut in halves, feet on row 150 of a 384×160 cell, fold to the
  master's palette, outline, night tint 0.4
- **Pass:** two whole animals in one stretch, differing only in the jaws.
- **If it drifts:** both jaws shut: swap the order, shut first and open second, or open the first
  with "roaring".

```text
pixel art boss sprite sheet, 2 frames side by side in one row of same size cells, the same huge Cambodian crocodile king in both frames, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, the whole body in both frames: frame 1 lunging forward in a bite, its whole body stretched out long, low and level, both front feet thrown forward off the ground, its head thrust far forward with the jaws gaping wide open like scissors, rows of ivory teeth and a dark red mouth; frame 2 exactly the same stretched-out lunge with nothing changed but the jaws, now clamped tight shut; in both frames the long thick tail straight out behind; a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, each crocodile whole from snout tip to tail tip inside its own half of the picture, the same size in both, a wide empty gap between them, never touching, the feet on one flat level line along the bottom of both frames, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-tail-pair`

- **For:** tail raised and tail swung forward in one painting.
- **Painting:** `21:9`, seed 2605, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game, two
  cells of 800×688 in the painting; `key` at about 0.5, then scaled so the head is as long as the
  master's (about 90 px at ×2); cut in halves, feet on row 150 of a 384×160 cell, fold to the
  master's palette, outline, night tint 0.4
- **Pass:** as the two tail singles, one palette.
- **If it drifts:** as `r6-croc-tail-2`.

```text
pixel art boss sprite sheet, 2 frames side by side in one row of same size cells, the same huge Cambodian crocodile king in both frames, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, the whole body in both frames: frame 1 winding up a tail strike, braced on all four legs with its head low, its long thick tail lifted high behind it and curled up and back in an S, the tail tip higher than its back; frame 2 striking, its body bent round in a tight curve and its long thick tail swung forward low along the ground, lying in front of its front feet with the tip pointing right past its snout; jaws shut in both; a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, each crocodile whole from snout tip to tail tip inside its own half of the picture, the same size in both, a wide empty gap between them, never touching, the feet on one flat level line along the bottom of both frames, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-ko-pair`

- **For:** toppling and belly up in one painting.
- **Painting:** `21:9`, seed 2606, background flat magenta (`"magenta": true`)
- **Game size and cut:** 192×80 frame at ×2 (384×160 cell), the animal 180 px long in the game, two
  cells of 800×688 in the painting; `key` at about 0.5, then scaled so the head is as long as the
  master's (about 90 px at ×2); cut in halves, feet on row 150 of a 384×160 cell, fold to the
  master's palette, outline, night tint 0.4
- **Pass:** as the two knocked-out singles, one palette.
- **If it drifts:** as `r6-croc-ko-1`.

```text
pixel art boss sprite sheet, 2 frames side by side in one row of same size cells, the same huge Cambodian crocodile king in both frames, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, the whole body in both frames: frame 1 knocked out and toppling over, rolled half onto its side with its pale cream belly turned toward the viewer, its two near legs lifted and hanging limp, its head dropped flat on the ground; frame 2 flat on its back, its pale cream belly plates on top, all four short legs sticking up in the air with the feet curled, its head upside down on the ground; in both frames the jaws hanging open, the eye shut and the long thick tail limp on the ground behind; a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, each crocodile whole from snout tip to tail tip inside its own half of the picture, the same size in both, a wide empty gap between them, never touching, both lying on one flat level line along the bottom, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

#### `r6-croc-parts`

- **For:** a gamble worth one job: the animal in six loose parts. If it comes, the crawl (legs
  turned at the shoulder and hip), the bite (the lower jaw turned) and the tail are moved in code
  and cannot drift.
- **Painting:** `16:9`, seed 2607, background flat magenta (`"magenta": true`)
- **Game size and cut:** parts sized to the master: the head about 90 px long at ×2; `key` at about
  0.4, then scaled so the head is the master's length; `pieces`, one file a part, fold to the
  master's palette
- **Pass:** six parts that do not touch, each whole, the body with clean round ends where the head,
  tail and legs join, all lit from the same side.
- **If it drifts:** it draws six whole crocodiles, or a skeleton: drop it. Nothing else depends on
  it.

```text
pixel art game asset sheet, the cut-out body parts of one huge Cambodian crocodile king laid out apart like a paper puppet kit, olive-green and dark bronze armoured scales, pale cream belly, gold bands on its front legs, no crown, long and low, straight side view facing right, six separate parts with wide empty gaps between them: the head with the upper jaw and the eye, the lower jaw alone with its teeth, the long body with no head, no legs and no tail, the long thick tail alone, one front leg with a broad gold band round its wrist, one hind leg, every part in straight side view facing right and drawn at the same scale as if taken off one animal, the parts never touch or overlap, a dark khaki-olive head and flanks, dark bronze-brown armour plates with one row of big pointed scutes from its neck to its tail tip, a pale cream lower jaw and throat, a broad bright gold band round its near wrist and a dull copper one round the far wrist, a small golden-amber eye with a black slit pupil, ivory teeth and claws, the head a quarter of its whole length, short thick legs, no ground, no shadow, no water, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, rich colours, dark outlines
```

### The fig's crown over Croc's Pool

#### `r6-fig-crown`

- **For:** the crown laid over the thin band of leaves on `pool-near.png`'s fig, behind the fight
  (parallax 0.45).
- **Painting:** `21:9`, seed 2608, background flat magenta (`"magenta": true`)
- **Game size and cut:** about 225×65 px on the 360×216 layer: rows 2–66, columns 110–335, its trunk
  stub on the trunk at columns 190–220, rows 56–62; `key 0.1875`, the scale the fig itself was cut
  at (`r4-forest-shrine` at 0.25, then 0.75 in the strip), so the leaves are the same size; trim the
  stub; no night tint (the strip's fig has none), fold to `pool-near.png`'s own colours
- **Pass:** a wide low dome, ragged all along its top, magenta keyed clean above it, no pink holes
  inside, leaves in the strip's teal and steel blue with pale tops, limbs the dark red-brown of the
  fig's branches.
- **If it drifts:** it paints a whole tree, or a round bush: use `-b` and cut the trunk off. Holes
  in the crown: fill them with `#0f0a13` in the cut. Green daylight leaves (as `forest-far` did):
  add "in cold blue moonlight, no warm light".

```text
pixel art game background piece, straight side view, only the leafy crown of one huge old strangler fig tree floating alone in the middle of the picture, a wide low dome of dense leaf clumps about three and a half times as wide as it is tall, filling three quarters of the width and the middle half of the height, its top edge ragged and uneven with tufts of leaves and a few bare twig tips sticking up, thick dark red-brown limbs forking up and out through the leaves and showing along the underside, a short stub of the thick warm orange-tan trunk coming down out of the underside a little left of the middle and cut off flat, a few thin strands of hanging moss and vines under the right side, deep teal and dark blue-green leaves drawn as small separate leaf shapes in clumps, steel-blue mid tones, pale blue-white moonlit tops on every clump, near-black shadow filling the gaps between the clumps so no background shows through the crown, empty flat background above and below the crown, rich colours, clear readable details, dark outlines
```

#### `r6-fig-crown-b`

- **For:** the same crown with its upper trunk and limbs, for a joint with more of the tree to
  choose from.
- **Painting:** `16:9`, seed 2609, background flat magenta (`"magenta": true`)
- **Game size and cut:** the crown about 235×70 px on the layer; the trunk cut where it meets the
  strip's, near row 62; `key 0.1875`, crop the trunk at the joint, no night tint, fold to
  `pool-near.png`'s colours
- **Pass:** as `r6-fig-crown`; the trunk leans right like the strip's and is its orange-tan.
- **If it drifts:** the trunk is grey or green: keep only the crown, above the fork.

```text
pixel art game background set piece, straight side view, the top half of one huge old strangler fig tree, its thick warm orange-tan trunk with pale ropy roots rising from the bottom edge where it is cut off flat, leaning a little to the right and forking into heavy dark red-brown limbs that spread wide to both sides, the limbs carrying a broad low dome of dense leaf clumps across nearly the full width, its top edge ragged and uneven with tufts of leaves and a few bare twig tips sticking up and empty flat background above it, hanging moss and thin vines from the limbs on the right, deep teal and dark blue-green leaves drawn as small separate leaf shapes in clumps, steel-blue mid tones, pale blue-white moonlit tops on every clump, near-black shadow filling the gaps between the clumps so no background shows through the crown, warm brown bark with pale blue moonlight on the top edges, rich colours, clear readable details, dark outlines
```

### The boardwalk tile

#### `r6-boardwalk-straight`

- **For:** the road of the Stilt Village and the market's boardwalk, with crosswise planks and no
  vanishing point.
- **Painting:** `21:9`, seed 2610, background none: painted to the edges, not keyed
- **Game size and cut:** 137×72 like `ground.png` (the deck's top 11 rows, plank ends 3, shadow 2,
  beam 8, then pilings and water); not keyed. Scale 0.105 (1600×688 becomes 168×72), then `tile`
  over four piling gaps (about 134 px, `min_width` 130), 32 colours, and the result scaled to 137
  wide if the road needs that width; tint to `ground.png`'s colours; print the first full row for
  `groundTop`
- **Pass:** three tiles side by side at 1× and 3× show no V and no pair of pilings: every plank gap
  is within 1 px of upright from the deck's back to its front, and the pilings are one pitch apart,
  the seam included.
- **If it drifts:** the planks fan out again: `-long` cannot fan. Or build it from `ground.png`
  itself, with no new art: its plank between columns 59 and 68 is upright, repeat it across, and
  copy the piling at columns 44–53 every 34.25 px.

```text
pixel art side-scrolling game ground tile, a flat orthographic front view like a 2D platform game tile set, no perspective and no vanishing point anywhere, a wooden boardwalk on stilts over dark water running level across the full width, the deck touching the top edge of the picture: at the top a band of deck planks laid crosswise, about seventeen planks all the same width, every gap between two planks a straight vertical dark line, all the gaps parallel and evenly spaced like piano keys, weathered silver-grey wet wood, under the deck a thin dark shadow line and then one heavy dark brown beam running level from edge to edge, the deck and the beam together filling the top third of the picture, under the beam five thick round grey-brown wooden pilings standing straight down into the water, all the same width, the gap between every two pilings exactly the same, and half a gap between the first piling and the left edge and between the last piling and the right edge, no diagonal braces, no second row of posts behind, dark teal-green water with small ripples below, everything the same all the way across so the strip repeats sideways, no sky, no buildings, no characters
```

#### `r6-boardwalk-long`

- **For:** the same boardwalk with boards running along it: only level lines, so nothing can
  converge.
- **Painting:** `21:9`, seed 2611, background none: painted to the edges, not keyed
- **Game size and cut:** 137×72 like `ground.png` (the deck's top 11 rows, plank ends 3, shadow 2,
  beam 8, then pilings and water); not keyed. Scale 0.105 (1600×688 becomes 168×72), then `tile`
  over four piling gaps (about 134 px, `min_width` 130), 32 colours, and the result scaled to 137
  wide if the road needs that width; tint to `ground.png`'s colours; print the first full row for
  `groundTop`
- **Pass:** level board lines that meet across the seam (cut where no end joint falls), pilings one
  pitch apart.
- **If it drifts:** it reads as a wall, not a floor: keep its beam and pilings and lay `-straight`'s
  deck band on top.

```text
pixel art side-scrolling game ground tile, a flat orthographic front view like a 2D platform game tile set, no perspective and no vanishing point anywhere, a wooden boardwalk on stilts over dark water running level across the full width, the deck touching the top edge of the picture: at the top a band of deck made of long boards running lengthwise from the left edge to the right edge, so the deck shows only five straight level horizontal board lines with a few short staggered end joints and small nail heads, no crosswise planks, weathered silver-grey wet wood, under the deck a thin dark shadow line and then one heavy dark brown beam running level from edge to edge, the deck and the beam together filling the top third of the picture, under the beam five thick round grey-brown wooden pilings standing straight down into the water, all the same width, the gap between every two pilings exactly the same, and half a gap between the first piling and the left edge and between the last piling and the right edge, no diagonal braces, no second row of posts behind, dark teal-green water with small ripples below, everything the same all the way across so the strip repeats sideways, no sky, no buildings, no characters
```

#### `r6-boardwalk-slant`

- **For:** the same with every plank gap leaning the same way: depth without a vanishing point.
- **Painting:** `21:9`, seed 2612, background none: painted to the edges, not keyed
- **Game size and cut:** 137×72 like `ground.png` (the deck's top 11 rows, plank ends 3, shadow 2,
  beam 8, then pilings and water); not keyed. Scale 0.105 (1600×688 becomes 168×72), then `tile`
  over four piling gaps (about 134 px, `min_width` 130), 32 colours, and the result scaled to 137
  wide if the road needs that width; tint to `ground.png`'s colours; print the first full row for
  `groundTop`
- **Pass:** every gap at one angle; the tile is cut along the slant's period so the lines run on
  across the seam.
- **If it drifts:** the lean changes across the picture: drop it for `-straight`.

```text
pixel art side-scrolling game ground tile, a flat orthographic front view like a 2D platform game tile set, no perspective and no vanishing point anywhere, a wooden boardwalk on stilts over dark water running level across the full width, the deck touching the top edge of the picture: at the top a band of deck planks laid crosswise, about seventeen planks all the same width, every gap between two planks a straight dark line leaning to the right at the same steep angle, all the gaps parallel and evenly spaced like a row of italic strokes, none of them fanning out or meeting, weathered silver-grey wet wood, under the deck a thin dark shadow line and then one heavy dark brown beam running level from edge to edge, the deck and the beam together filling the top third of the picture, under the beam five thick round grey-brown wooden pilings standing straight down into the water, all the same width, the gap between every two pilings exactly the same, and half a gap between the first piling and the left edge and between the last piling and the right edge, no diagonal braces, no second row of posts behind, dark teal-green water with small ripples below, everything the same all the way across so the strip repeats sideways, no sky, no buildings, no characters
```

### The sunk raider boat

#### `r6-speedboat-wreck`

- **For:** the raiders' engine boat burning and holed, level: batch 3's own prompt and seed with
  only the damage added, so Krea has the best chance of drawing the boat it drew. Tilted bow-down in
  code as it sinks.
- **Painting:** `21:9`, seed 1333, background flat magenta (`"magenta": true`)
- **Game size and cut:** 140×56 frame like `speedboat.png`, the hull on the same bottom row; `key`
  at the scale that makes it 138 px from propeller to bow (about 0.092), turned 8° bow-down, night
  tint 0.5, 28 colours, as `build_wreck`
- **Pass:** beside `speedboat.png` it is the same boat: chestnut hull with two grey iron patches,
  grey rail, the ribbed drum engine and bent pipe at the stern, the pole and propeller, the black
  flag on its mast; plus the hole, the fire and the smoke.
- **If it drifts:** seed 1333 was painted on the Mac with the prompt helper on, so the pod may not
  redraw that boat: then `r6-speedboat-pair` is the answer.

```text
pixel art game vehicle sprite, one fast river pirate longtail engine boat, straight side view facing right, narrow pointed wooden hull with rusty iron plates bolted on, a loud iron engine at the back on a long pole with a propeller, exhaust smoke pipe, a torn black flag on a short mast, flat deck where raiders can stand, the boat wrecked and on fire but still whole and level, a big splintered hole broken through the middle of the hull side with snapped planks sticking out, orange flames and thick black smoke rising from the engine and from the hole, the black flag half burnt, no people, no water, full boat in frame
```

#### `r6-speedboat-wreck-down`

- **For:** the same wreck painted already settling by the bow, the boat described from
  `speedboat.png`.
- **Painting:** `21:9`, seed 2613, background flat magenta (`"magenta": true`)
- **Game size and cut:** 140×56 frame like `speedboat.png`, the hull on the same bottom row, cut off
  at the water line; `key` at the scale that makes the hull 120 px long (about 0.095), the cut-off
  line on the frame's bottom row, drawn under the swell; night tint 0.5, 28 colours
- **Pass:** as `r6-speedboat-wreck`, the bow lower than the stern by 15–25 px in the game.
- **If it drifts:** it tilts bow up, as every sinking boat so far has: do not mirror it (the engine
  must stay on the left); use the level wreck and turn it in code.

```text
pixel art game vehicle sprite, one fast river pirate longtail engine boat wrecked, on fire and sinking by the bow, straight side view facing right, tilted so its bow on the right dips down and its stern and engine on the left are lifted, the propeller up in the air, a big splintered hole broken through the middle of the hull side with snapped planks sticking out, orange flames and thick black smoke rising from the engine and from the hole, the black flag half burnt, a long low narrow hull seven times as long as it is deep, warm chestnut-brown planks, two riveted grey iron patch plates on its side, a thin grey iron rail band along the whole top edge, the bow on the right rising to a low point capped with pale grey iron, a bare flat deck over the front two thirds, at the stern on the left a dark iron engine like a round-topped drum with pale upright ribs, a bent grey exhaust pipe behind it, a long pole slanting down to a small three-blade propeller behind the stern, a thin brown mast in front of the engine with a ragged black flag flying back toward the stern, no stripes, no cabin, no windscreen, the picture cut off flat along one level line where the water would be so the tip of the bow is under it, warm firelight on the wood with pale blue moonlight on the top edges, no people, no water, dark outlines
```

#### `r6-speedboat-pair`

- **For:** the boat whole and the same boat wrecked in one painting. If neither single matches
  `speedboat.png`, take both frames: the sailing boat and its wreck then match each other.
- **Painting:** `21:9`, seed 2614, background flat magenta (`"magenta": true`)
- **Game size and cut:** 140×56 frame like `speedboat.png`, the hull on the same bottom row, two
  frames; `key` at about 0.19, the whole boat 138 px from propeller to bow; cut in halves; night
  tint 0.5, 28 colours
- **Pass:** frame 2 is frame 1 damaged: the same engine, flag, plates and hull colour. Then judge
  frame 1 against `speedboat.png`.
- **If it drifts:** the two boats differ: say less, dropping from "a long low narrow hull" to "no
  windscreen", so both cells are drawn from one short description.

```text
pixel art game vehicle sprite sheet, 2 frames side by side in one row of same size cells, the same fast river pirate longtail engine boat in both frames, straight side view facing right: frame 1 the boat whole, level and undamaged; frame 2 exactly the same boat wrecked, on fire and sinking by the bow, tilted so its bow on the right dips down and its stern and engine on the left are lifted, the propeller up in the air, a big splintered hole broken through the middle of the hull side with snapped planks sticking out, orange flames and thick black smoke rising from the engine and from the hole, the black flag half burnt; a long low narrow hull seven times as long as it is deep, warm chestnut-brown planks, two riveted grey iron patch plates on its side, a thin grey iron rail band along the whole top edge, the bow on the right rising to a low point capped with pale grey iron, a bare flat deck over the front two thirds, at the stern on the left a dark iron engine like a round-topped drum with pale upright ribs, a bent grey exhaust pipe behind it, a long pole slanting down to a small three-blade propeller behind the stern, a thin brown mast in front of the engine with a ragged black flag flying back toward the stern, no stripes, no cabin, no windscreen, each boat whole inside its own half of the picture with a wide empty gap between the two, warm lamp-lit wood with pale blue moonlight on the top edges, no people, no water, dark outlines
```

### The damaged gyrocopter

#### `r6-gyro-hurt`

- **For:** the raiders' gyrocopter smoking, then burning: batch 15's own `pod-gyro` prompt and seed
  (painted on the pod), only frames 2 and 3 changed. Frame 1 is the proof: it should be `pod-gyro`'s
  machine again.
- **Painting:** `21:9`, seed 2302, background flat magenta (`"magenta": true`)
- **Game size and cut:** 72×62 frames like `gyro.png`, two of them; the body in rows 22–61, the
  rotor kept from `gyro.png`; `key` at 0.141 (as `pod-gyro`: 0.088, then 1.6), cut in thirds, frames
  2 and 3 mirrored to face right, their rotor rows replaced by `gyro.png`'s as `steady_body` does,
  outline, the tint and fold of `gyro.png`
- **Pass:** frame 1 laid over `gyro.png` (mirrored) is the same machine: open dark cage, red krama,
  cream leaf fin with a brown patch, pale blue windscreen, round net and two wheels under it. Frames
  2 and 3 are that machine with a cracked windscreen, a scorched fin and smoke.
- **If it drifts:** frames 2 and 3 are other machines: keep the real body and take only the smoke,
  the flames and the scorched fin from the painting, laid over `gyro.png`. That cannot drift.

```text
pixel art sprite sheet, 3 frames in one row, the same small rickety pirate gyrocopter flying in every frame, side view facing left, a raider pilot in a red krama scarf in an open wooden seat, a patched canvas tail, a rope net of bombs hanging under it, frame 1 rotor blades spread wide, frame 2 the same machine damaged with a crack across its small glass windscreen and dark smoke streaming back from behind the seat, frame 3 the same machine badly damaged with the cracked windscreen, its canvas tail scorched black along the top with a burnt hole, thick black smoke and small orange flames behind the seat, rusty metal and dark wood, same size cells, dark outlines
```

#### `r6-gyro-hurt-b`

- **For:** the same two damaged frames from a description measured on `gyro.png`, in case the seed
  does not bring the machine back.
- **Painting:** `21:9`, seed 2615, background flat magenta (`"magenta": true`)
- **Game size and cut:** 72×62 frames like `gyro.png`, two of them; the body in rows 22–61, the
  rotor kept from `gyro.png`; `key` at the scale that makes it 57 px from nose to fin (about 0.11),
  cut in halves, mirrored, outline, the tint and fold of `gyro.png`
- **Pass:** as `r6-gyro-hurt`'s frames 2 and 3; the two frames one machine.
- **If it drifts:** a closed metal hull or a big-headed pilot again (round 5's `gyro-hit-match`):
  the overlay above.

```text
pixel art sprite sheet, 2 frames in one row of same size cells, the same small rickety pirate gyrocopter flying in both frames, side view facing left, a raider pilot in a red krama scarf in an open wooden seat, a patched canvas tail, a rope net of bombs hanging under it, an open cage of dark brown wooden struts and grey iron round the single seat with no closed hull and no engine showing, the pilot upright with a bright crimson krama wrapped round his head and neck, a small pale blue glass windscreen at the nose on the left, a big pale cream tail fin shaped like a rounded leaf at the back on the right with a brown patch sewn in its middle, a small dark wheel on each side of the round brown bomb net, a short mast above the pilot with a long thin two-blade grey rotor with rusty tips as wide as the whole machine, damaged in both frames: the windscreen cracked like a star, the cream tail fin scorched black along its top with a burnt hole, soot marks on the struts, thick black smoke streaming back to the right from behind the seat, frame 1 smoke only, frame 2 the same with small orange flames at the root of the smoke, the machine itself exactly the same in both frames, rusty metal and dark wood, dark outlines
```

## The cut

Scales for a `tools/tonle_sap_round6.py` like round 5's, at the pod's sizes. Those marked "about"
are starts: the measure in the last column sets the real number.

| Jobs                                | Scale                          | Set by                                         |
| ----------------------------------- | ------------------------------ | ---------------------------------------------- |
| the twelve crocodile singles        | about 0.26, one number for all | the master 360 px from snout tip to tail tip   |
| the four crocodile pairs            | about 0.5                      | the head as long as the master's (about 90 px) |
| `r6-croc-parts`                     | about 0.4                      | the head as long as the master's               |
| `r5-croc-poses-c`, cut again        | about 0.3 of its painting      | the head as long as the master's               |
| `r6-fig-crown`, `-b`                | 0.1875                         | the fig's own scale in `pool-near.png`         |
| the three boardwalk tiles           | 0.105, not keyed               | 72 rows; then `tile` over four piling gaps     |
| `r6-speedboat-wreck`, `-wreck-down` | about 0.092                    | 138 px from propeller to bow                   |
| `r6-speedboat-pair`                 | about 0.19                     | the same, each frame                           |
| `r6-gyro-hurt`                      | 0.141                          | `pod-gyro`'s own cut                           |
| `r6-gyro-hurt-b`                    | about 0.11                     | 57 px from nose to fin                         |

## Before running

- **Test three first.** The first three entries of `batch19.json` are `r6-croc-stand`,
  `r6-croc-stand-b` and `r6-croc-crawl-a`. Put them in a file of their own and look before queueing
  the rest. If the tail is cut off or the animal is not round 5's, the fix goes into the shared
  block of all 17. If the two masters are nearly one picture, the seed matters little and any seed
  will do; if they differ, pick the better master and give its seed to all twelve singles. If
  `crawl-a` is the master with its legs moved, the family will hold.
- **Eleven jobs share seed 2602 on purpose**, and two reuse old seeds on purpose: `r6-gyro-hurt` is
  `pod-gyro`'s 2302 and `r6-speedboat-wreck` is the speedboat's 1333. The first was painted on the
  pod and should redraw its machine in frame 1. The second was painted on the Mac with the prompt
  helper on, so the pod may draw another boat.
- **The prompts are long.** The crocodile singles are about 210 words and the pairs about 280,
  against 132 for round 5's longest. The runner's magenta words most likely come last (`gen.py` is
  not in the repository to check): if a keyed painting comes back without a flat ground, the prompt
  was clipped, and the cure is to drop the measured features (from "a dark khaki-olive head" to
  "short thick legs"), leaving round 5's own phrase.
- **The gyrocopter is painted facing left**, like `pod-gyro`, and mirrored in the cut.
- **Run order** is the file's order: the crocodile singles, his pairs, the parts kit, the fig, the
  tiles, the boats, the gyrocopters. About 13 s a painting on the pod, six minutes for all 27.

## Risks

- Nothing is tested. The likeliest failures, from rounds 3 and 5: legs that do not move in the
  crawl, jaws that stay shut in the bite, a tail that curls toward the viewer, and a knocked-out
  crocodile lying calm on his belly.
- The shared seed is a bet. It costs nothing if it loses: the singles are then twelve paintings from
  one phrase, which round 5 showed is one crocodile.
- The tail strike in strict side view is a pose Krea may not have; the sweep works without it.
- Planks are what Krea most wants to draw in perspective. `-long` cannot fan, and the tile can be
  rebuilt from `ground.png` alone.
- A crown with gaps shows magenta through the leaves, as the market's nets did.
- The red of the mouth and the krama can fall under the key if Krea paints them pink: check both
  after the key.

## Results (2026-12-02)

Kept, in `game-size/r6/`:

- **The crocodile, from the long prompts on seed 2602:** `stand` (the master), `crawl-a`, `crawl-b`
  and `tail-1` (the tail raised): one animal, one size, whole with a margin each side.
- **The crocodile, from short prompts that lead with the pose** (`scripts/batch19b.json`; the long shared block held him in
  the standing pose on every seed, jaws shut and belly down): `bite-open-m-s2641` (jaws wide, the
  red mouth), `bite-shut-m-s2641` (the snap) and `ko-back-s2633` (on his back, legs up). Their
  prompt is the pose first, then "olive-green crocodile with dark bronze armoured back scales, pale
  cream jaw and belly, a bright gold band on its front wrist, golden eye, ivory teeth, pixel art game
  sprite, strict side view facing right", then this round's framing clause. They are a brighter
  green than the master and are folded to his palette when the sheet is built.
- **`fig-crown`:** a broad dark crown on a short trunk stub, to set on the pool's trunk.
- **The three boardwalk tiles:** all three came out with upright plank gaps and even pilings, no
  vanishing point.
- **`speedboat-wreck`:** the sailing boat itself (chestnut hull, grey rail, caged engine, black
  flag) burning, the flag torn and the hull holed.
- **`gyro-hurt`:** the real gyrocopter in all three cells, the third scorched; the first cell's
  rotor touches the painting's edge.

Missed: `bite-1` to `bite-3`, `hurt`, `ko-1`, `ko-2` and `tail-2` (all drew the standing pose);
`crawl-pair` and `bite-pair` (too big, front halves only); `tail-pair` (the tail curled toward the
viewer); `ko-pair` (lying belly down); `gyro-hurt-b` (another machine); `speedboat-pair` (two whole
boats). `stand-b`, `parts`, `fig-crown-b` and `speedboat-wreck-down` are spares.
