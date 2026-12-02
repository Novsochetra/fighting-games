# Tonle Sap, round 5: the boss, the raid's effects and what the review found missing

26 Krea jobs in `scripts/batch18.json` (names `r5-…`, seeds 2501–2526), written from the Fable 5.2
review of the mission as it now plays: piers, raft, obstacles and the gyrocopter's raid are in the
game, and these are the pieces still drawn from code or stand-ins, or missing outright. Run them on
the RunPod pod as round 4 was: `COMFY_URL=https://<pod>-8188.proxy.runpod.net python3
scripts/gen.py scripts/batch18.json`, then `python3 scripts/fetch.py batch18`.

The rules of round 4 hold:

- **Paint it lit, tint it in code.** No keyed job says "night". They ask for warm lamp-lit colours
  with pale blue moonlight on the top edges, and `tools/tonle_sap_sprites.py`'s night tint
  (strength 0.4–0.6, lamps and flames kept out of it) puts them in the storm.
- **Light is painted on black, not on magenta.** `r5-croc-glints`, `r5-bomb-mark` and
  `r5-torch-flame` sit on flat `#000000`, are scaled without a key and drawn with `lighter`.
- **One thing in every frame.** A frame sheet asks for "the same … in every frame", same size cells
  and one baseline; Krea holds a character across key poses but not across the small steps of a
  walk, so the boss jobs ask for poses, and loops (crawl, swim) come from two poses and code.

Sizes: a `21:9` painting is 1568×672, so a row of 4 cells is 392 px a cell, of 6 cells 261; a
`16:9` sheet is 1368×768. Every keyed sheet goes through `scripts/purekey.py` first (Krea's pink is
a little off magenta), then `painting_layers.py key <scale>`, `pieces` where it holds more than one
thing, the palette fold (32 colours a sprite, warm accents folded apart) and, for anything that
fights or flies, the 1 px `#040000` outline. "At ×2" means drawn at the fighters' density, the
sheet's pixels twice the game's (like `assets/sprites/fx/`); everything else is one sheet pixel to
one world pixel (like `assets/sprites/lake/`).

## The jobs

### Croc's Pool: the Crocodile King

The Naga stands in for him today. He is long and low (the plan's 256×112 frames were too big beside
a 60 px hero; the review sets 192×80), on the raft at the deck line, and comes up out of the water.

| Name              | Use                                                                                      | Final game size                                                                                                   | How to cut                                                                                                                 | What it must show                                                                                                    |
| ----------------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `r5-croc-poses-a` | boss strips: idle (frame 1), crawl (2 and 3, looped), bite (4)                           | 192×80 frames at ×2 (384×160 cells)                                                                               | `purekey`, `key 0.98`, cut in fourths, feet on row 150 of each cell, fold, outline; night tint 0.4                         | the same crocodile, jaws shut; left leg forward; right leg forward; jaws wide open                                   |
| `r5-croc-poses-b` | tail sweep (1 wind-up, 2 sweep), hurt (3), knocked out (4)                               | same                                                                                                              | same                                                                                                                       | tail pulled back; tail swung round to the front; head thrown back; flat on its side                                  |
| `r5-croc-poses-c` | dive (1), rise (2), death roll (3, spun in code), swim low (4, under the swell)          | same, the water line on the bottom                                                                                | same; frames 1, 2 and 4 are drawn behind `pool-water` so the cut-off bottom sits under the swell                           | nose-first dive; bursting up jaws to the sky; belly up; only the back and eyes above the water                       |
| `r5-croc-fx`      | boss telegraphs and hits: bubbles, under-water shadow, eruption, tail swoosh, ring, bite | at ×2: bubbles 16×24 6f, shadow 96×20 2f, eruption 64×96 6f, swoosh 96×48 5f, ring 128×40 6f, bite flash 48×48 3f | `purekey`, `key`, `pieces` row by row, each row scaled to its size and packed as one fx strip each in `assets/sprites/fx/` | six rows: bubbles rising and popping; a dark croc shadow; a water eruption; a tail swoosh; a spray ring; a bite star |
| `r5-croc-glints`  | the eyes in the dark water before he rises: the dive's tell                              | 12×4, 2 frames                                                                                                    | no key, scale so the pair is 12 wide, drawn with `lighter`                                                                 | two glowing slit-pupil eyes, open and half shut, on black                                                            |

### Water

| Name            | Use                                                                                          | Final game size | How to cut                                                                                                      | What it must show                                                        |
| --------------- | -------------------------------------------------------------------------------------------- | --------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `r5-pool-water` | the near swell in front of the raft in Croc's Pool, see-through over the raft's logs, drifts | 504 × 24 strip  | `purekey`, `key 0.3214`, keep the water band, `tile` so its ends meet; drawn like `lake-front.png` at 0.7 alpha | rippling teal water with lily pads and two lotus flowers, silver ripples |
| `r5-lake-chop`  | replaces the flat `lake-front.png` on the boat chase: a storm swell with crests              | 504 × 20 strip  | same; the drift in `src/render/scene/lake.js` animates it                                                       | choppy dark waves with short white crests, even all along                |
| `r5-bow-spray`  | spray at every moving boat's stem and ahead of a drifting log (now one still frame)          | 40×20, 4 frames | `purekey`, `key 0.1`, cut in fourths, crest to the right; drawn turned for boats going left                     | spray curling forward off a bow, a looping splash                        |
| `r5-wake-trail` | the foam behind every moving boat (now one still frame)                                      | 96×12, 3 frames | `purekey`, `key 0.18`, cut in thirds, thick end on the right                                                    | a foam trail thinning to the left, shifted a little each frame           |

### The gyrocopter's raid

| Name             | Use                                                                              | Final game size | How to cut                                                                                             | What it must show                                              |
| ---------------- | -------------------------------------------------------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| `r5-bomb-spin`   | the falling bomb, tumbling (now one still frame with a code spark)               | 16×16, 4 frames | `purekey`, `key`, cut in fourths, each scaled to 16 tall, outline                                      | an iron bomb turning a quarter a frame, pale rim, lit fuse     |
| `r5-bomb-mark`   | the warning on the deck under a bomb (now drawn as red bars in code)             | 32×10, 3 frames | no key, scale to 32 wide, `lighter`                                                                    | a red-orange target ellipse on black closing to a bright point |
| `r5-blast-smoke` | two frames after `blast.png`'s fourth, so the smoke thins instead of popping out | 56×52, 2 frames | `purekey`, `key`, cut in halves, centred in 56×52 cells like `blast.png`                               | a smoke cloud with dying embers, then wisps                    |
| `r5-water-blast` | a bomb that falls in the lake (now only a splash and rings)                      | 48×72, 6 frames | `purekey`, `key 0.18`, cut in sixths, bottoms on the water line                                        | flash, a water column shooting up, falling back, rings         |
| `r5-deck-fire`   | the fire a blast leaves on a deck (now 4 frames that barely move)                | 24×32, 6 frames | `purekey`, `key`, cut in sixths, bases on one row                                                      | flames clearly different in each frame, smoke and sparks       |
| `r5-scorch`      | the mark left when the fire dies                                                 | 28×6            | `purekey`, `key`, trim                                                                                 | a low burnt patch on planks with a few embers                  |
| `r5-gyro-rotor`  | the rotor drawn apart from one body, so the body never boils                     | 72×24, 3 frames | `purekey`, `key`, cut in thirds, hub in the same place; scale to match `gyro.png` (about 1.6× its cut) | a rotor blur, the hub fixed                                    |
| `r5-gyro-hit`    | the gyrocopter damaged and going down when a bomb is hit back into it            | 72×62, 2 frames | `purekey`, `key`, cut in halves, outline, facing right like `gyro.png`                                 | smoking, burning, nose down, rotor bent                        |

### Obstacles, gates and the market road

| Name                    | Use                                                                                                         | Final game size                 | How to cut                                                                                         | What it must show                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------- | -------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `r5-breakables-broken`  | the barrel's and basket's broken frames (now a 7 px heap of shards) and a cracked barrel for its first blow | 48×30 cells, 3                  | `purekey`, `key`, `pieces`, each on the bottom row of a 48×30 cell in `breakables.png`'s order     | smashed staves and hoops; a split basket with fish; a cracked, leaning barrel |
| `r5-speedboat-sink`     | a raiders' engine boat sinking (none sink today)                                                            | 140×56, 3 frames                | `purekey`, `key 0.36`, cut in thirds, the water line on the bottom row, drawn under the swell      | holed and smoking; bow up; only the bow out                                   |
| `r5-market-raft-ground` | the Floating Market's own road instead of the village's boardwalk                                           | 137×72 cross-section that tiles | `purekey`, `tile` like `ground.png`, its first full row printed for `groundTop`                    | bamboo lashed into a floating walkway over dark water                         |
| `r5-rope-bridge`        | dressing over the market's gaps (play stays the gap: drawn behind the jump)                                 | 44×16                           | `purekey`, `key`, trim                                                                             | a short sagging rope bridge between two posts                                 |
| `r5-lake-gate`          | the Tonle Sap's own entry and end wall, in place of the daylight sandstone `templeGate`                     | 82×112, whole and broken        | `purekey`, `key`, `pieces`, both on one baseline, night tint 0.5; props in `assets/sprites/props/` | a thatched village gate with lanterns, and the same gate smashed open         |
| `r5-log-variants`       | more drift hazards than one log: short, long beam, rolling                                                  | 60×20, 110×18, 90×23 4f         | `purekey`, `key`, `pieces`; the rolling log cut in fourths                                         | a short log, a long beam, a round log rolling                                 |

### Fronts and small life

| Name             | Use                                                                                         | Final game size                     | How to cut                                                             | What it must show                                   |
| ---------------- | ------------------------------------------------------------------------------------------- | ----------------------------------- | ---------------------------------------------------------------------- | --------------------------------------------------- |
| `r5-front-low`   | low front layers for the village, the lake and the pool that never cover the fighters' band | 504 × 32 strips, nothing over 30 px | `purekey`, `key 0.3214`, keep rows 184–216, `pieces` to place per zone | dark reeds, lotus, post stubs, a coconut, with gaps |
| `r5-torch-flame` | the forest pier's torch, burning (now still)                                                | 10×14, 4 frames                     | no key, scale to 14 tall, `lighter`                                    | a small flickering flame on black, base fixed       |
| `r5-rain-splash` | raindrops landing on the decks and the road                                                 | 7×5, 3 frames                       | `purekey`, `key`, cut in thirds                                        | a tiny crown of droplets, spreading, fading         |

## Already decided in code, not asked for

The fixes the review asked for that need no new art are in the game: the decks on the road's line,
the sliced props mended, the market pier's lanterns warm, the gyrocopter facing its way with one
body, the bomb lit with a fuse spark, the bow spray turned to curl ahead, the front layers lowered
out of the fight, the far layers drawn first, lightning flashing the whole scene, the raid ending at
the far bank, and the obstacles retuned (`src/data/lake-hazards.js`).

## Made on the pod (2026-12-02)

All 26 jobs ran on the RunPod pod, and 9 were made again with tighter wording
(`scripts/batch18b.json`, seeds 2527–2535). `tools/tonle_sap_round5.py` keys and scales each to
`game-size/r5/` in place of `scripts/purekey.py` (Krea's ground drifted from true magenta to a deep
pink, so every pixel of it is set to the key colour first). The pod's 21:9 paintings came out
1600×688, not 1568×672, so the scales are a little under those in the tables above (0.96 for 0.98,
0.315 for 0.3214); `sheets-round5/sheet-round5.png` shows them all.

| Asset                                            | Result | Note                                                                                    |
| ------------------------------------------------ | ------ | --------------------------------------------------------------------------------------- |
| `croc-poses-c`                                   | pass   | dive, rise jaws up, belly up for the roll, swimming low                                 |
| `croc-poses-b`                                   | weak   | seven crocodiles in two rows, not four poses: tail raised and low crouches to pick from |
| `croc-poses-a`                                   | weak   | four standing crocodiles; the legs barely move, the bite never opens                    |
| `croc-bite` (again)                              | weak   | jaws open wide with teeth, but only the front half fits each cell: a head over the body |
| `croc-fx`                                        | pass   | bubbles, a shadow on green to cut off, eruption, swooshes, a spray ring, bite stars     |
| `croc-glints`, `-loose` (again)                  | weak   | the eyes come inside drawn frames both times; cut the eyes out from inside              |
| `pool-water`, `lake-chop`                        | pass   | lily pads and lotus; choppy crests                                                      |
| `bow-spray`                                      | pass   | four curls; a piece of bow under each to trim                                           |
| `wake-trail`, `blast-smoke`, `water-blast`       | pass   |                                                                                         |
| `bomb-spin`, `bomb-turn` (again)                 | weak   | the bomb never turns: one still frame, spun in code                                     |
| `bomb-mark`                                      | fail   | painted on wooden boards                                                                |
| `bomb-mark-glow` (again)                         | pass   | three red rings on black; drawn squashed into ellipses on the deck                      |
| `deck-fire`                                      | fail   | each flame in a wooden box                                                              |
| `deck-fire-loose` (again)                        | pass   | six flames, clean                                                                       |
| `scorch`                                         | pass   |                                                                                         |
| `gyro-rotor`                                     | fail   | drawn from above, a cross                                                               |
| `gyro-rotor-side` (again)                        | pass   | a thin rotor bar, sharp then blurred                                                    |
| `gyro-hit`                                       | fail   | another machine and a soldier for a pilot                                               |
| `gyro-hit-match` (again)                         | pass   | the same pale fin and red-scarfed pilot, smoking and burning                            |
| `breakables-broken`                              | weak   | the barrel and basket are hardly broken                                                 |
| `speedboat-sink`                                 | pass   | three stages going down; a smaller boat than `speedboat.png`                            |
| `market-raft-ground`, `rope-bridge`, `lake-gate` | pass   | the gate whole and smashed                                                              |
| `front-low`                                      | pass   | low reeds, lotus and post stubs                                                         |
| `torch-flame`, `-loose` (again)                  | weak   | the flames come in drawn frames both times; cut the flame out from inside               |
| `rain-splash`                                    | fail   | painted on planks                                                                       |
| `rain-splash-key` (again)                        | pass   | three tiny splashes                                                                     |
| `log-variants`                                   | pass   | short log, long branch, four rolling logs                                               |
