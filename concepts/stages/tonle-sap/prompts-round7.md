# Tonle Sap, round 7: the Crocodile King's bands, his rim and four moves that animate

Twenty-eight Krea jobs in `scripts/batch20.json` (names `r7-croc-…`), all of them the Crocodile
King, for what the last review of the stage left open: "the Crocodile King's bite and tail poses
lack his hind anklet and pale back scutes, and his rush, whip, hurt and daze are one pose moved".
Run them on the RunPod pod as round 6 was, the test file first:

```sh
COMFY_URL=https://<pod>-8188.proxy.runpod.net python3 scripts/gen.py scripts/batch20-test.json
python3 scripts/fetch.py batch20-test
```

and the same again with `batch20`. The test file is the batch's first four jobs: look at them before
the other twenty-four are spent ("Before running").

Written on 2026-12-03 and not painted yet: every "pass" below says what to look for, and nothing
here has been seen to work. Nothing in the game changes until the paintings are cut and
`tools/croc_king_sheet.py` builds his sheet from them ("Into the sheet").

Sizes: a `21:9` painting is 1600×688 on the pod. Round 6's master and its open bite were painted
about 1550 px long and cut at 0.232 (`tools/tonle_sap_round6.py`) to 360 px. "At the cut" below
means those pixels, which are the sheet's own: three to a world pixel at scale 1 (`density` 1.5 in
`enemy-sprites.js`).

## What the art we have says

Measured with PIL from the PNGs named, not guessed.

### The master's bands and rim

From `game-size/r6/r6-croc-stand.png`: he fills columns 6 to 365 and rows 49 to 124, 359 px long and
75 tall, his feet on row 124.

| Feature              | Where, at the cut                                                                                                                                                                 | Size   | Colour                                                             |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------ |
| Near front wrist     | columns 258 to 278, rows 102 to 116: just above the foot, 87 to 107 px behind the snout tip                                                                                       | 21×15  | bright gold `#e8af1f`, lights to `#f1d114`                         |
| Far front wrist      | columns 279 to 290, rows 105 to 112: a sliver showing ahead of the gold band                                                                                                      | 12×8   | dull copper `#85350b`                                              |
| Near hind ankle      | columns 177 to 202, rows 101 to 119: just above the foot, a little behind his middle, 163 to 188 px behind the snout tip                                                          | 26×17  | burnt-orange copper `#b85b29`, lights `#fda654` to `#ff995d`       |
| Rim on the top edges | the top 1 to 3 px of each scute, 496 px in all: 292 between hips and shoulders, 90 along the tail, 65 on the neck, 49 on the brow and the snout tip; an arc on the near thigh too | 1–3 px | pale sky-blue, `#6b9ecd` on average, brightest `#7fc6ff`–`#89ceff` |
| Body                 | khaki on the head and flanks, bronze-brown over most of him                                                                                                                       |        | `#745f1a` (hue 46°); `#4a381f`                                     |
| Eye                  | columns 318 to 320, rows 66 to 68: 46 px behind the snout tip                                                                                                                     | 3×3    | amber `#e7b441` to `#f3a100`                                       |

Two things about the bands:

- **The hind band is copper, not gold.** It is redder and wider than the gold one, and nearer the
  far wrist's copper in hue. The prompts ask for what is painted. If it should be gold, the design
  clause's "burnt-orange copper band" is the one phrase to change, and the master, the idle and both
  crawl steps would need theirs recoloured to match.
- **No prompt of round 6 asked for it.** The long prompt named the two wrists only. Seed 2602 drew a
  hind band on the standing pose and both crawl steps, and left it off `tail-1` from the same seed
  and words; seed 2601 (`stand-b`) drew none. So it was luck, and round 7 puts it in words.

### What the kept poses lack

| Pose (`game-size/r6/r6-croc-…`) | Prompt, seed | Hind band | Rim, px                      | Body                                                             |
| ------------------------------- | ------------ | --------- | ---------------------------- | ---------------------------------------------------------------- |
| `stand`, the master             | long, 2602   | yes       | 496                          | khaki and bronze                                                 |
| `crawl-a`                       | long, 2602   | yes       | 443                          | the same                                                         |
| `crawl-b`                       | long, 2602   | yes       | 496                          | the same                                                         |
| `tail-1`                        | long, 2602   | no        | 458, none on the raised tail | the same                                                         |
| `bite-open-m-s2641`             | short, 2641  | no        | 0                            | olive-green `#5b5515` (hue 55°), hardly any bronze, fewer shades |
| `bite-shut-m-s2641`             | short, 2641  | no        | 0                            | as the bite, and 330 px long against 360                         |
| `ko-back-s2633`                 | short, 2633  | no        | 0                            | as the bite                                                      |

The rim is the clearest finding. Counted on all 42 crocodile paintings of round 6 still in the
scratchpad's `r6raw/`: every one of the 28 from a long prompt has it (238 to 819 pale blue cells of
a 400×172 thumbnail, on seeds 2601 to 2607 and 2621 to 2624) and every one of the 14 from a short
prompt has none at all (seeds 2631 to 2634, 2641 to 2644). The seed has no part in it. The long
prompt ended "warm lamp-lit colours with pale blue moonlight on the top edges" and the short one did
not. The same goes for the master's dense shading ("detailed like a modern 16-bit fighting game")
and his khaki ("a dark khaki-olive head and flanks", where the short prompt said "olive-green").
Those words go back in.

`r6-croc-parts` (seed 2607, `16:9`) is in `r6raw/` too: a body with a front and a hind leg on it,
and a loose head, tail and hind leg. It is a heavier animal at about three times the master's scale,
his scutes glinting orange, and its loose hind leg wears a copper anklet like the master's. Its tail
is the one part round 7 might borrow, if no painted whip comes out flat (see `r7-croc-whip-c`).

## The Crocodile King: one frame a painting

1. **One crocodile a painting, one job a frame.** No pairs and no sheets: round 6's pairs came out
   too big and cut off, and Krea draws neither loops nor one design across cells.
2. **The pose leads.** Each prompt opens "pixel art, a huge crocodile" and then the pose, with the
   one thing that must not be missed in capitals, as round 6's short prompts did (WIDE OPEN, SNAPPED
   SHUT, UPSIDE DOWN). The long prompts put the pose after 38 words of design and drew him standing
   on every seed.
3. **Then one design clause, the same in every job.** It is round 6's short clause with what the
   table above found missing: khaki for olive-green, the hind band, the far wrist's copper, and the
   two phrases that made the master's shading and rim, word for word. It is 66 words against round
   6's 34.
4. **Then the framing clause, round 6's own, word for word.** Without it he was drawn too big and
   cut off. The nine tail jobs ask for room above the tail as well.
5. **The ending keeps the tail still.** "Its long tail straight out behind it" in every job but the
   tail's, so each frame can be measured snout tip to tail tip and code can sway the tail. The tail
   jobs end on "drawn flat like a paper cut-out, the tail never curling toward the viewer".
6. **One seed a loop.** Frames that follow one another come from one seed, so the noise and four
   fifths of the words are shared and only the pose clause differs. See "Seeds".
7. **A second take of what is likeliest to miss:** the stride and the gathered step of the rush, the
   whole whip, both hurt frames and two of the daze. Take both frames of a pair from one take.
8. **Code makes one head a loop.** In the rush the head never moves and in the daze the body never
   does, so the sheet tool pastes one head over the rush's four frames and one body under the daze's
   three. What Krea changes between frames that should not change is then thrown away.
9. **The cut makes them one size and one palette,** as now: scaled to the master, folded to his
   colours, outlined.

The length is the bet. The prompts are 152 to 170 words (140 with the lean clause). Round 6's short
prompts, which took the pose, were 88 to 125, and its long ones, which did not, 228 to 246. Whether
the long ones failed for their length or for burying the pose is not known: the test's first job
answers it, and `r7-croc-bite-open-lean` is the way back.

### The blocks

`batch20.json` was generated from one copy of each, so they are letter for letter the same in every
job that has them.

The design clause, in 27 jobs:

```text
dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right
```

The lean clause, in `r7-croc-bite-open-lean`:

```text
dark khaki-olive crocodile with dark bronze armoured back scales, pale cream jaw and belly, a bright gold band on its front wrist, a copper band on its hind ankle, golden eye, ivory teeth, pixel art game sprite, pale blue moonlight on the top edges, strict side view facing right
```

The framing clause, round 6's own, in the 19 jobs whose tail lies behind him:

```text
the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout
```

The framing clause of the nine tail jobs, which asks for room over the tail too:

```text
the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout
```

To put the lean clause in every job, replace the design clause by it throughout `batch20.json` and
`batch20-test.json`: one search and replace.

### Seeds

What a seed carries from one prompt to another was never measured, and round 6 says it is not much:
on 2641 the open bite came out 1550 px long and the shut one 1420. So the seeds below are a lean,
not a lock, and the cut still sets every frame's size.

- **2641, the kept bite's seed: 17 jobs.** The seed whose short prompt drew him nearest the master:
  whole, 1552 px long against the master's 1548, the head up and the jaws wide. `r7-croc-bite-open`
  repeats that painting's pose words on it, so it is the nearest thing to a controlled test of the
  new design clause. Every frame led by the head or the jaws starts here: the bite, the rush, hurt
  and the daze.
- **2602, the master's seed: 7 jobs.** The only seed that has drawn a raised tail in strict side
  view (`r6-croc-tail-1`; the pair that curled was 2605), so the whip starts here, and hurt has its
  second take here. No short prompt has run on it yet: `r7-croc-whip-c` in the test is the first.
- **2643: 2 jobs.** Of round 6's four bite seeds the nearest to 2641: whole, 1486 px long, a dark
  red mouth. 2642 drew him smaller (1352 px) and 2644 painted the mouth salmon, which the key can
  eat. It gives the rush's two key steps a second take.
- **2633, `ko-back`'s seed: 2 jobs.** The third seed known to draw him whole from a short prompt,
  and it drew him limp. It gives the daze a second take.
- **The whip runs whole on both 2602 and 2641,** four frames each, because nothing says which of the
  two keeps a short prompt nearer the master.

| Job                      | Seed | Words |
| ------------------------ | ---- | ----- |
| `r7-croc-bite-open`      | 2641 | 157   |
| `r7-croc-rush-a`         | 2641 | 159   |
| `r7-croc-whip-c`         | 2602 | 168   |
| `r7-croc-hurt-a`         | 2641 | 160   |
| `r7-croc-bite-open-lean` | 2641 | 140   |
| `r7-croc-bite-shut`      | 2641 | 152   |
| `r7-croc-rush-b`         | 2641 | 160   |
| `r7-croc-rush-c`         | 2641 | 165   |
| `r7-croc-rush-d`         | 2641 | 164   |
| `r7-croc-rush-leap`      | 2641 | 166   |
| `r7-croc-rush-a-s2643`   | 2643 | 159   |
| `r7-croc-rush-c-s2643`   | 2643 | 165   |
| `r7-croc-whip-a`         | 2602 | 169   |
| `r7-croc-whip-b`         | 2602 | 170   |
| `r7-croc-whip-d`         | 2602 | 165   |
| `r7-croc-whip-c-sting`   | 2602 | 170   |
| `r7-croc-whip-a-s2641`   | 2641 | 169   |
| `r7-croc-whip-b-s2641`   | 2641 | 170   |
| `r7-croc-whip-c-s2641`   | 2641 | 168   |
| `r7-croc-whip-d-s2641`   | 2641 | 165   |
| `r7-croc-hurt-b`         | 2641 | 158   |
| `r7-croc-hurt-a-s2602`   | 2602 | 160   |
| `r7-croc-hurt-b-s2602`   | 2602 | 158   |
| `r7-croc-dazed-a`        | 2641 | 165   |
| `r7-croc-dazed-b`        | 2641 | 166   |
| `r7-croc-dazed-c`        | 2641 | 165   |
| `r7-croc-dazed-a-s2633`  | 2633 | 165   |
| `r7-croc-dazed-b-s2633`  | 2633 | 166   |

## The jobs

For each: what it is for, the painting, where it goes in the sheet, what a pass looks like, wording
to try if it drifts, and the prompt as it stands in `batch20.json` (the runner adds the magenta
ground's words to a job marked `"magenta": true`; no prompt says "magenta" or "pink" itself). The
jobs are grouped here by move; the file's order puts the four test jobs first.

### His bite, made to match

#### `r7-croc-bite-open`

- **For:** the jaws wide, with the master's bands and scute rim: `jawsOpen` in
  `tools/croc_king_sheet.py`, in place of `r6-croc-bite-open-m-s2641`. Its pose words are that
  painting's own, on its seed, so the same picture should come back with the new design on it. In
  the test.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 157
  words
- **Into the sheet:** `attack` frames 2 to 4, `slam` frames 3 and 4, `jawsRush` frames 2 and 3 (the
  gape before he rushes).
- **Pass:** the jaws as wide as in round 6's bite and the mouth dark red, not salmon, the whole
  animal about 1550 px long with magenta at both ends, a copper band on the hind ankle, pale blue on
  the tops of the back scutes, and a darker, browner body than round 6's bite.
- **If it drifts:** the jaws shut or the body back in the standing pose: the design clause is too
  long, so use `r7-croc-bite-open-lean` and put the lean clause in every job (see "The blocks"). The
  pose holds but the hind band is missing: move "a burnt-orange copper band on its hind ankle" to
  the front of the design clause, right after "crocodile". No blue rim: say "every back scute tipped
  pale sky-blue".

```text
pixel art, a huge crocodile attacking with its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, the open mouth showing the dark red inside and two rows of sharp teeth, lunging forward low, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-bite-open-lean`

- **For:** the same bite with the lean design clause: round 6's proven clause with only the hind
  band and the rim added. It shows how much of the design a shorter clause still carries, and is the
  bite to keep if the full clause loses the pose.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 140
  words
- **Into the sheet:** as `r7-croc-bite-open`, if it is the better of the two.
- **Pass:** as `r7-croc-bite-open`; no copper on the far wrist is expected, as the lean clause does
  not ask.
- **If it drifts:** none: it is the fallback itself. If neither bite has the hind band, paste the
  master's (26×17 px, columns 177 to 202 of `r6-croc-stand.png`) onto the ankle in the sheet tool.

```text
pixel art, a huge crocodile attacking with its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, the open mouth showing the dark red inside and two rows of sharp teeth, lunging forward low, dark khaki-olive crocodile with dark bronze armoured back scales, pale cream jaw and belly, a bright gold band on its front wrist, a copper band on its hind ankle, golden eye, ivory teeth, pixel art game sprite, pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-bite-shut`

- **For:** the snap: the lunge ended with the jaws shut. Round 6's came out a smaller crocodile (330
  px against 360), so the sheet throws the standing pose forward instead.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 152
  words
- **Into the sheet:** `attack` frames 5 and 6, `slam` frames 5 and 6, `jawsRush` frame 8, each in
  place of the standing pose thrown forward.
- **Pass:** the neck stretched and the head lower and farther forward than the master's, jaws shut,
  and the animal the size of `r7-croc-bite-open`: about 1550 px long.
- **If it drifts:** it is smaller again: scale it up in the cut to the bite's length. It is the
  standing pose: keep the code snap, which costs nothing.

```text
pixel art, a huge crocodile at the end of a bite with its jaws SNAPPED SHUT, lunging forward low, neck stretched out, head thrust far forward, chin just above the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### Jaws rush: a gaping crawl of four frames

The loop is frames 4 to 7 of `jawsRush`, four ticks each: stride, low, gathered, paw lifted. The
legs lead each prompt, because round 6 opened the jaws on every seed but barely moved a leg; the
jaws come second, in the bite's own words. One head serves the whole loop: the sheet tool pastes the
head and neck of `rush-a` (everything ahead of the shoulder) onto the other three, so a jaw that
shuts or a head that changes shape costs nothing.

#### `r7-croc-rush-a`

- **For:** the stride: the front leg far forward, the hind leg far back. In the test.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 159
  words
- **Into the sheet:** `jawsRush` frame 4, and its head on frames 5 to 7.
- **Pass:** the jaws wide and the two near feet clearly farther apart than the master's: his bands
  are 336 px apart in the painting (78 at the cut), so look for 430 or more.
- **If it drifts:** the legs stand as the master's: use `r7-croc-rush-leap`, the boldest pose, or
  say "walk cycle contact pose" before "RUNNING". The jaws shut: take the head from
  `r7-croc-bite-open`.

```text
pixel art, a huge crocodile RUNNING in a long stride, front leg reached far forward and hind leg stretched far back, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-b`

- **For:** the low frame: belly down, legs folded, as the body passes over its feet.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 160
  words
- **Into the sheet:** `jawsRush` frame 5.
- **Pass:** the belly on the feet's line and the back lower than in `rush-a`: a frame that makes him
  bob.
- **If it drifts:** it is `rush-a` again: build it in code, `rush-a` lowered 2 px with its legs
  squashed to 0.8.

```text
pixel art, a huge crocodile running CROUCHED LOW, belly scraping the ground, legs folded tight with the elbow and knee sticking up, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-c`

- **For:** the legs gathered: the two near feet almost touching under the belly.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 165
  words
- **Into the sheet:** `jawsRush` frame 6.
- **Pass:** the two near feet under the belly, closer together than the master's (under 250 px in
  the painting), and the back a little humped.
- **If it drifts:** the legs stand as the master's: say "walk cycle passing pose, the near legs
  crossing under the belly". Still nothing: the loop is `rush-a`, `rush-b`, `rush-leap`, `rush-b`.

```text
pixel art, a huge crocodile running with its legs GATHERED under it, the front foot and the hind foot almost touching under its belly, back humped up, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-d`

- **For:** the reach: a front paw lifted in mid-step, the body high.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 164
  words
- **Into the sheet:** `jawsRush` frame 7.
- **Pass:** one front paw clear of the feet's line by a paw's height, the claws showing.
- **If it drifts:** no paw lifts: build it in code, `rush-c` raised 1 px, or use `rush-leap` here.

```text
pixel art, a huge crocodile running with one front foot LIFTED high off the ground, the clawed paw raised in front of its chest in mid-step, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-leap`

- **For:** a second take of the stride, as a gallop: all four legs thrown out, feet off the ground.
  The pose most unlike standing, for a loop that must read at 4.4 px a tick.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 166
  words
- **Into the sheet:** `jawsRush` frame 4 in place of `rush-a`, or frame 7 in place of `rush-d`.
- **Pass:** both front legs ahead of the chest and both hind legs behind the hips, the belly level.
- **If it drifts:** none: it is a spare.

```text
pixel art, a huge crocodile LEAPING at a gallop, both front legs thrown out ahead and both hind legs kicked out behind, all four feet off the ground, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-a-s2643`

- **For:** a second take of `r7-croc-rush-a`, on round 6's next best bite seed.
- **Painting:** `21:9`, seed 2643 (of round 6's four bite seeds the nearest to 2641 in size and
  head: 2642 drew him smaller, 2644 a salmon mouth), flat magenta (`"magenta": true`), 159 words
- **Into the sheet:** with `rush-c-s2643`, `jawsRush` frames 4 and 6, if their legs move more than
  seed 2641's; frames 5 and 7 are then made in code from them.
- **Pass:** as `r7-croc-rush-a`.
- **If it drifts:** as `r7-croc-rush-a`.

```text
pixel art, a huge crocodile RUNNING in a long stride, front leg reached far forward and hind leg stretched far back, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-rush-c-s2643`

- **For:** a second take of `r7-croc-rush-c`, to go with `rush-a-s2643`.
- **Painting:** `21:9`, seed 2643 (as `rush-a-s2643`, so the two keys are one take), flat magenta
  (`"magenta": true`), 165 words
- **Into the sheet:** as `rush-a-s2643`.
- **Pass:** as `r7-croc-rush-c`.
- **If it drifts:** as `r7-croc-rush-c`.

```text
pixel art, a huge crocodile running with its legs GATHERED under it, the front foot and the hind foot almost touching under its belly, back humped up, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### Tail whip: up, over the back and down

Four frames of a tail that moves only in the picture's own plane: up at a slant, high, over the
back, down. Nothing is asked to curl, coil, sweep or swing round, the words that turned
`r6-croc-tail-pair` toward the viewer; the body stays braced and level in all four, so the frames
differ in the tail alone. They run on the master's seed, the one seed that has drawn a raised tail
in strict side view (`r6-croc-tail-1`), and again on the bite's seed. Use one seed's four together.

#### `r7-croc-whip-a`

- **For:** the tail lifting: stiff, at a slant, its tip level with his back.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 169 words
- **Into the sheet:** `tailWhip` frame 1.
- **Pass:** the tail off the ground in a straight slant, the body and head as the master, one eye.
- **If it drifts:** the tail stays down: build it in code, the master with the columns behind his
  hip sheared up 20 px at the tip.

```text
pixel art, a huge crocodile with its tail RAISED at a slant, the long thick tail lifted stiff off the ground and pointing up and back, its tip as high as its back, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-b`

- **For:** the tail high: the pose of `r6-croc-tail-1`, now with the hind band and the rim along the
  tail's scutes.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 170 words
- **Into the sheet:** `tailWhip` frames 2 and 3 (frame 3 lifted 1 px), in place of `r6-croc-tail-1`.
- **Pass:** one arch behind him, the tip the highest point and no more than twice the height of his
  back, so the frame stays inside its 162 rows; a copper hind band; pale blue on the back's scutes,
  and on the tail's if it comes (the master's tail has little).
- **If it drifts:** the tail runs off the top: say "a low arch, its tip only a little higher than
  its back". No hind band: paste the master's. No better than round 6's: keep `r6-croc-tail-1` and
  paste the band.

```text
pixel art, a huge crocodile with its tail RAISED HIGH, the long thick tail lifted behind it in one tall arch, its tip pointing up at the sky, twice as high as its back, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-c`

- **For:** the strike: the tail arched forward over his own back, where a hero who jumped him is.
  The pose round 6 never drew, and the first short prompt on the master's seed. In the test.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 168 words
- **Into the sheet:** `tailWhip` frames 4 (the strike, ticks 20 to 26) and 5.
- **Pass:** strict side view (one eye, the belly not turned toward us, the feet on one line), the
  tail a clean arch above the back with its tip over the shoulders, its top about 130 px above the
  feet at the cut (the move's box reaches 42 px up at scale 1, 126 of the sheet's), all of it inside
  the picture. And on this seed: is he the master, khaki and finely shaded?
- **If it drifts:** the tail curls toward the viewer or he turns three-quarters: use `whip-c-sting`,
  then `-s2641`. No take is flat: make the strike in code, the tail of `whip-b` (the columns behind
  the hip) turned 50° forward about the hip.

```text
pixel art, a huge crocodile whipping its tail UP AND OVER ITS OWN BACK, the long thick tail arched forward above its back, its tip over its shoulders pointing toward its head, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-c-sting`

- **For:** the strike again, named as a scorpion's sting: a pose every pixel artist draws from the
  side.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 170 words
- **Into the sheet:** `tailWhip` frames 4 and 5, if it is flatter than `whip-c`.
- **Pass:** as `r7-croc-whip-c`, and still a crocodile: no sting, no claws, no extra legs.
- **If it drifts:** it grows a sting or a scorpion's body: drop it.

```text
pixel art, a huge crocodile holding its tail over its back like a SCORPION'S STING, the long thick tail arched up from its hips and forward above its back, its tip over its shoulders, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-d`

- **For:** the tail coming down: humped behind the hips, its tip driven into the ground.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 165 words
- **Into the sheet:** `tailWhip` frame 6.
- **Pass:** the tail's root above the hips and its tip on the feet's line behind him, the rump
  raised.
- **If it drifts:** it is the standing pose: use the master lowered 2 px and squashed to 0.94, as
  the sheet does now for its crouch.

```text
pixel art, a huge crocodile whipping its tail DOWN, the long thick tail humped up behind its hips and bent steeply down, its tip striking the ground behind it, rump lifted, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-a-s2641`

- **For:** a second take of `r7-croc-whip-a`, for a whole whip on the bite's seed.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 169
  words
- **Into the sheet:** `tailWhip` frame 1, with the other three `-s2641` frames.
- **Pass:** as `r7-croc-whip-a`.
- **If it drifts:** as `r7-croc-whip-a`.

```text
pixel art, a huge crocodile with its tail RAISED at a slant, the long thick tail lifted stiff off the ground and pointing up and back, its tip as high as its back, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-b-s2641`

- **For:** a second take of `r7-croc-whip-b`.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 170
  words
- **Into the sheet:** `tailWhip` frames 2 and 3, with the other three `-s2641` frames.
- **Pass:** as `r7-croc-whip-b`.
- **If it drifts:** as `r7-croc-whip-b`.

```text
pixel art, a huge crocodile with its tail RAISED HIGH, the long thick tail lifted behind it in one tall arch, its tip pointing up at the sky, twice as high as its back, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-c-s2641`

- **For:** a second take of `r7-croc-whip-c`.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 168
  words
- **Into the sheet:** `tailWhip` frames 4 and 5, with the other three `-s2641` frames.
- **Pass:** as `r7-croc-whip-c`.
- **If it drifts:** as `r7-croc-whip-c`.

```text
pixel art, a huge crocodile whipping its tail UP AND OVER ITS OWN BACK, the long thick tail arched forward above its back, its tip over its shoulders pointing toward its head, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

#### `r7-croc-whip-d-s2641`

- **For:** a second take of `r7-croc-whip-d`.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 165
  words
- **Into the sheet:** `tailWhip` frame 6, with the other three `-s2641` frames.
- **Pass:** as `r7-croc-whip-d`.
- **If it drifts:** as `r7-croc-whip-d`.

```text
pixel art, a huge crocodile whipping its tail DOWN, the long thick tail humped up behind its hips and bent steeply down, its tip striking the ground behind it, rump lifted, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

### Hurt: a flinch of two frames

Krea drew this pose calm three times (`boss-poses4`, `r5-croc-poses-b`, `r6-croc-hurt`), each time
from a prompt that buried it. Here the head leads.

#### `r7-croc-hurt-a`

- **For:** the blow: head and neck thrown up and back, jaws a little open, eye shut. In the test.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 160
  words
- **Into the sheet:** `hurt` frames 0 and 1, pushed back 3 and 2 px in place of the squashed master;
  `ko` frame 1, in place of the master pushed back.
- **Pass:** the snout the highest point and pointing up, the jaws only just apart (not the bite's
  gape), the eye a dark line, the hind feet still on the line.
- **If it drifts:** it roars with the jaws wide: say "its jaws only just apart". It stands calm: say
  "rearing up, its chest and front feet off the ground, head flung back", or use `-s2602`.

```text
pixel art, a huge crocodile FLINCHING from a heavy blow, its head and neck THROWN UP AND BACK, snout pointing up at the sky, jaws a little open in pain, eye squeezed shut, front feet lifted off the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-hurt-b`

- **For:** the recoil: crouched back, head ducked low, before he stands again.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 158
  words
- **Into the sheet:** `hurt` frame 2, pushed back 1 px; frame 3 stays the master.
- **Pass:** the head lower than the master's and drawn back toward the front feet, the rump low:
  unlike `hurt-a` and unlike `dazed-a` (whose legs are slack and whose eye is half open).
- **If it drifts:** it is the standing pose: frame 2 is then `hurt-a` pushed back 1 px, and hurt is
  one painted pose and the master.

```text
pixel art, a huge crocodile COWERING after a heavy blow, crouched back on bent hind legs with its head pulled back and DUCKED LOW, chin down by its front feet, jaws a little open, eye squeezed shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-hurt-a-s2602`

- **For:** a second take of `r7-croc-hurt-a`, on the master's seed.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 160 words
- **Into the sheet:** `hurt` frames 0 and 1, with `hurt-b-s2602`, if this pair is nearer the master.
- **Pass:** as `r7-croc-hurt-a`.
- **If it drifts:** as `r7-croc-hurt-a`.

```text
pixel art, a huge crocodile FLINCHING from a heavy blow, its head and neck THROWN UP AND BACK, snout pointing up at the sky, jaws a little open in pain, eye squeezed shut, front feet lifted off the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r7-croc-hurt-b-s2602`

- **For:** a second take of `r7-croc-hurt-b`.
- **Painting:** `21:9`, seed 2602 (the master's seed), flat magenta (`"magenta": true`), 158 words
- **Into the sheet:** `hurt` frame 2, with `hurt-a-s2602`.
- **Pass:** as `r7-croc-hurt-b`.
- **If it drifts:** as `r7-croc-hurt-b`.

```text
pixel art, a huge crocodile COWERING after a heavy blow, crouched back on bent hind legs with its head pulled back and DUCKED LOW, chin down by its front feet, jaws a little open, eye squeezed shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### Dazed: the head lolling, three frames

One slumped body and three heads: low on the ground, hanging at half height with the tongue out,
lolling up. The loop is `dazed` frames 0 to 5, six ticks each: low, half, up, up, half, low. The
sheet tool pastes one body (that of `dazed-a`, everything behind the shoulder) under all three
heads, so only the head sways.

#### `r7-croc-dazed-a`

- **For:** the head at its lowest: chin on the ground, eye half shut, jaws slack.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 165
  words
- **Into the sheet:** `dazed` frames 0 and 5, and its body under frames 1 to 4.
- **Pass:** the chin on the feet's line, the eye half covered by its lid (not shut, not round), the
  legs bent and slack, the belly down.
- **If it drifts:** the eye is wide open: say "its eyelid drooping half over the eye, sleepy". It
  looks dead: drop "slumped", say "crouching".

```text
pixel art, a huge crocodile DAZED and dizzy, its head SAGGING LOW with the chin resting on the ground, its eye half shut under a drooping lid, jaws slack and a little open, its body slumped, belly on the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail limp and straight on the ground behind it, dark outlines, rich colours
```

#### `r7-croc-dazed-b`

- **For:** the head lolling up at a slant, snout tipped up.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 166
  words
- **Into the sheet:** `dazed` frames 2 and 3 (frame 3 lifted 1 px).
- **Pass:** the snout tip clearly above the eye, the neck slack, the same slumped body as `dazed-a`.
- **If it drifts:** it is the bite: the jaws are too wide, say "its jaws only just apart". It is
  `hurt-a`: fine, as long as the eye is half open.

```text
pixel art, a huge crocodile DAZED and dizzy, its head LOLLING UP at a slant, neck limp, snout tipped up and wobbling, its eye half shut under a drooping lid, jaws a little open, its body slumped, belly on the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail limp and straight on the ground behind it, dark outlines, rich colours
```

#### `r7-croc-dazed-c`

- **For:** the head between the two, lower jaw dropped, tongue out.
- **Painting:** `21:9`, seed 2641 (the kept bite's seed), flat magenta (`"magenta": true`), 165
  words
- **Into the sheet:** `dazed` frames 1 and 4.
- **Pass:** the head level at about the master's height, the lower jaw hanging, a dark red tongue
  that survives the key (pink would be cut out with the ground).
- **If it drifts:** no tongue, or a pink one: paint three dark red pixels in the sheet tool, or make
  frames 1 and 4 from `dazed-a` with its head raised 4 px.

```text
pixel art, a huge crocodile DAZED and dizzy, its head HANGING at half height, lower jaw dropped open with a dark red tongue lolling out, its eye half shut under a drooping lid, its body slumped, belly on the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail limp and straight on the ground behind it, dark outlines, rich colours
```

#### `r7-croc-dazed-a-s2633`

- **For:** a second take of `r7-croc-dazed-a`, on the seed that drew him on his back.
- **Painting:** `21:9`, seed 2633 (round 6's `ko-back` seed: the third seed known to draw him whole
  from a short prompt, and limp), flat magenta (`"magenta": true`), 165 words
- **Into the sheet:** `dazed` frames 0 and 5, with `dazed-b-s2633`.
- **Pass:** as `r7-croc-dazed-a`.
- **If it drifts:** as `r7-croc-dazed-a`.

```text
pixel art, a huge crocodile DAZED and dizzy, its head SAGGING LOW with the chin resting on the ground, its eye half shut under a drooping lid, jaws slack and a little open, its body slumped, belly on the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail limp and straight on the ground behind it, dark outlines, rich colours
```

#### `r7-croc-dazed-b-s2633`

- **For:** a second take of `r7-croc-dazed-b`.
- **Painting:** `21:9`, seed 2633 (as `dazed-a-s2633`), flat magenta (`"magenta": true`), 166 words
- **Into the sheet:** `dazed` frames 2 and 3, with `dazed-a-s2633`.
- **Pass:** as `r7-croc-dazed-b`.
- **If it drifts:** as `r7-croc-dazed-b`.

```text
pixel art, a huge crocodile DAZED and dizzy, its head LOLLING UP at a slant, neck limp, snout tipped up and wobbling, its eye half shut under a drooping lid, jaws a little open, its body slumped, belly on the ground, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, a burnt-orange copper band on its hind ankle, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail limp and straight on the ground behind it, dark outlines, rich colours
```

## Into the sheet

His strips, in `src/data/enemies/enemy-sprites.js`: `idle 4, walk 8, attack 9/5, hurt 4, ko 9, slam
9/5, charge 8, jawsRush 10/4, tailWhip 8/4, dazed 6, deathRoll 12`. Frames are counted from 0, as
the lists in `tools/croc_king_sheet.py` are. No strip changes its length or its strike frame, so
`enemy-sprites.js` and `croc-king-moves.js` stay as they are: only the PNG and its packed atlas
change.

| Strip      | Frame   | Now                                               | Round 7                                               |
| ---------- | ------- | ------------------------------------------------- | ----------------------------------------------------- |
| `attack`   | 2, 3, 4 | round 6's bite, pushed back 2, 3 and 0 px         | `r7-croc-bite-open`, moved the same                   |
| `attack`   | 5, 6    | the master thrown forward 4 and 2 px              | `r7-croc-bite-shut`, moved the same                   |
| `hurt`     | 0, 1    | the master pushed back 3 (squashed to 0.92) and 2 | `r7-croc-hurt-a`, pushed back 3 and 2                 |
| `hurt`     | 2       | the master pushed back 1                          | `r7-croc-hurt-b`, pushed back 1                       |
| `hurt`     | 3       | the master                                        | the master                                            |
| `ko`       | 1       | the master pushed back 3                          | `r7-croc-hurt-a` pushed back 3 (if it reads well)     |
| `slam`     | 3, 4    | round 6's bite, pushed back 3 and 2               | `r7-croc-bite-open`, moved the same                   |
| `slam`     | 5, 6    | the master thrown forward 6 and 3                 | `r7-croc-bite-shut`, moved the same                   |
| `jawsRush` | 2, 3    | round 6's bite pushed back 3: the gape, his tell  | `r7-croc-bite-open` pushed back 3                     |
| `jawsRush` | 4       | round 6's bite                                    | `r7-croc-rush-a`: the stride                          |
| `jawsRush` | 5       | the same lifted 1 px                              | `r7-croc-rush-b`: low                                 |
| `jawsRush` | 6       | the same                                          | `r7-croc-rush-c`: gathered                            |
| `jawsRush` | 7       | the same lifted 1 px                              | `r7-croc-rush-d`: a paw lifted                        |
| `jawsRush` | 8       | the master thrown forward 2                       | `r7-croc-bite-shut` thrown forward 2                  |
| `tailWhip` | 1       | the master squashed to 0.94                       | `r7-croc-whip-a`: the tail at a slant                 |
| `tailWhip` | 2, 3    | `r6-croc-tail-1`, the second lifted 1 px          | `r7-croc-whip-b`: high, the second lifted 1 px        |
| `tailWhip` | 4, 5    | `r6-croc-tail-1`                                  | `r7-croc-whip-c`: over the back                       |
| `tailWhip` | 6       | the master                                        | `r7-croc-whip-d`: coming down                         |
| `dazed`    | 0, 5    | the master squashed to 0.95; the master           | `r7-croc-dazed-a`: the head on the ground             |
| `dazed`    | 1, 4    | the master; the master squashed                   | `r7-croc-dazed-c`: at half height, the tongue out     |
| `dazed`    | 2, 3    | the master squashed; the master                   | `r7-croc-dazed-b`: lolling up, the second lifted 1 px |

The loops as the game plays them: the rush is frames 4 to 7 round and round, four ticks each
(`loopFrames: [4, 7, 4]`), stride, low, gathered, lifted. The whip's strike is frame 4, from tick 20
for six ticks (`frameAt: [0, 5, 10, 16, 20, 26, 36, 44]`): slant at 5, high at 10 and 16, over the
back at 20 and 26, down at 36, the master at 44. The daze is frames 0 to 5, six ticks each: ground,
half, up, up, half, ground.

Frames 0 and 7 of `tailWhip`, 0, 1 and 9 of `jawsRush` and every frame not in the table stay the
master, or what they are now.

## What code still makes

- **Idle:** all four frames, the master stretched a row or two as he breathes.
- **Walk and charge:** all eight, from round 6's two crawl steps and the master, each shown twice,
  the second time a pixel higher.
- **Attack and slam:** the first frames (the master, a crawl step) and every push back and forward.
- **Hurt:** the three push-backs; the white flash is the game's.
- **Knocked out and the death roll:** every frame, from the master and `r6-croc-ko-back-s2633`,
  lifted, dropped and squashed.
- **Jaws rush:** the head of all four loop frames is one head, pasted; frames 0, 1 and 9.
- **Tail whip:** frame 3, a lift of 1 px; frames 0 and 7.
- **Dazed:** the body under all three heads is one body, pasted; frame 3, a lift of 1 px. The stars
  are the game's.
- **Every frame:** the fold to the master's palette, the outline and the despeckle.

## The cut and the sheet tool

For whoever cuts the paintings (a `tools/tonle_sap_round7.py` like round 6's) and changes
`tools/croc_king_sheet.py`. None of it is done here.

- **Scale.** Round 6's one number, 0.232, holds only where Krea paints him 1550 px long, and it
  painted the shut bite 1420. Check each painting, and scale it to the master by:
  - his length from snout tip to tail tip, where the tail is straight and the head level (the bite,
    the rush, the daze): 0.232 × 1550 over the length measured;
  - the distance between the middles of the gold wrist band and the copper ankle band, where the
    feet stand still but the length changes (the whip, hurt): 336 px in the painting, 78 at the cut.
- **Height.** The cell has 162 rows over his feet, and a whole painting is 160 rows at 0.232, so a
  pose painted at the master's size always fits. A whip painted small and scaled up may not: if the
  tail tip passes row 0, lower the tail in the prompt, do not shrink the frame.
- **Where a frame stands.** `frame()` centres the trimmed pose on column 192. That is right for a
  pose 360 px long. A whip frame is shorter with its tail up, and hurt with its head back, so
  centring would slide his feet 20 to 60 px along the raft from one frame to the next. Stand those
  by the gold band instead: its middle on column 275 of the cell, where the master's is.
- **Stray gold.** `without_stray_gold` clears gold from the left quarter of every pose, where Krea
  dropped anklet gold on the tail's tip. With the tail over his back, the left quarter of `whip-c`
  is his hip and hind leg, and the hind band's lights (`#fda654` counts as gold) would be cleared.
  Leave the whip frames out of it.
- **Palette.** Every round 7 pose goes in `BRIGHTER`, folded to the master's colours. The fold
  recolours what is painted and adds nothing: a pose painted without the rim stays without it, which
  is why the rim is in the prompt.
- **One head, one body.** For `jawsRush` 5 to 7, paste the columns of `rush-a` ahead of the shoulder
  over the frame, moved up or down with that frame's back. For `dazed`, paste the columns of
  `dazed-a` behind the shoulder under each head.
- **A band that did not come.** Paste the master's: 26×17 px from columns 177 to 202, rows 101 to
  119 of `r6-croc-stand.png`, onto the near hind ankle. That works for a band; nothing so simple
  works for the rim.

## Before running

- **Test four first:** `scripts/batch20-test.json`, the batch's first four jobs. Look at them in
  this order.
  1. `r7-croc-bite-open`, beside `game-size/r6/r6-croc-bite-open-m-s2641.png` and the master. It has
     that painting's pose words and seed, so the only change is the design clause. Are the jaws
     still wide? Is there a copper band on the hind ankle? Pale blue on the back scutes? Is he
     browner and more finely shaded? Is he still about 1550 px long and whole?
  2. `r7-croc-rush-a`. Jaws wide and the legs in a stride: both at once.
  3. `r7-croc-whip-c`. Is it a strict side view, with the tail over his back and inside the picture?
     And, as the first short prompt on the master's seed: is he the master?
  4. `r7-croc-hurt-a`. Is the head thrown up, or is he standing calm a fourth time?
- **What to do with what comes back:**

| Seen in the test                                         | Do                                                                                                  |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| 1 has lost its pose (jaws shut, or standing)             | the clause is too long: put the lean clause in both files and run the test again                    |
| 1 holds its pose, without the band or the rim            | move that phrase to the front of the design clause, right after "crocodile", and run the test again |
| 1 holds, with band and rim                               | the approach works: run the batch                                                                   |
| 2 has the jaws but the legs stand                        | run the batch all the same: `rush-leap` and the four frames together show what Krea will move       |
| 3 turns toward the viewer                                | run the batch: `whip-c-sting` and `whip-c-s2641` are its second and third takes                     |
| 3 is flat but another animal, and 1 is nearer the master | take the whip from its four `-s2641` frames                                                         |
| 4 stands calm                                            | change `hurt-a` as its "if it drifts" says in both its takes, or leave hurt to code                 |

- **Run order** is the file's order: the test's four, the rest of the bite (2), the rush (6), the
  whip (8), hurt (3), the daze (5). About 13 s a painting on the pod, six minutes for all 28. The
  batch holds the test's four again: the same words and seed, so the same four paintings.
- **Seventeen jobs share seed 2641 and seven share 2602 on purpose** (see "Seeds").
- **Paint it lit, tint it in code,** as in rounds 4 to 6: no job says "night".

## Risks

- **Nothing is tested.** The prompts are about a third longer than the longest that took a pose and
  about three quarters the length of the shortest that did not.
- **The legs.** Round 6's two crawl steps differ by a few pixels. If the rush comes back as one pose
  four times, there is a loop with no new legs at all: the head of `r7-croc-bite-open` pasted on
  round 6's `crawl-a`, the master, `crawl-b` and the master, which are the master's own animal with
  his band and rim.
- **The tail over the back** is a pose no crocodile takes, and Krea may not have it from the side.
  The whip then keeps `whip-a`, `whip-b` and the tail of `whip-b` turned in code.
- **Hurt** has failed three times. It is the first time the pose leads.
- **The hind band may come gold,** or on both hind legs, or as a second gold band on a front leg:
  the clause now names three bands in three metals. Recolour or clear it in the sheet tool.
- **Red can fall under the key.** A mouth or a tongue painted salmon is cut out with the ground:
  check both after the key (2642 and 2644 painted salmon mouths in round 6).
- **Not in this round:** `r6-croc-ko-back-s2633` has no hind band either (and no rim to show, lying
  on his scutes). Paste the master's band on it, or paint it again on seed 2633 with round 6's pose
  words and this round's design clause.

## Results

All 28 jobs ran on the pod. One crocodile throughout, the pale rim on the scutes held wherever the
back shows, and the gold band stayed on his near front wrist; the hind band came only on `rush-a` and
`whip-a`. `tools/tonle_sap_round7.py` cuts
the fourteen kept into `game-size/r7/` at round 6's scale.

| Move | Kept                                         | Not kept                                                                              |
| ---- | -------------------------------------------- | ------------------------------------------------------------------------------------- |
| bite | `bite-open`                                  | `bite-open-lean`: brighter, its rim blue; `bite-shut`: his standing pose's jaws serve |
| rush | `rush-a` to `rush-d`, four real strides      | `rush-leap`, `rush-a-s2643`, `rush-c-s2643`: the tail off the painting's edge         |
| whip | `whip-a`, `whip-b`, `whip-c-sting`, `whip-d` | `whip-c` and the four `-s2641`: the tail off the painting, or no swing at all         |
| hurt | `hurt-a` (head thrown up), `hurt-b` (ducked) | `hurt-a-s2602` and `hurt-b-s2602`: tail or snout at the painting's edge               |
| daze | `dazed-a` to `dazed-c`                       | `dazed-a-s2633`, `dazed-b-s2633`: second takes, no better                             |

The legs move, no mouth was keyed out, and the tail over the back came from the side on
`whip-c-sting`, its second take; hurt, led by its pose, held at last. One risk came true: the third
band came copper on his far front wrist, not on the near hind leg, in all but `rush-a` and `whip-a`,
so only those two poses of this round have the hind anklet that round 6's standing and crawling
poses wear.
