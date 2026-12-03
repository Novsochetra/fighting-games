# Tonle Sap, round 8: the Crocodile King's standing pose and crawl steps, in round 7's design

Eleven Krea jobs in `scripts/batch21.json` (names `r8-croc-…`), all of them the Crocodile King:
his standing pose and his two crawl steps painted again, three takes of each, and the two frames of
his moves that wear an anklet painted again without it. His sheet
(`tools/croc_king_sheet.py`) takes those three poses from round 6 and his moves from round 7, and
the two rounds dressed him differently. Round 6's three wear a copper anklet on the near hind leg;
his moves, but for two frames, do not. So the anklet comes and goes each time he passes from his
idle or his walk into a move. Painted out in code it leaves a smear. Painted again in round 7's
design, the three poses match his moves, and with the two frames painted again no pose of his wears
it.

Run them on the RunPod pod as round 7 was:

```sh
COMFY_URL=https://<pod>-8188.proxy.runpod.net python3 scripts/gen.py scripts/batch21.json
python3 scripts/fetch.py batch21
```

There is no test file: eleven paintings are two and a half minutes on the pod. The file's first
three jobs are one whole take, on round 7's own seed, so look at those three first ("What to check
in the results"). The two moves come last.

Written on 2026-12-03 and not painted yet: every "pass" below says what to look for, and nothing
here has been seen to work. Nothing in the game changes until the paintings are cut and
`tools/croc_king_sheet.py` builds his sheet from them ("Into the sheet").

Sizes, as in round 7: a `21:9` painting is 1600×688 on the pod, and the cut is 0.232
(`tools/tonle_sap_round6.py`), which makes a crocodile painted 1550 px long 360 px. "At the cut"
below means those pixels, the sheet's own; one of them is 4.3 px of the painting.

## What the art we have says

Measured with PIL from the cut-outs in `game-size/r6/` and `game-size/r7/`, and looked at one by
one.

### Who wears what

| Pose                               | Prompt, seed | Anklet on the near hind leg                  | Copper on the far front wrist |
| ---------------------------------- | ------------ | -------------------------------------------- | ----------------------------- |
| `r6-croc-stand`                    | long, 2602   | yes: columns 177 to 202, rows 101 to 119     | a sliver ahead of the gold    |
| `r6-croc-crawl-a`                  | long, 2602   | yes: columns 166 to 187                      | hidden                        |
| `r6-croc-crawl-b`                  | long, 2602   | yes: columns 177 to 198                      | hidden                        |
| `r6-croc-ko-back-s2633`            | short, 2633  | no                                           | hidden                        |
| `r7-croc-bite-open`                | short, 2641  | no                                           | yes                           |
| `r7-croc-rush-a`                   | short, 2641  | **yes**: columns 155 to 169, rows 105 to 122 | yes                           |
| `r7-croc-rush-b`, `-c`, `-d`       | short, 2641  | no                                           | yes                           |
| `r7-croc-hurt-a`                   | short, 2641  | no                                           | yes                           |
| `r7-croc-hurt-b`                   | short, 2641  | no                                           | hidden                        |
| `r7-croc-dazed-a`, `-b`, `-c`      | short, 2641  | no                                           | hidden                        |
| `r7-croc-whip-a`                   | short, 2602  | **yes**: columns 170 to 189, rows 133 to 143 | a sliver                      |
| `r7-croc-whip-b`, `-c-sting`, `-d` | short, 2602  | no                                           | yes                           |

Every one of the eighteen wears the gold band on his near front wrist, and all but `ko-back`, who
lies on his scutes, the pale rim: 452 to 510 pale blue pixels on round 6's three and 502 to 882 on
round 7's fourteen (blue over 140 and 40 above red).

Three things follow:

- **Round 7 is not one design throughout.** Two of its fourteen wear the hind anklet:
  `r7-croc-rush-a` and `r7-croc-whip-a`, each a copper band 15 to 20 px wide just above the near
  hind foot, and both are in the sheet as painted (`jawsRush` frame 4, `tailWhip` frame 1). Round
  8 paints both again: see "The two moves that wear the anklet".
- **The words do not decide the anklet.** Round 6 never asked for it and seed 2602 drew it on three
  poses of four. Round 7 asked for it in every prompt and it came on two of the fourteen kept. So
  round 8 takes the phrase out, says nothing about the hind legs' dress, and paints each pose on
  three seeds.
- **The far wrist's copper shows only where the far front foot stands clear of the near one.** It
  is hidden in four of round 7's poses and in both of round 6's crawl steps. A pose that hides it
  is not a miss; a far band painted gold is.

The cut-outs of round 7 are mostly a little darker and less yellow than round 6's (their mean
colour `#4d3f2b` to `#5a4a35` against the master's `#554734`), with a greyer belly. The sheet tool
folds every pose to one palette, so that difference does not reach the game.

### The three poses to match

At the cut, with the snout tip in column 364 or 365 of a 371×160 cut-out. The feet are measured
five rows above the lowest toe.

| Measure                                            | `stand` | `crawl-a` | `crawl-b` |
| -------------------------------------------------- | ------- | --------- | --------- |
| Length, snout tip to tail tip                      | 359     | 360       | 362       |
| Height, the back's top to the lowest toe           | 75      | 77        | 76        |
| Near front foot's middle, behind the snout tip     | 84      | 78        | 83        |
| Near hind foot's middle, behind the snout tip      | 167     | 184       | 169       |
| The two near feet apart                            | 83      | 106       | 86        |
| The tail's underside above the lowest toe          | 6       | 9         | 8         |
| Ground left of the tail tip and right of the snout | 6 and 6 | 5 and 6   | 4 and 5   |

In the painting that is a crocodile 1547 to 1560 px long and 323 to 332 tall, his near feet 358,
457 and 371 px apart, with 17 to 26 px of ground at each end.

- **The standing pose** is low and long: the belly 14 px above the feet between the legs, the tail
  level and nearly on the ground, the head level with its top 64 px above the feet (the back's top
  is 75), jaws shut with the teeth showing along the lip, the far front foot a little ahead of the
  near one. The gold band's middle is 96 px behind the snout tip.
- **`crawl-a` is a small stride,** not a wide one: the near front foot 6 px ahead of where the
  standing pose has it and the near hind foot 17 px behind, the front toes 3 px lower.
- **`crawl-b` is nearly the standing pose:** each near foot within 2 px of it, though it was asked
  with its feet "almost touching". Round 6's walk is one step and two poses that stand.
- **Round 7's legs moved far more.** On seed 2641 a pose that leads the prompt drew real strides,
  and `r7-croc-rush-a` is 99 px tall against the master's 75, its hind foot hanging 17 px below the
  others. `frame()` in the sheet tool stands every pose on its lowest pixel, so a foot that hangs
  lifts his whole body by as much for that frame, and the walk would jump. Hence "all four feet
  flat on one level line" in every prompt of this round, and no "far" on the legs.

### What round 7 found, for this round

- **Short prompts that lead with the pose took every pose,** at 152 to 170 words. Round 6's long
  shared block (228 to 246 words, the pose after 38 words of design) held him in his standing pose
  on every seed. Standing is what Krea draws when unsure, so the standing pose is this round's
  safe job and the crawl steps are its bet.
- **The rim came on all fourteen** with "warm lamp-lit colours with pale blue moonlight on the top
  edges", and the dense shading with "detailed like a modern 16-bit fighting game". Both stay,
  word for word.
- **He fills the painting whatever the framing clause says:** 1550 px of 1600, not two thirds. The
  clause is what keeps his ends inside at all, so it stays as it is, and the ground at each end is
  the first thing to check.
- **Seeds, with that framing clause and the tail behind him.** 2641: every calm pose came whole
  (`hurt-b` and the three dazes: 5 to 11 px of ground at each end at the cut). 2602: `whip-d`
  whole with 9 px at each end, but both its hurt takes ran the tail or the snout to the edge.
  2633: its two daze takes were set aside as no better, with no edge named, and round 6's
  `ko-back` came whole on it. 2643: both its takes ran the tail off the edge, so it is not used
  here.

## The Crocodile King: three poses, three takes

1. **One crocodile a painting, one job a pose.** As round 7.
2. **Round 7's prompt with the pose changed and one phrase gone.** The opening, the framing clause
   and the ending are round 7's letter for letter. The design clause is round 7's without "a
   burnt-orange copper band on its hind ankle", and nothing else moved: it is the clause that drew
   the fourteen poses these three must match.
3. **The pose leads,** with the one thing that must not be missed in capitals, as in round 7. The
   pose words are round 6's own for these three poses, cut short, with the feet's line added.
4. **Nothing says what he does not wear.** "No anklet" names an anklet. The hind legs are named
   only where the crawl needs them placed. A phrase for bare hind legs is kept back for a second
   run ("If it drifts").
5. **The legs are asked smaller than the rush's.** "Reached forward" and "stretched back", not "far
   forward" and "far back"; "crawling", not "running"; and every job keeps the feet on one line.
6. **Three takes, each a whole set on one seed.** The walk shows `crawl-a`, the standing pose,
   `crawl-b` and the standing pose again, so the three should be one animal with only its legs
   moved. Take all three from one seed if one seed gives all three; mix seeds only for a pose no
   take of that seed got right.
7. **The cut makes them one size and one palette,** as now: each scaled to its round 6 pose's
   length, folded to the sheet's colours, outlined.
8. **The two moves are round 7's own jobs again.** `r8-croc-rush-a` and `r8-croc-whip-a` are the
   prompts of `r7-croc-rush-a` and `r7-croc-whip-a` on their seeds, with the hind band's phrase
   taken out and not a word else changed. One take each: they are the jobs that drew the two
   poses, and a second seed would draw another pose for a loop whose other frames stay.

The nine prompts of the three poses are 159 to 168 words, inside the 152 to 170 that took every
pose in round 7. The two moves' are round 7's less the phrase's eight words: 151 and 161.

### The blocks

`batch21.json` was generated from one copy of each. The design clause is letter for letter the
same in all eleven jobs, and the framing clause and the ending in the nine of the three poses and
in `r8-croc-rush-a`. `r8-croc-whip-a` keeps the framing clause and the ending of round 7's tail
jobs, which ask for room above the tail: see its prompt.

The design clause, round 7's without the hind band:

```text
dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right
```

The framing clause, round 6's own, as in round 7:

```text
the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout
```

The ending, round 7's:

```text
its long tail straight out behind it, dark outlines, rich colours
```

### Seeds and takes

- **2641, the first take.** Ten of round 7's fourteen kept poses are its paintings, so it is the
  seed likeliest to draw their animal, and its calm poses all came whole. It drew the anklet once
  in ten.
- **2602, the second.** The master's seed and the whip's: four of round 7's kept poses, three of
  them with the far wrist's copper clear of the gold, and `r7-croc-whip-d` is nearly a standing
  pose already. It is also the seed that drew the anklet unasked in round 6 and ran two hurt takes
  to the painting's edge, so judge its ends and its hind leg first.
- **2633, the third.** `ko-back`'s seed, whose painting stays in the sheet. Round 7 ran two daze
  takes on it and named no edge among their faults.

A take is the three jobs of one seed. The first take has the plain names; the others carry their
seed, as round 7's second takes did.

| Job                     | Seed | Words |
| ----------------------- | ---- | ----- |
| `r8-croc-stand`         | 2641 | 159   |
| `r8-croc-crawl-a`       | 2641 | 160   |
| `r8-croc-crawl-b`       | 2641 | 168   |
| `r8-croc-stand-s2602`   | 2602 | 159   |
| `r8-croc-crawl-a-s2602` | 2602 | 160   |
| `r8-croc-crawl-b-s2602` | 2602 | 168   |
| `r8-croc-stand-s2633`   | 2633 | 159   |
| `r8-croc-crawl-a-s2633` | 2633 | 160   |
| `r8-croc-crawl-b-s2633` | 2633 | 168   |
| `r8-croc-rush-a`        | 2641 | 151   |
| `r8-croc-whip-a`        | 2602 | 161   |

The last two are the moves, each on the seed that drew it in round 7.

## The jobs

For each: what it is for, the painting, where it goes in the sheet, what a pass looks like,
wording to try if it drifts, and the prompt as it stands in `batch21.json` (the runner adds the
magenta ground's words to a job marked `"magenta": true`; no prompt says "magenta" or "pink"
itself). The three takes of a pose share its prompt and differ only in the seed; the two moves
have one take each.

### `r8-croc-stand`, `-s2602`, `-s2633`

- **For:** the standing pose, in place of `r6-croc-stand`: `stand` in `tools/croc_king_sheet.py`.
  It is the pose he is seen in most, and the one every other is measured against.
- **Painting:** `21:9`, seeds 2641, 2602 and 2633, flat magenta (`"magenta": true`), 159 words
- **Into the sheet:** all four frames of `idle`, stretched a row or two as he breathes; every
  second pair of `walk` and `charge`; the first and last frames of `attack`, `slam`, `jawsRush`,
  `tailWhip` and `deathRoll`, and the first of `ko`; the snap, thrown forward 2 to 6 px; `hurt`
  frame 3; and squashed flat in the roll.
- **Pass:** `r6-croc-stand` again without its anklet. Whole, with ground at both ends. The near
  hind leg bare from thigh to toes. Gold on the near front wrist, and copper, not gold, on the far
  front foot where it shows ahead of it. Pale blue on the tops of the back scutes from neck to
  tail. Jaws shut, the head level, the tail level and low. Low on bent legs: about 325 px from the
  back's top to the toes in the painting, the two near feet about 360 px apart, all toes on one
  line.
- **If it drifts:** the anklet comes on all three seeds: add "its hind legs plain and bare" after
  "the far wrist" in the design clause of all nine and run again. The jaws part (seed 2641 parted
  them in the daze and the hurt, where it was asked): say "mouth closed". He stands tall on
  straight legs: say "legs bent and sprawled, belly low". The far foot hides its copper: not a
  miss, but prefer the take that shows it. No take passes: `r7-croc-whip-d` is a standing pose in
  all but name, 353 px long, with no anklet and the copper showing.

```text
pixel art, a huge crocodile STANDING STILL on all four legs with its jaws shut, low and calm, head level, its belly just clear of the ground, all four feet flat on one level line, its far front foot showing just ahead of the near one, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### `r8-croc-crawl-a`, `-s2602`, `-s2633`

- **For:** the crawl's stride, in place of `r6-croc-crawl-a`: `stepA` in the sheet tool. The near
  front leg forward, the near hind leg back.
- **Painting:** `21:9`, seeds 2641, 2602 and 2633, flat magenta (`"magenta": true`), 160 words
- **Into the sheet:** `walk` and `charge` frames 0 and 1, the second lifted 1 px; `slam` frames 1
  and 2; `deathRoll` frame 1.
- **Pass:** the same animal as that seed's standing pose, with its near feet farther apart: 430 px
  or more in the painting against the standing pose's 360 (round 6's were 457 against 358). All
  toes within 13 px of one line (3 at the cut, as round 6's), the belly as low as the standing
  pose's, and the whole no more than 345 px tall. Jaws shut. The hind leg bare, also where it is
  stretched out.
- **If it drifts:** a foot hangs below the others or he rises on straight legs, as in the rush: say
  "belly low, dragging its feet along the ground". The legs stand as in the standing pose: say
  "walk cycle contact pose" before "CRAWLING", or put "far" back before "forward" and "back". The
  anklet comes on this pose only: take another seed's stride, which costs the walk less than the
  anklet does.

```text
pixel art, a huge crocodile CRAWLING in a wide stride with its jaws shut, its near front leg reached forward and its near hind leg stretched back behind its hip, all four feet flat on one level line, its belly just clear of the ground, head level, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### `r8-croc-crawl-b`, `-s2602`, `-s2633`

- **For:** the crawl's other step, in place of `r6-croc-crawl-b`: `stepB` in the sheet tool. The
  near feet drawn together under him.
- **Painting:** `21:9`, seeds 2641, 2602 and 2633, flat magenta (`"magenta": true`), 168 words
- **Into the sheet:** `walk` and `charge` frames 4 and 5, the second lifted 1 px.
- **Pass:** the same animal as that seed's standing pose, with its near feet no farther apart than
  the standing pose's (360 px in the painting) and nearer if Krea will: under 300 reads as a step.
  Round 6's own was 371, the standing pose again, so a take that only stands is no worse than what
  the sheet has. The back level, not humped, the toes on one line, jaws shut, the hind leg bare.
- **If it drifts:** it is the stride again: use the standing pose lowered 1 px in its place, as
  good as round 6's step. The back humps or the belly lifts: say "back flat and level". It is the
  standing pose on every seed and a real step is wanted: say "walk cycle passing pose, the near
  legs crossing under the belly".

```text
pixel art, a huge crocodile crawling with its legs GATHERED and its jaws shut, its near hind foot stepped forward under its belly and its near front foot back under its chest, the two near feet close together, all four feet flat on one level line, its belly just clear of the ground, head level, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

### The two moves that wear the anklet

Round 7's own prompts and seeds, less "a burnt-orange copper band on its hind ankle". The seed and
all the other words are shared with the painting each replaces, so the same pose should come back;
but a changed prompt is a new painting, and each must be judged beside the frames it sits between.
Both of round 7's paintings ran close to the edge: 4 to 13 px of ground at each end in the painting
(1 to 3 at the cut), and `whip-a` as little above its tail tip.

#### `r8-croc-rush-a`

- **For:** the rush's stride, in place of `r7-croc-rush-a`: `rushA` in the sheet tool. The jaws
  wide, the near front leg far forward, the near hind leg far back.
- **Painting:** `21:9`, seed 2641 (`r7-croc-rush-a`'s own), flat magenta (`"magenta": true`), 151
  words
- **Into the sheet:** `jawsRush` frame 4, the first of the loop's four (frames 4 to 7, four ticks
  each), before `r7-croc-rush-b`, `-c` and `-d`, which stay.
- **Pass:** `r7-croc-rush-a` again with its near hind leg bare: the jaws wide and the mouth dark
  red, the two near feet clearly farther apart than in `rush-b` to `rush-d`, gold on the near
  wrist, copper on the far one, the rim on the scutes. The animal of `rush-b` to `rush-d`, and
  their size: they are 358 to 361 px long at the cut, and round 7's `rush-a` was 368. Whole, with
  ground at both ends.
- **If it drifts:** the anklet is back: add "its hind legs plain and bare" after "the far wrist"
  and run it again. The tail or the snout is on the edge: the same. The legs stand or the jaws
  shut: keep `r7-croc-rush-a` and its anklet, or play the loop as `rush-b`, `rush-c`, `rush-d`,
  `rush-c`, which no anklet is in.

```text
pixel art, a huge crocodile RUNNING in a long stride, front leg reached far forward and hind leg stretched far back, its mouth WIDE OPEN, upper jaw raised high and lower jaw dropped, dark red inside, sharp teeth, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail tip and to the right of its snout, its long tail straight out behind it, dark outlines, rich colours
```

#### `r8-croc-whip-a`

- **For:** the tail lifting at a slant, in place of `r7-croc-whip-a`: `whipA` in the sheet tool.
- **Painting:** `21:9`, seed 2602 (`r7-croc-whip-a`'s own), flat magenta (`"magenta": true`), 161
  words
- **Into the sheet:** `tailWhip` frame 1, between the standing pose and `r7-croc-whip-b`, which
  stays.
- **Pass:** `r7-croc-whip-a` again with its near hind leg bare: the tail off the ground in a
  straight slant, its tip about as high as his back and inside the painting, the body and the
  head as the standing pose's, jaws shut, one eye. Gold on the near wrist, where the sheet tool
  sets this frame by it, and the rim along the tail's scutes too. Ground on all four sides, above
  the tail tip most of all.
- **If it drifts:** the anklet is back: as `r8-croc-rush-a`. The tail stays down, or leaves the
  painting: keep `r7-croc-whip-a` and its anklet for now, or build the frame in code as round 7
  planned, the standing pose with the columns behind his hip sheared up 20 px at the tip.

```text
pixel art, a huge crocodile with its tail RAISED at a slant, the long thick tail lifted stiff off the ground and pointing up and back, its tip as high as its back, standing braced, head low, jaws shut, dark khaki-olive crocodile, dark bronze armoured back with pointed scutes, pale cream jaw and belly, a bright gold band on its front wrist, a dull copper one on the far wrist, golden eye, ivory teeth, detailed like a modern 16-bit fighting game, warm lamp-lit colours with pale blue moonlight on the top edges, strict side view facing right, the whole animal from snout tip to tail tip inside the picture, small in the middle of the picture and only two thirds of its width, a wide empty margin to the left of its tail, above its tail tip and to the right of its snout, drawn flat like a paper cut-out, the tail never curling toward the viewer, dark outlines, rich colours
```

## What to check in the results

Take by take, 2641 first, each painting beside its round 6 cut-out and beside
`game-size/r7/r7-croc-bite-open.png` and `r7-croc-rush-b.png`. In this order, as the first two
throw a painting out whatever else it has:

1. **Whole, with ground all round.** Magenta between the tail tip and the left edge and between
   the snout and the right edge, 16 px or more of it in the painting (round 6's three had 17 to
   26), and above the back and below the toes. Nothing touches the painting's edge: a tip on the
   edge is a tip cut off.
2. **No hind anklet.** The near hind leg is scales from thigh to toes: no band, no ring, no patch
   of orange or gold just above the foot. Look 700 to 810 px behind the snout tip, where the
   master's was, and wherever the foot has gone in the crawl. No gold on the tail's tip either.
3. **The two front bands.** Bright gold on the near front wrist, about 90 px wide and 65 tall in
   the painting, 415 px behind the snout tip in the standing pose. Dull copper on the far front
   foot where it shows; never a second gold band.
4. **The pale rim.** Pale blue along the tops of the back scutes from the neck to the tail, and on
   the brow: 450 or more pale blue pixels at the cut, as round 6's three had. A back with no blue
   at all is another animal's.
5. **Round 7's animal.** A dark khaki head and flanks, a dark bronze back with one row of pointed
   scutes, a cream jaw and belly, an amber eye, the head about a quarter of his length. Not bright
   green, not yellow-bellied.
6. **Strict side view, facing right.** One eye, the tail a straight strip behind him and not
   curling toward us, the far legs behind the near ones.
7. **The pose, against its round 6 cut-out.** The measures in each job's "Pass". Above all the
   toes on one line and the height: a foot that hangs or a body that rises moves him in the sheet.
8. **One animal across a take.** Lay the take's three over one another by the snout tip: the head,
   the back's line and the tail should fall together, and only the legs differ.
9. **After the key.** No cast shadow left under the belly as a dark blob (round 7's rush and whip
   kept some), and no hole in him where the key took something painted pink.

Then choose one take for all three poses if one passes whole. If none does, mix: the standing pose
matters most, then the stride.

The two moves get checks 1 to 6 and 9 as well, and each its own "Pass": the pose of the painting it
replaces, beside the frames that stay.

## Into the sheet

For whoever cuts the paintings and changes `tools/croc_king_sheet.py`. None of it is done here.

- **The cut.** A `tools/tonle_sap_round8.py` like round 7's, writing the three kept to
  `game-size/r8/`. Round 6's 0.232 holds only where he is painted 1550 px long. Measure each
  painting from snout tip to tail tip and scale it to its round 6 pose's length: 359, 360 and 362
  px.
- **The poses.** `stand`, `stepA` and `stepB` in `POSE_FILES` point at the three in `r8/`.
  `onBack` stays `r6-croc-ko-back-s2633`: he wears no hind band there.
- **The two moves.** `rushA` and `whipA` point at `r8-croc-rush-a` and `r8-croc-whip-a`, if they
  pass. Cut `rush-a` to the length of `rush-b` to `rush-d` (358 to 361 px). Cut `whip-a`, whose
  length changes with its tail, until its head is as long as the standing pose's. Both are folded
  to the palette like every move, and `whip-a` is still set by its front band.
- **The palette.** `palette_of(poses['stand'])` is the sheet's palette, and every pose but the
  standing pose and the steps is folded to it (`BRIGHTER`). A standing pose from a short prompt
  brings round 7's browner colours. To keep the sheet's colours where they are, keep
  `r6-croc-stand.png` as the palette's source only and fold all the others to it, the three new
  ones too. To let him turn a little browner, take the palette from the new standing pose.
- **Where a frame stands.** The standing pose and the steps are centred on their own width, which
  is right while each is cut to its round 6 length. The whip, the hurt and the daze are set by his
  front band against the standing pose's, and follow the new one's by themselves.
- **The feet.** `frame()` stands a pose on its lowest pixel. Round 6's steps ride 3 and 2 px
  higher than the standing pose (the tail's underside 9 and 8 px above the lowest toe against 6),
  which is part of the walk's bob. Compare the new ones and trim a toe that hangs lower.
- **Then** build the sheet, pack it (`tools/pack_enemy_sheets.py`), watch the idle, the walk and
  the hand-over into each move in the game, and run `npm run check`. No strip changes its length,
  so `enemy-sprites.js` stays as it is. Art redone is a patch version.

## Risks

- **Nothing is tested.** No short prompt has asked for the standing pose or a crawl yet.
- **The crawl's legs are the likeliest miss,** in one of two ways. They may not move: round 6's
  barely did, and then the walk is as it is now, less the anklet. Or they may move as the rush's
  did, a foot in the air and the body up, which the sheet cannot use as a walk. The words sit
  between the two rounds' and three seeds are the hedge.
- **The ends.** He is painted 1550 px long in a 1600 px painting, so there is about 25 px to spare
  at each end and a longer tail takes it. Round 7 lost at least five takes to a tail or a snout at
  the edge. Seed 2602 is the likeliest to lose one here.
- **The anklet may come unasked,** as it did in round 6. Taking the phrase out lowers the odds; it
  does not make it impossible, least of all on 2602 and in the stride, where the hind leg is named
  and stretched out.
- **The two moves are the anklet's own seeds and words.** Each is the one pose of its seed's ten
  or four kept that drew it, asked like all the others. Whether the phrase drew it there, or the
  seed and the pose did, is what these two jobs find out. And they are new paintings: the stride
  or the slant may come back another size or another pose, with one take each and both of round
  7's at the painting's edge.
- **The far band may hide** behind the near leg, most of all in the crawl. Round 6's steps hid it
  too.
- **One animal across the three.** Stand and steps alternate every few ticks, so a head or a tail
  that differs between them shows as a flicker. Round 6's three came from one seed and still
  differ a little in the head. Taking a whole set from one seed is the guard; pasting the standing
  pose's head on both steps in the sheet tool is the way out.
- **Colour.** Round 6's short prompts painted him a brighter green and round 7's a browner khaki.
  The fold to the palette takes both.

## Not in this round

- **`r6-croc-ko-back-s2633`** has no hind band and stays. It shows no copper either, his far front
  leg being behind the near one.
- **The far wrist's copper** shows in ten of round 7's fourteen poses and hides in `hurt-b` and the
  three dazes. Nothing here changes that.

## Results

Not painted yet.
