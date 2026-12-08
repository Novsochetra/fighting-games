# Koh Ker, round 1: the whole stage

129 Krea jobs in `scripts/batch1.json` (names `kk-…`), in order from low risk to high risk, to run
as one batch in one pod session: there is no test run and no later round. The 17 riskiest prompts
are in it more than once: 15 have a `-b` twin on the next seed and the two door buildings have a
`-b` and a `-c`, so the best is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit for every zone's ground, the two lifts and the tall pictures that scroll past them, the
cover raiders hide behind, small dressing for the tiles, things to break, things that are alive,
storm, light and dust effects, loot, three new raiders, the boss's reference pictures, and the two
door buildings. All of it is our own design: no character, vehicle, logo or picture of another
game is asked for, and none of the reference pictures in `../tile-reference/` is sent to Krea (no
job uses `init`).

**Seeds.** The mission's range is 2701–2799, 99 seeds for 129 jobs. Jobs 1–99 take 2701–2799 in
order; the last 30 jobs (the high-risk ones) start again at 2701 and end on 2730. A seed used
twice is used by two different prompts, which gives two unrelated pictures. A twin always sits on
the seed after its original.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/koh-ker
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about 28 minutes. Paintings land in
`~/ComfyUI-Shared/output/koh-ker/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Preah Vihear's, with the
output folder changed to `koh-ker` and nothing else.

## Rules in every prompt

- **Paint it lit, and say from where.** One sun on the upper left, behind the hero; the storm comes
  from the right. Every prompt has one of these, word for word, or the same light said for its own
  kind of picture (a rim on a front layer, "from the upper left on each" on a sheet of small
  things):
  - Jungle Road: "soft green-gold morning sunlight slanting from the upper left with cool
    blue-green shadows on the right sides and undersides",
  - The Moat and the hoist's foot: "bright warm late morning sunlight from the upper left with cool
    teal-blue shadows on the right sides and undersides",
  - Lower Tiers and the lower shaft: "hard white-gold midday sunlight from high on the upper left
    with short cool teal-blue shadows on the right sides and undersides",
  - Upper Tiers, the upper shaft and The Summit: "fierce white-gold storm light from the upper left
    with a hot pale gold rim on the left edges and deep teal-slate shadows on the right sides and
    undersides",
  - things used in every zone: "warm white-gold sunlight from the upper left with cool teal-blue
    shadows on the right sides and undersides"; code tints them to the zone.
  - Four prompts say their light another way, on purpose. `kk-door-entry` is lit "from the upper
    right": the game turns the entry building round, and then it is lit from the upper left like
    the road it stands on. `kk-fx-lightning`, `kk-fx-rain` and `kk-fx-boss-light` are light
    themselves: "cold white and pale ice-blue storm light".
- **Rust-red, honey-buff, olive and sage, white-gold, teal, slate-blue.** "No pink, no purple" is
  in all 129 prompts. The storm plates and the lightning add "no violet"; `kk-sky-storm` adds "no
  magenta".
- **No black areas.** Shade is teal-blue or teal-slate. Doorways are "warm brown shadow and not
  black"; the tunnel's wall is "clearly blue-brown and not black".
- **The hero's green is his alone.** Leaves are "olive, sage and bottle green … with straw-gold dry
  leaves and no bright emerald green".
- **Still air, then wind from the right.** Up to the Lower Tiers nothing leans. From the Upper
  Tiers on, grass, tarp corners, rope ends and flames lean to the left.
- **No mist, light shaft, glow, lightning or rain in a plate or on a sprite.** They are pictures on
  flat black, drawn additive (`lighter`) in code. Flames on sprites are "small hard-edged flames
  only and no glow painted around them".
- **Body only.** Lifts, raiders and the boss say "no glow, no dust, no motion lines … nothing
  touching the edges of the picture … whole and complete".
- **Only the looters.** Carvings are "leaf scrolls" and "lotus petals" with "no figures, no faces".
  A statue is only "an empty pedestal with two broken stone feet". "No flags" is in every prompt
  that could grow one; there are no banners, signs or marker stones.
- **Nothing woven or meshed.** "Solid shapes with no nets". Open timber and bamboo frames are fine.
- **No ladders.** In every terrain, scaffold and lift sheet. Scaffolds are "every bay square and as
  tall as a standing fighter so it reads as a scaffold and not as a ladder".
- **Flat side view for tiles.** "Flat with no perspective, only the front faces are visible and the
  top surfaces are not visible"; seamless edges are said in words; the side that joins another tile
  is "cut off perfectly straight and flat".
- **A broken thing is one thing in two or three states, left to right**, or two things in two rows.
- **Doors stand flat.** Both door prompts say: "the steps and the building stand together on one
  flat level ground line along the very bottom, nothing under them, no roots, no rocks, no leaf
  piles, no slope, the bottom edge is a straight horizontal line", and ask for no plant, jar or
  rubble at the building's foot.
- **Cover is big enough to hide behind.** The three cover sheets say "a solid bulky mass a little
  taller than a standing fighter and wider than it is tall, with no gaps or holes through it, so
  that a raider can crouch hidden behind it".
- **No text anywhere.** "No text" is in all 129 prompts.
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Preah Vihear. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184,
every backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters,
props, platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One
terrain block is 16 w.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall.

A hiding obstacle is never cut smaller than 72 s tall and 60 s wide (36 × 30 w).

## The cut plan

The tools are the ones Preah Vihear's export used (`../phnom-kulen/scripts/purekey.py`, `match.py`,
`painting_layers.py`, and `../preah-vihear/quality/tools/`). In this order, so each step can be
looked at before the next:

1. **Look first.** Make contact sheets (`sheets/kk-1.png` …) of all 129 paintings. Throw out
   anything with a letter, a flag, a face in a carving, a ladder, pink, or black shade. Of each
   pair of twins keep the better; of each door's three, the one whose bottom edge is straightest.
2. **Plates** (no key): the four skies, the two cards, the two tall shaft plates, the fills and
   back walls, the water. `plate` or a plain scale; then the palette fold (48 colours).
3. **Doors.** `purekey`, `key`, then check the bottom row: the steps' foot and the building's foot
   must lie on the sprite's last row from end to end, with nothing under them. Trim any stray
   pixels under that line by hand; never accept a door that needs ground painted in under it.
   `tools/side_doors.py` prints `opening` and `steps`. `kk-door-entry` is flipped for the game.
4. **Tile kit.** `purekey`, measure one block in each sheet and scale it to 16 w, crop each band on
   a joint, `tile`. Lay each zone's kit out as its map says and look at the seams before any
   dressing goes on.
5. **Layers and set pieces.** `purekey`, `key 0.3214`, `pieces`, `place`, haze toward the zone's
   haze colour, `groundhaze` from row 100 down.
6. **Sprites.** `purekey`, `key`, `pieces`, palette fold (32 colours), `match` with `strength=0`,
   the dark outline where the sheet did not give one. Covers are measured against the 30 w hero.
7. **Effects on black.** Scale only, no key; `pieces` by brightness.
8. **In the game.** Each zone is looked at against Preah Vihear's and Ta Prohm's in the same
   build: the hero must read against every back wall and every sky.

## The jobs

Parallax 1.0 is the play plane. `once` means drawn one time at its place. The second column is the
seed, or the seeds where the job has twins. The tables are by zone; inside each, in the batch's
own order.

### Whole road

| Name           | Seed       | Layer or use                                                                                                                         | Parallax | Final game size      | How to cut                                                                                        | What it must show                                                                                                                                                                                                    | Risk                                                                                              |
| -------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------- | -------------------- | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `kk-sky-road`  | 2701       | back plate of the Jungle Road (21:9, no key)                                                                                         | 0.03     | 504 × 216 w          | `plate <src> back-road.png 0 672 504 48`; never repeats at 0.03                                   | the tall dry jungle in morning haze with lemon and aqua sky gaps, and the pyramid's top tiers far off over the trees right of the middle (the goal, seen from the first step); the lowest quarter pale and plain     | low                                                                                               |
| `kk-sky-moat`  | 2702       | back plate of The Moat and of the first half of the hoist ride (21:9, no key)                                                        | 0.03     | 504 × 216 w          | `plate <src> back-moat.png 0 672 504 48`; `kk-pyramid` stands in front of its plain middle        | hot blue late-morning sky, white cumulus towers piling on the right, a low tree line with three brick tower tops at the far left, a plain middle, the lowest quarter pale                                            | low                                                                                               |
| `kk-card`      | 2703       | mission card (16:9, no key)                                                                                                          | —        | like the other cards | `plate <src> card.png 0 768 384 64`                                                               | the whole climb in one picture: moat, causeway, red gate, the seven tiers with raider works, the storm climbing behind, the hero small in the corner                                                                 | low                                                                                               |
| `kk-card-boss` | 2704       | mission summary picture (16:9, no key)                                                                                               | —        | 384 × 216 w          | `plate <src> summary.png 0 768 384 64`                                                            | the Stone Breaker on the summit with his maul, the gantry crane and its hanging block behind, the storm breaking                                                                                                     | low                                                                                               |
| `kk-sky-tiers` | 2728       | back plate of the Lower Tiers; swapped in while the tier wall fills the screen on the hoist ride (21:9, no key)                      | 0.03     | 504 × 216 w          | `plate <src> back-tiers.png 0 672 504 48`; horizon near row 130                                   | the canopy as a sea at eye level, a huge hot sky with climbing cumulus, the first slate-blue anvil coming in at the top right; the lowest quarter pale                                                               | medium (a storm cloud can drift to purple)                                                        |
| `kk-sky-storm` | 2790, 2791 | back plate of the Upper Tiers and of The Summit; swapped in while the tier wall fills the screen on the pedestal ride (21:9, no key) | 0.03     | 504 × 216 w          | `plate <src> back-storm.png 0 672 504 48`; horizon near row 150; fold any purple toward `#3d5068` | a slate-blue and teal thunderstorm wall over the right two thirds, hot blue sky and white-gold cloud edges on the left, the canopy tiny far below; the lowest quarter pale green-gold (the band behind the fighters) | high (the boss's whole look; a storm drifts to purple and to black), second seed `kk-sky-storm-b` |

### Jungle Road (2.5 screens)

| Name                   | Seed | Layer or use                                                                                                          | Parallax | Final game size                                                                                    | How to cut                                                                                                                         | What it must show                                                                                                                                                                        | Risk   |
| ---------------------- | ---- | --------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-road-far`          | 2705 | far strip (21:9, magenta)                                                                                             | 0.12     | 504 × about 130 w, its foot on row 170                                                             | `key 0.3214`, haze 0.35 toward `#e6e2a8`, ends joined with `join`                                                                  | a wall of tall dry forest in three depths of green-gold haze, one root-wrapped brick tower top among the crowns                                                                          | low    |
| `kk-road-mid`          | 2706 | middle layer (21:9, magenta)                                                                                          | 0.25     | trees 120–180 w tall, tower 110 w, mound 50 w                                                      | `key 0.3214`, `pieces` into 5, `place` over 640 w with gaps, haze 0.25, `groundhaze` rows 100–180                                  | five pieces standing apart: a buttressed forest giant, a brick tower in strangler roots, a termite cathedral, giant bamboo, a dead tree with lianas                                      | low    |
| `kk-road-near`         | 2707 | near layer (21:9, magenta)                                                                                            | 0.45     | on a 760 w strip: spirit house 40 w tall, brick stump 44, lean-to 46, cart 34, sledge 26, trunk 30 | `key 0.3214`, `pieces`, `place … 760 187 '#e6e2a8' 0.2 48`                                                                         | six road-side pieces: spirit house with candles, brick shrine stump, looters' lean-to, ox-cart of rollers, looted blocks on a sledge, a fallen trunk                                     | low    |
| `kk-dress-road-nature` | 2713 | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta) | 1.0      | 6–20 w each                                                                                        | `purekey`, `key 0.1`, `pieces`                                                                                                     | what grows and falls on the path: grass tufts, a fern, a leaf heap, roots, pebbles, bracket fungus, mushrooms, winged seeds, a small termite mound, an orchid                            | low    |
| `kk-dress-road-things` | 2714 | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta) | 1.0      | 8–24 w each                                                                                        | `purekey`, `key 0.1`, `pieces`                                                                                                     | what people left: a spirit house with candles, an offering, a pot, an oil lamp, a cold fire, a cart wheel, a yoke, rope and pry bars, bricks, a buried finial, a laterite post, firewood | low    |
| `kk-tile-road-fill`    | 2729 | the inside of raised ground on the Jungle Road, under the top strip and between the caps (1:1, no key)                | 1.0      | 64 × 64 w or 128 × 128 w                                                                           | no key; if it comes as a 2 × 2 repeat crop one unit; scale so one unit is 16 w, `tile` both ways                                   | rust-red laterite earth with lumps, pebbles and roots, even and mid-bright                                                                                                               | medium |
| `kk-road-front`        | 2736 | foreground front layer (21:9, magenta)                                                                                | 1.3      | pieces 30–66 w tall, all below row 150                                                             | `key 0.3214`, `pieces`, gaps of 200 w or more                                                                                      | ferns, a buttress fin, a mossy log, ginger leaves, a leaning laterite post; dark with a green-gold rim on the left                                                                       | medium |
| `kk-road-canopy`       | 2737 | overhead front layer of the Jungle Road: the roof of leaves the later zones do not have (21:9, magenta)               | 1.2      | 504 × about 90 w, hanging from row 0                                                               | `key 0.3214`; drawn after the fighters at the top of the screen; thinned out over the last screen so the sky opens toward the moat | a ragged ceiling of boughs, lianas and seed pods across the top, lit green-gold on the left                                                                                              | medium |

### Jungle Road: tile kit

| Name                  | Seed | Layer or use                                                                                            | Parallax | Final game size                                                                  | How to cut                                                                            | What it must show                                                                                                                                             | Risk   |
| --------------------- | ---- | ------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-tile-road-top`    | 2758 | the walkable surface of the Jungle Road with its lip, laid along every level run (21:9, magenta)        | 1.0      | 16 w a block: a band about 40 w tall, cut to a 128 w repeat                      | `purekey`, scale so one block is 16 w, crop the band, `tile`                          | a level band: the lip (short dry grass, fallen leaves and tiny ferns over laterite earth and roots), two courses under it, a flat cut bottom, ends that match | medium |
| `kk-tile-road-caps`   | 2759 | the two ends of any raised ground on the Jungle Road (16:9, magenta)                                    | 1.0      | each 48 × 64 w                                                                   | `purekey`, scale so one block is 16 w, `pieces`; cut the inner side on a joint        | a left cap (outer face lit) and a right cap (outer face in shade), each with the zone's lip on top: a broken earth edge                                       | medium |
| `kk-tile-road-under`  | 2760 | the underside of every overhang, floating mass and hollow's roof on the Jungle Road (21:9, magenta)     | 1.0      | a band about 36 w tall (16 w of body, up to 20 w hanging), cut to a 128 w repeat | `purekey`, scale so one block is 16 w, crop, `tile`                                   | a flat cut top, one course, then a ragged earth underside hanging down                                                                                        | medium |
| `kk-tile-road-ledges` | 2761 | floating ledges of the Jungle Road: legless platform kinds 1, 2 and 3 blocks wide (16:9, magenta)       | 1.0      | 16, 32 and 48 w wide (32, 64, 96 s), 30–40 w deep with the underside             | `purekey`, scale so one block is 16 w, `pieces`; the top row of each is the deck      | three floating pieces, 1, 2 and 3 blocks wide, each with the zone's lip on top and a full hanging underside                                                   | medium |
| `kk-tile-road-steps`  | 2762 | the Jungle Road's rises: a slope up, a slope down, a root step up, a root step down (16:9, magenta)     | 1.0      | slopes 64 × 16 w, steps 32 × 16 w                                                | `purekey`, scale so one unit is 16 w, `pieces`; shear a slope's top line if it is off | four wedges with the leaf-litter lip: slope up, slope down, root step up, root step down                                                                      | medium |
| `kk-bridge-trunk`     | 2780 | the fallen forest giant that bridges the dry gully on the Jungle Road, a solid platform (21:9, magenta) | 1.0      | about 180 × 44 s for the walked part (90 × 22 w), root plate 40 w tall           | `purekey`, `key 0.16`; cut the top line straight by hand if it bows                   | one level giant trunk with its root plate at the left and its broken top at the right, fungus and ferns under it                                              | medium |

### The Moat (3.5 screens)

| Name                   | Seed       | Layer or use                                                                                                                                           | Parallax    | Final game size                                                               | How to cut                                                                                                                                  | What it must show                                                                                                                                                                                               | Risk                                                                                                                        |
| ---------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `kk-moat-mid`          | 2708       | middle layer: the toppled sanctuaries on the far bank (21:9, magenta)                                                                                  | 0.25        | ruins 60–120 w tall                                                           | `key 0.3214`, `pieces`, `place` over 760 w, haze 0.25 toward `#f1e9c4`; a mirrored, squashed copy at 0.3 alpha under each is its reflection | five ruins standing apart on a waterline: a brick tower, a toppled sanctuary, three laterite shrines, a wall with a fig, a lone doorway                                                                         | low                                                                                                                         |
| `kk-moat-near`         | 2709       | near layer of the islet and the inner court (21:9, magenta)                                                                                            | 0.45        | on a 900 w strip: pedestals 30 w tall, drums 44, doorway 70, table 30, fig 60 | `key 0.3214`, `pieces`, `place`                                                                                                             | six pieces that tell the looting: a pedestal with only feet left, one roped and toppled, column drums, a leaning doorway, a sorting table, a fig in a basin                                                     | low                                                                                                                         |
| `kk-dress-moat-nature` | 2715       | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta)                                  | 1.0         | 8–24 w each                                                                   | `purekey`, `key 0.1`, `pieces`; check the white lotus for a rose fringe                                                                     | the water's edge: reeds, lotus leaves with a white flower, a frog on a leaf, a mooring post, shells, driftwood, a fallen kerb stone, a fishing pot, fish spears, water spinach, a stepping stone                | low                                                                                                                         |
| `kk-dress-moat-things` | 2716       | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta)                                  | 1.0         | 8–24 w each                                                                   | `purekey`, `key 0.1`, `pieces`                                                                                                              | the court's story: a pedestal with only feet, a column drum, a colonette piece, bricks, a baluster, candles on a carved stone, an incense pot, a raider lantern, roped fragments, a basin, garlands, an antefix | low                                                                                                                         |
| `kk-tile-moat-fill`    | 2730       | the inside of the causeway, the islet and the gate platform; also the pyramid's laterite core where the looters have torn the facing off (1:1, no key) | 1.0         | 64 × 64 w or 128 × 128 w                                                      | no key; if it comes as a 2 × 2 repeat crop one unit; scale so one block is 16 w, `tile` both ways                                           | a regular grid of equal square laterite blocks with small holes, teal-blue joints, even and mid-bright                                                                                                          | medium                                                                                                                      |
| `kk-moat-water`        | 2735       | the moat's water: behind the causeway and, its top rows cut as a band, in front of the piers and the fighters' feet at the water's edge (21:9, no key) | 1.0         | 504 × about 160 w below the waterline                                         | scale 0.3214, crop from the waterline down, `tile`; the top 12 rows are the front band, drawn after the piers at 0.85 alpha                 | calm jade and teal water with a level waterline, slow ripples, white-gold glints and cloud reflections                                                                                                          | medium                                                                                                                      |
| `kk-moat-front`        | 2738       | foreground front layer (21:9, magenta)                                                                                                                 | 1.3         | pieces 30–66 w tall, all below row 150                                        | `purekey`, `key 0.3214`, `pieces`, gaps of 200 w or more; check the white buds for a rose fringe                                            | reeds, lotus leaves with white buds, a mooring post, a sunk carved block, arrowhead leaves; dark with a white-gold rim on the left                                                                              | medium                                                                                                                      |
| `kk-pyramid`           | 2792, 2793 | the pyramid whole, `once`: the far landmark behind the whole of The Moat, and behind the last screen of the Jungle Road (21:9, magenta)                | 0.12        | 504 × about 190 w, its tree band on rows 150–190                              | `key 0.3214`, haze 0.2 toward `#f1e9c4`; the tree band is joined to `kk-canopy-sea` (hazed) where the zone is wider than the piece          | the stage's signature picture: seven tiers like giant steps, one stair up the middle, raider hoist and cranes tiny on it, a crane on the bare flat top, treetops across its foot                                | high (the picture people know the place by; the tiers may be miscounted or a temple put on top), second seed `kk-pyramid-b` |
| `kk-red-gate`          | 2794, 2795 | the Red Gate, `once`: the landmark of The Moat, behind the fight on its platform (16:9, magenta)                                                       | 0.45 or 1.0 | about 260 × 300 s (130 × 150 w)                                               | `purekey`, `key 0.4`; its two jamb colonettes, cut out and darkened 0.3, are the front pieces the hero passes behind (1.15)                 | a three-storey red brick gate tower with a sandstone doorway, the top broken open, raider props and two fire baskets                                                                                            | high (the zone's building; brick on magenta can come out rose and lose paint to the key), second seed `kk-red-gate-b`       |

### The Moat: tile kit

| Name                 | Seed | Layer or use                                                                                                              | Parallax | Final game size                                                                  | How to cut                                                                               | What it must show                                                                                                                           | Risk   |
| -------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-tile-moat-top`   | 2763 | the walkable surface of the The Moat with its lip, laid along every level run (21:9, magenta)                             | 1.0      | 16 w a block: a band about 40 w tall, cut to a 128 w repeat                      | `purekey`, scale so one block is 16 w, crop the band, `tile`                             | a level band: the lip (a rounded sandstone kerb over pitted laterite blocks), two courses under it, a flat cut bottom, ends that match      | medium |
| `kk-tile-moat-caps`  | 2764 | the two ends of any raised ground on the The Moat (16:9, magenta)                                                         | 1.0      | each 48 × 64 w                                                                   | `purekey`, scale so one block is 16 w, `pieces`; cut the inner side on a joint           | a left cap (outer face lit) and a right cap (outer face in shade), each with the zone's lip on top: a broken masonry edge standing in water | medium |
| `kk-tile-moat-under` | 2765 | the underside of every overhang, floating mass and hollow's roof on the The Moat (21:9, magenta)                          | 1.0      | a band about 36 w tall (16 w of body, up to 20 w hanging), cut to a 128 w repeat | `purekey`, scale so one block is 16 w, crop, `tile`                                      | a flat cut top, one course, then a ragged wet underside hanging down toward water                                                           | medium |
| `kk-tile-moat-piers` | 2766 | what is left of the causeway in the gaps: stepping piers 1, 2 and 3 blocks wide that rise out of the moat (16:9, magenta) | 1.0      | 16, 32 and 48 w wide, 32 w tall above the water                                  | `purekey`, scale so one block is 16 w, `pieces`; the water band is drawn over their feet | three pier stumps with the kerb lip on top, broken sides, moss and a wet band at one flat waterline                                         | medium |

### Lower Tiers (3 screens)

| Name                    | Seed       | Layer or use                                                                                                                                                                                     | Parallax                     | Final game size                                                             | How to cut                                                                                                                            | What it must show                                                                                                                                                                                                        | Risk                                                                                             |
| ----------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| `kk-tiers-near`         | 2710       | near layer of the Lower Tiers, set on the terrace against the back wall (21:9, magenta)                                                                                                          | 0.9–1.0                      | fig 80 w tall, scaffold 90, tripod 84, block stack 30, shelter 44, stump 40 | `key 0.3214`, `pieces`, `place`                                                                                                       | six terrace pieces: a fig on fallen blocks, a bamboo scaffold tower, a tripod crane, pried facing blocks, a tarp shelter, a stump with a nest                                                                            | low                                                                                              |
| `kk-dress-tier-nature`  | 2717       | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta); the two hanging pieces go on lips and undersides (`hang`)                 | 1.0                          | 6–24 w each                                                                 | `purekey`, `key 0.1`, `pieces`                                                                                                        | what has taken the stone back: grass in a joint, ferns, a fig sapling on a block, lichen, a yellow weed, leaves, hanging roots, a hanging tuft, a nest with eggs, chips, a loose block, moss                             | low                                                                                              |
| `kk-dress-tier-things`  | 2718       | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta)                                                                            | 1.0                          | 8–28 w each                                                                 | `purekey`, `key 0.1`, `pieces`                                                                                                        | the looters at work: a block split with wedges, a pry bar under a block, chisels and mallet, rope and pulley, rollers, a straw crate, a lantern, a gourd, stone dust and a broom, a sawhorse, a lamp niche, bamboo poles | low                                                                                              |
| `kk-tile-tier-fill`     | 2731       | the inside of every raised mass on the Lower Tiers (1:1, no key)                                                                                                                                 | 1.0                          | 64 × 64 w or 128 × 128 w                                                    | no key; if it comes as a 2 × 2 repeat crop one unit; scale so one block is 16 w, `tile` both ways                                     | a regular grid of equal square honey-buff sandstone blocks with charcoal lichen streaks, even and mid-bright                                                                                                             | medium                                                                                           |
| `kk-tile-tier-backwall` | 2733       | the wall of the next tier up, right behind the terrace the fight is on (Lower and Upper Tiers), and the wall that scrolls past the lifts where the tall plates do not reach (1:1, no key)        | 1.0                          | 64 × 64 w                                                                   | no key; scale so one block is 16 w, `tile`; lift it toward `#e2c98f` if the hero sinks into it; tint it bleached for the Upper Tiers  | the same block grid, pale and low in contrast, so the near-black hero reads against it                                                                                                                                   | medium                                                                                           |
| `kk-tile-tunnel-back`   | 2734       | the back wall of the looters' tunnel under the Lower Tiers and of the hollow under the root bank on the Jungle Road (1:1, no key)                                                                | 1.0                          | 64 × 64 w                                                                   | no key; scale so one unit is 16 w, `tile`; lift it toward `#566a74` if the hero sinks into it                                         | hacked laterite in teal-blue shade with a warm lamp bounce; the darkest thing in the batch, and not black                                                                                                                | medium                                                                                           |
| `kk-canopy-sea`         | 2739       | the sea of treetops, a tile: at eye level behind the Lower Tiers, sunk to the bottom rows on the Upper Tiers and The Summit, and sinking past the lift on both long rides (21:9, magenta)        | 0.2 (Lower Tiers), 0.1 above | 504 × about 140 w                                                           | `key 0.3214`, `tile`; top line on row 120 on the Lower Tiers, row 176 on the Upper Tiers, row 196 on The Summit, hazed more each time | one unbroken band of crowns that tiles, with three bare emergents and one tree in cream flower                                                                                                                           | medium (it carries "the sky gets bigger": it must tile and have no gaps)                         |
| `kk-tiers-front`        | 2740       | foreground front layer of the Lower Tiers: the nearest treetops, level with the terrace (21:9, magenta)                                                                                          | 1.3                          | crowns 40–60 w tall below row 150, the bough above row 60                   | `key 0.3214`, `pieces`, gaps of 200 w or more                                                                                         | two tree crowns from below, a bamboo pole, a cornice block, one bough from the top corner; dark with a white-gold rim                                                                                                    | medium                                                                                           |
| `kk-grand-stair`        | 2741       | the pyramid's one stairway, `once`, face-on behind the quiet beat of the Lower Tiers: too steep and too broken to climb, which is why the raiders hoist (9:16, magenta)                          | 1.0, behind                  | about 100 × 200 w                                                           | `purekey`, `key 0.3`; its foot on the terrace, its top runs off the screen                                                            | a steep ruined stair between two stepped side walls, grass in its gaps, raider ropes down it                                                                                                                             | medium                                                                                           |
| `kk-tiers-above`        | 2796, 2797 | the tiers still to climb, a tile, behind and above the back wall: three walls on the Lower Tiers, its top wall alone (tinted bleached) on the Upper Tiers, nothing on The Summit (21:9, magenta) | 0.8                          | 504 × about 150 w (each wall 40–50 w)                                       | `key 0.3214`, `tile`; cut on a cornice to show one, two or three walls                                                                | three stepped-back tier walls with cornices and grassy terrace lips, pry scars showing red laterite, tiling sideways                                                                                                     | high (the pyramid's look from on it; three bands that must tile), second seed `kk-tiers-above-b` |

### Lower Tiers: tile kit

| Name                  | Seed       | Layer or use                                                                                                                              | Parallax | Final game size                                                                  | How to cut                                                                                              | What it must show                                                                                                                  | Risk                                                                                                      |
| --------------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| `kk-tile-tier-caps`   | 2767       | the two ends of any raised ground on the Lower Tiers (16:9, magenta)                                                                      | 1.0      | each 48 × 64 w                                                                   | `purekey`, scale so one block is 16 w, `pieces`; cut the inner side on a joint                          | a left cap (outer face lit) and a right cap (outer face in shade), each with the zone's lip on top: a broken ragged edge           | medium                                                                                                    |
| `kk-tile-tier-under`  | 2768       | the underside of every overhang, floating mass and hollow's roof on the Lower Tiers (21:9, magenta)                                       | 1.0      | a band about 36 w tall (16 w of body, up to 20 w hanging), cut to a 128 w repeat | `purekey`, scale so one block is 16 w, crop, `tile`                                                     | a flat cut top, one course, then a ragged broken underside hanging down                                                            | medium                                                                                                    |
| `kk-tile-tier-ledges` | 2769       | floating ledges of the Lower Tiers: legless platform kinds 1, 2 and 3 blocks wide (16:9, magenta)                                         | 1.0      | 16, 32 and 48 w wide (32, 64, 96 s), 30–40 w deep with the underside             | `purekey`, scale so one block is 16 w, `pieces`; the top row of each is the deck                        | three floating pieces, 1, 2 and 3 blocks wide, each with the zone's lip on top and a full hanging underside                        | medium                                                                                                    |
| `kk-tile-tier-steps`  | 2770       | step-ups and step-downs of the tiers, each painted in its own light (a mirrored step-up would be lit from the wrong side) (16:9, magenta) | 1.0      | 32 and 64 w wide, 16 w a step                                                    | `purekey`, scale so one block is 16 w, `pieces`                                                         | one step and two steps up to the right (risers lit), one step and two steps down to the right (risers in shade)                    | medium                                                                                                    |
| `kk-tile-stair-run`   | 2771       | the last stair of the Upper Tiers and the short flights of the Lower Tiers: steps of 8 w that a fighter walks up (21:9, magenta)          | 1.0      | about 224 × 96 w (ten steps of 16 × 8 w and two landings)                        | `purekey`, scale so one step is 16 w deep and 8 w tall, cut one two-step unit from the middle to repeat | a flight of ten low even steps up to the right with a landing at each end, solid underneath, risers lit                            | medium                                                                                                    |
| `kk-tile-tier-top`    | 2707, 2708 | the walkable surface of the Lower Tiers with its lip, laid along every level run (21:9, magenta)                                          | 1.0      | 16 w a block: a band about 40 w tall, cut to a 128 w repeat                      | `purekey`, scale so one block is 16 w, crop the band, `tile`                                            | a level band: the lip (a moulded cornice overgrown with grass and ferns), two courses under it, a flat cut bottom, ends that match | high (the kit's most used strip; two passes also give a second variant), second seed `kk-tile-tier-top-b` |
| `kk-tile-tier-face`   | 2709       | the vertical face of tall raised ground and of drops on the Lower Tiers (16:9, magenta)                                                   | 1.0      | each 16–32 w wide, cut to a 64 w repeat                                          | `purekey`, scale so one block is 16 w, `pieces`, `tile` each up-down                                    | three strips that tile upward: a face that looks left (lit), a face that looks right (in shade), a free-standing pier              | high (a tall strip that must tile upward)                                                                 |

### Upper Tiers (3 screens)

| Name                  | Seed | Layer or use                                                                                                                                                         | Parallax                 | Final game size                                                               | How to cut                                                                                          | What it must show                                                                                                                                                                                                | Risk   |
| --------------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-top-near`         | 2711 | near layer of the Upper Tiers, set on the terrace against the back wall (21:9, magenta)                                                                              | 0.9–1.0                  | derrick 110 w tall, shelter 36, mast 100, crate stack 34, cornice 20, rack 30 | `key 0.3214`, `pieces`, `place`                                                                     | six storm-camp pieces, everything loose pulled to the left: a bamboo derrick, a hide shelter, the iron-tipped bell mast, tarped crates, a cornice piece, a tool rack                                             | low    |
| `kk-dress-top-nature` | 2719 | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta); the swift's nest goes under cornices (`hang`) | 1.0                      | 6–22 w each                                                                   | `purekey`, `key 0.1`, `pieces`                                                                      | bare and wind-bent: two dry tufts leaning left, lichen, a lifted slab, a loose block, a cairn, a thorn shrub, a swift's nest, a rain hollow, a finial, twigs and a feather, a cornice piece                      | low    |
| `kk-dress-top-things` | 2720 | small dressing set on the tiles by hand (`dress`), four to six a screen, never two alike side by side (16:9, magenta)                                                | 1.0                      | 8–26 w each                                                                   | `purekey`, `key 0.1`, `pieces`                                                                      | braced for the storm: a tarped bundle, a storm lantern dark and lit, a bell, a hide wind-break, a rope anchor, a lightning-scorched post, a bucket, sheltered candles, lashed crates, chain and hook, a tied jar | low    |
| `kk-tile-top-fill`    | 2732 | the inside of every raised mass on the Upper Tiers and under The Summit (1:1, no key)                                                                                | 1.0                      | 64 × 64 w or 128 × 128 w                                                      | no key; if it comes as a 2 × 2 repeat crop one unit; scale so one block is 16 w, `tile` both ways   | a regular grid of equal square bleached sandstone blocks, cracked, with lichen crusts and rain streaks                                                                                                           | medium |
| `kk-top-front`        | 2742 | foreground front layer of the Upper Tiers and of The Summit (21:9, magenta)                                                                                          | 1.3 (1.15 on The Summit) | pieces 24–56 w tall, all below row 150                                        | `key 0.3214`, `pieces`, gaps of 200 w or more; on The Summit only at the two ends, the middle empty | a cornice block, grass bent left, a rope coil, a loose block, a bamboo pole; dark with a pale gold rim on the left                                                                                               | medium |

### Upper Tiers: tile kit

| Name                 | Seed       | Layer or use                                                                                        | Parallax | Final game size                                                                  | How to cut                                                                       | What it must show                                                                                                                 | Risk                                                                                                                    |
| -------------------- | ---------- | --------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `kk-tile-top-top`    | 2772       | the walkable surface of the Upper Tiers with its lip, laid along every level run (21:9, magenta)    | 1.0      | 16 w a block: a band about 40 w tall, cut to a 128 w repeat                      | `purekey`, scale so one block is 16 w, crop the band, `tile`                     | a level band: the lip (a bare chipped cornice with dry tufts bent left), two courses under it, a flat cut bottom, ends that match | medium                                                                                                                  |
| `kk-tile-top-under`  | 2773       | the underside of every overhang, floating mass and hollow's roof on the Upper Tiers (21:9, magenta) | 1.0      | a band about 36 w tall (16 w of body, up to 20 w hanging), cut to a 128 w repeat | `purekey`, scale so one block is 16 w, crop, `tile`                              | a flat cut top, one course, then a ragged broken underside hanging down                                                           | medium                                                                                                                  |
| `kk-tile-top-ledges` | 2774       | floating ledges of the Upper Tiers: legless platform kinds 1, 2 and 3 blocks wide (16:9, magenta)   | 1.0      | 16, 32 and 48 w wide (32, 64, 96 s), 30–40 w deep with the underside             | `purekey`, scale so one block is 16 w, `pieces`; the top row of each is the deck | three floating pieces, 1, 2 and 3 blocks wide, each with the zone's lip on top and a full hanging underside                       | medium                                                                                                                  |
| `kk-tile-top-caps`   | 2710, 2711 | the two ends of any raised ground on the Upper Tiers (16:9, magenta)                                | 1.0      | each 48 × 64 w                                                                   | `purekey`, scale so one block is 16 w, `pieces`; cut the inner side on a joint   | a left cap (outer face lit) and a right cap (outer face in shade), each with the zone's lip on top: a sheer drop to open air      | high (the pyramid's drop to open air, in tile size, with the inner side cut straight), second seed `kk-tile-top-caps-b` |
| `kk-tile-top-face`   | 2712       | the vertical face of the drops on the Upper Tiers and under The Summit's edge (16:9, magenta)       | 1.0      | each 16–32 w wide, cut to a 64 w repeat                                          | `purekey`, scale so one block is 16 w, `pieces`, `tile` each up-down             | three strips that tile upward: a face that looks left (lit), a face that looks right (in shade), a free-standing pier             | high (a tall strip that must tile upward)                                                                               |

### The Summit (boss)

| Name              | Seed       | Layer or use                                                                                                                                          | Parallax | Final game size                                                                           | How to cut                                                                                    | What it must show                                                                                                                                        | Risk                                                                                                                             |
| ----------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `kk-summit-props` | 2712       | arena dressing of The Summit; the pedestal is the arena's step, the block hangs from the gantry's chains (16:9, magenta)                              | 1.0      | pedestal 128 × 34 s (64 × 17 w), block 80 × 64 s, shaft mouth 96 × 30 s, the rest 20–60 s | `key 0.2`, `pieces`                                                                           | the great empty pedestal, the hanging block with its ring, the planked shaft mouth, a storm lantern, a pry-bar rack, the last crate, a bell, a chip heap | low                                                                                                                              |
| `kk-summit-crane` | 2798, 2799 | the boss arena's set piece, `once`: the gantry the fight happens under; its far leg behind the fighters, its near bracing before them (16:9, magenta) | 1.0      | about 520 × 300 s (260 × 150 w), 200 w clear between the legs                             | `purekey`, `key 0.4`; the chains go on down in code to the hanging block of `kk-summit-props` | two A-frame legs far apart under one long beam, an empty hook on two chains, a winch, the iron-tipped mast with its bell                                 | high (the arena's whole frame: the legs may come too close together or with a load on the hook), second seed `kk-summit-crane-b` |

### Tile kit pieces every zone shares

| Name                    | Seed | Layer or use                                                                                                                                         | Parallax | Final game size                                                                           | How to cut                                                                                   | What it must show                                                                                                               | Risk   |
| ----------------------- | ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-tile-blocks-carved` | 2775 | block variants dropped into the fills, the faces and the back wall so no wall repeats (16:9, magenta)                                                | 1.0      | 16 × 16 w each                                                                            | `purekey`, scale so one block is 16 w, `pieces`                                              | eight equal blocks: chipped, cracked, lotus rosette, leaf scroll, lotus petals, pry gouges, a laterite block, lichen and a fern | medium |
| `kk-tile-supports`      | 2776 | what holds the tunnel up and frames its mouth; the lintel on its stumps is the Jungle Road's and the Moat's floating platform (16:9, magenta)        | 1.0      | shoring 32 × 32 w, arch 32 × 48 w, pier 16 × 32 w, lintel 48 × 24 w                       | `purekey`, scale so one block is 16 w, `pieces`                                              | a timber shoring frame, a hacked laterite arch, a short pier, a lintel on two jamb stumps; openings clear                       | medium |
| `kk-tile-scaffold`      | 2777 | the raiders' scaffold decks, platforms on two legs at any height on the tiers, and the anchor posts at each end of the bamboo bridge (16:9, magenta) | 1.0      | decks 16, 32 and 48 w wide on legs 32 w tall (the legs repeat downward), anchor 16 × 24 w | `purekey`, scale so the narrow deck is 16 w, `pieces`                                        | three bamboo scaffold decks, 1, 2 and 3 blocks wide, and a pair of bridge anchor posts                                          | medium |
| `kk-tile-hanging`       | 2778 | hanging platforms under the raiders' cranes, 1, 2 and 3 blocks wide; they sway a little, more in the storm (16:9, magenta)                           | 1.0      | decks 16, 32 and 48 w wide, ropes 48 w tall                                               | `purekey`, scale so the single block is 16 w, `pieces`; the rope or chain goes on up in code | a block in a rope sling, two blocks on a chained cradle, a plank deck on two ropes with a lantern                               | medium |
| `kk-tile-bridge-bamboo` | 2779 | the bamboo bridge, a tile: low on the water over the Moat's wide gap, and across the fallen corner of the Upper Tiers (21:9, magenta)                | 1.0      | 504 × about 22 w, cut to a 64 w repeat                                                    | `purekey`, `key 0.3214`, `tile`; its ends are the anchor posts of `kk-tile-scaffold`         | bamboo cane ends on two ropes with hangers to a hand rope, level, the same all along, no posts                                  | medium |

### Lifts: stations, shafts and the two devices

| Name                 | Seed       | Layer or use                                                                                                                                                                                         | Parallax                     | Final game size                                                                     | How to cut                                                                                                                 | What it must show                                                                                                                                                         | Risk                                                                                                                    |
| -------------------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `kk-hoist-foot`      | 2781       | set piece, `once`: where The Moat ends and the hero steps onto the hoist deck (16:9, magenta)                                                                                                        | 1.0                          | about 300 × 200 s (150 × 100 w), the bay 100 w wide inside                          | `key 0.22`; `kk-tile-lift-frame` goes on up from its post tops; `kk-treadwheel` turns on its axle seat                     | the hoist's foot: two braced post pairs round an empty bay, a ramp, the wheel's A-frame with an empty axle seat, drum, brake lever, crates, lantern and bell              | medium                                                                                                                  |
| `kk-hoist-head`      | 2782       | the top of the hoist ride, `once`: where the ride ends and the Lower Tiers begin (16:9, magenta)                                                                                                     | 1.0                          | about 300 × 170 s (150 × 85 w)                                                      | `key 0.22`; the gangway's top line is the terrace's ground row                                                             | the hoist's head: post tops, the pulley beam under a thatch roof, a gangway to the right, a lantern post                                                                  | medium                                                                                                                  |
| `kk-derrick`         | 2783       | set piece, `once` at the end of the Lower Tiers and again at the end of the Upper Tiers: the crane the pedestal lift hangs from (16:9, magenta)                                                      | 1.0                          | about 220 × 260 s (110 × 130 w)                                                     | `key 0.34`; its rope goes on up and down in code; tinted to each zone                                                      | a bamboo A-frame derrick with a long boom to the left, an empty hook, a winch, a counterweight box, lantern and bell                                                      | medium                                                                                                                  |
| `kk-shaft-low`       | 2784       | the hoist ride's shaft: the pyramid's two lowest tiers, scrolling down behind the deck (9:16, no key)                                                                                                | 1.0 upward                   | 384 × 684 w                                                                         | scale 0.5, no key; `kk-tile-tier-backwall` goes on above and below it                                                      | laterite base, a tier wall with fire-bowl niches and pry scars, a cornice and grassy terrace lip, the second tier with fig roots, boughs at the edges low down            | medium                                                                                                                  |
| `kk-shaft-high`      | 2785       | the pedestal ride's shaft, and the short last ride's: the bare upper tiers in storm light, scrolling down behind the lift (9:16, no key)                                                             | 1.0 upward                   | 384 × 684 w                                                                         | scale 0.5, no key; `kk-tile-tier-backwall` (tinted bleached) goes on above and below it; the last ride uses its upper half | bleached tier wall with a fire-bowl niche and pry scars, a chipped cornice with swift's nests, a bare terrace lip with grass bent left, the next tier with a bell bracket | medium                                                                                                                  |
| `kk-treadwheel`      | 2713       | the hoist's great wheel, turned in code on `kk-hoist-foot`'s axle seat while the lift runs: the stage's moving landmark at the pyramid's foot (1:1, magenta)                                         | 1.0                          | about 160 × 160 s (80 w across)                                                     | `purekey`, `key 0.17`; round it by hand if it is off, centre the hub                                                       | one flat round treadwheel: plank rim with tread slats, eight spokes, a square hub                                                                                         | high (it turns in code, so it must be round, flat and alone)                                                            |
| `kk-tile-lift-frame` | 2714, 2715 | the hoist tower's two side frames as tiles, so the shaft can be any height; the near posts are drawn after the fighters (9:16, magenta)                                                              | 1.0 upward (near posts 1.15) | each frame 40 w wide, cut to one bay (32 w) to repeat; the shaft between them 110 w | `purekey`, `key 0.5`, `pieces`, `tile` each up-down                                                                        | two braced timber frames, a guide rail on each inner side, every bay the same; a scaffold, not a ladder                                                                   | high (a tall keyed strip that must tile upward and must not read as a ladder), second seed `kk-tile-lift-frame-b`       |
| `kk-lift-deck`       | 2716, 2717 | the hoist deck, body only, idle: the hero rides and fights on its floor from The Moat up to the Lower Tiers (1:1, magenta)                                                                           | 1.0                          | about 210 × 190 s (deck 100 w wide, rail 8 w, spreader 84 w up)                     | `purekey`, `key 0.2`; the ropes go on up in code                                                                           | one wide plank deck on two beams, four posts, a low back rail, four ropes to a spreader beam with two pulleys, a bell; nothing on it                                      | high (the mission's first device: the deck may come too short to fight on, or with cargo), second seed `kk-lift-deck-b` |
| `kk-lift-pedestal`   | 2718, 2719 | the pedestal lift, body only, idle: a looted pedestal on the derrick's hook; the hero rides and fights on its top from the Lower Tiers to the Upper Tiers, and again up to The Summit (1:1, magenta) | 1.0                          | about 200 × 200 s (top 88 w wide, 44 w tall, hook 90 w up)                          | `purekey`, `key 0.2`; the rope goes on up in code; it sways a few degrees                                                  | one wide flat-topped moulded pedestal on a timber pallet in a four-rope sling under one hook; nothing on it                                                               | high (a new device; the top may come too narrow or rounded, or with a statue on it), second seed `kk-lift-pedestal-b`   |

### Cover and obstacles

| Name             | Seed       | Layer or use                                                                                                                           | Parallax | Final game size                                                                                              | How to cut                                                         | What it must show                                                                                                     | Risk                                                                                                                          |
| ---------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `kk-cover-camp`  | 2743       | hiding obstacles: solid cover on the play plane; a Leaf Lurker waits behind the ones the maps mark `!` and vaults over (16:9, magenta) | 1.0      | supply stack 104 × 80 s (52 × 40 w), crated pedestal 96 × 84 s (48 × 42 w), wind-break 92 × 80 s (46 × 40 w) | `purekey`, `key 0.3`, `pieces`; never under 72 s tall or 60 s wide | cover for every zone: a tarped supply stack, the crated pedestal with stone feet, a hide wind-break                   | medium                                                                                                                        |
| `kk-obstacles`   | 2744       | low obstacles to jump or fight round, every zone (16:9, magenta)                                                                       | 1.0      | each 80–110 × 36–48 s (40–55 × 18–24 w)                                                                      | `key 0.22`, `pieces`                                               | four waist-high obstacles: column drums, a wrecked handcart, a trunk section, a cracked stone basin                   | medium                                                                                                                        |
| `kk-cover-road`  | 2701, 2702 | hiding obstacles: solid cover on the play plane; a Leaf Lurker waits behind the ones the maps mark `!` and vaults over (16:9, magenta) | 1.0      | cart 128 × 84 s (64 × 42 w), brick shrine 112 × 88 s (56 × 44 w), termite mound 76 × 88 s (38 × 44 w)        | `purekey`, `key 0.3`, `pieces`; never under 72 s tall or 60 s wide | the Jungle Road's cover: the ox-cart of looted stone, the collapsed brick shrine, a great termite mound               | high (the user asked for these by name; each must read as something to crouch behind), second seed `kk-cover-road-b`          |
| `kk-cover-stone` | 2703, 2704 | hiding obstacles: solid cover on the play plane; a Leaf Lurker waits behind the ones the maps mark `!` and vaults over (16:9, magenta) | 1.0      | lintel 120 × 76 s (60 × 38 w), toppled pillar 100 × 76 s (50 × 38 w), block stack 96 × 84 s (48 × 42 w)      | `purekey`, `key 0.3`, `pieces`; never under 72 s tall or 60 s wide | the Moat's and the Tiers' cover: a fallen lintel on its jamb, a toppled pillar on its basin, pried blocks on a sledge | high (the lintel may lie flat (too low to hide behind) and the pillar may grow a carved face), second seed `kk-cover-stone-b` |

### Breakables and hazards

| Name                   | Seed | Layer or use                                                                                                                           | Parallax | Final game size                                | How to cut                                                 | What it must show                                                                 | Risk                                                     |
| ---------------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------- | -------- | ---------------------------------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `kk-breakables-crates` | 2721 | breakables, 2 states (16:9, magenta)                                                                                                   | 1.0      | crate 40 × 40 s, sack 48 × 40 s                | `key 0.12`, `pieces`                                       | a looter's straw-packed crate and a rice sack bundle, whole and smashed           | low                                                      |
| `kk-breakables-jars`   | 2722 | breakables, 2 states (16:9, magenta)                                                                                                   | 1.0      | jar 28 × 48 s, pot 34 × 34 s                   | `key 0.12`, `pieces`                                       | a clay water jar and a palm sugar pot, whole and smashed; the sugar is health     | low                                                      |
| `kk-barricade-break`   | 2745 | breakable wall across the Red Gate's passage, 3 states: it closes the gate fight until it is broken down (16:9, magenta)               | 1.0      | each about 100 × 150 s (50 × 75 w)             | `key 0.3`, `pieces`; pad the narrower states to the widest | a bamboo stake palisade with sacks at its foot: whole, half broken, a low heap    | medium                                                   |
| `kk-hoist-block`       | 2746 | hazard, 3 states: a blow to the rope drops the block on whoever stands under it; then it is a step, or breaks for loot (16:9, magenta) | 1.0      | tripod 90 × 150 s (45 × 75 w), block 48 × 44 s | `key 0.24`, `pieces`                                       | a bamboo tripod with a hanging block: loaded, dropped and cracked, split in three | medium (three states can come as three different things) |

### Life

| Name               | Seed | Layer or use                                                                                                                                                                                                            | Parallax | Final game size                   | How to cut                                                                  | What it must show                                                                                                              | Risk                                                   |
| ------------------ | ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------ |
| `kk-life-birds`    | 2747 | life: a hornbill crosses the far layer of the Jungle Road and the Lower Tiers; parakeets burst from a crown when a lurker leaps; the egret and the kingfisher on the moat; swifts round the upper tiers (16:9, magenta) | 0.25–1.0 | hornbill 28 w wide, others 6–14 w | `purekey`, `key 0.08`, `pieces`; check the white egret for a rose fringe    | a hornbill in four wing poses, parakeets, an egret standing and taking off, a kingfisher, swifts                               | medium (tiny things come too big; white on magenta)    |
| `kk-life-oxen`     | 2748 | life: the looters' ox team, standing in the near layer by the cart on the Jungle Road and in the Moat's court; they startle when a fight starts (21:9, magenta)                                                         | 0.45     | 4 cells, the pair about 60 × 40 w | `purekey`, `key 0.16`, cut in fourths                                       | the same yoked pair in four small moments: still, grazing, tail flick, head turn                                               | medium (four frames of the same two animals can drift) |
| `kk-life-critters` | 2749 | life: a monitor basks on the causeway and slips into the water as the hero comes; geckos on the tier walls; frogs and a turtle at the moat; a fish jumps; a squirrel on the tiers (16:9, magenta)                       | 1.0      | 6–30 w each                       | `key 0.08`, `pieces`                                                        | a monitor lizard basking and walking, a tokay gecko, a frog sitting and leaping, a turtle, a leaping fish, a snail, a squirrel | medium                                                 |
| `kk-life-insects`  | 2750 | life: butterflies on the Jungle Road and at the spirit houses, dragonflies over the moat, cicadas on the trunks, gnats in the light shafts (16:9, magenta)                                                              | 1.0–1.2  | 3–8 s each                        | `purekey`, `key 0.05`, `pieces`                                             | butterflies with open and closed wings, dragonflies, a cicada, a beetle, bees, gnats, a mantis                                 | medium (tiny things come too big)                      |
| `kk-life-spout`    | 2751 | life: the moat's spillway, a spout in the wall of the gate platform that pours into the water all the time, the stage's small waterfall (21:9, magenta)                                                                 | 1.0      | 4 cells of 64 × 96 s              | `purekey`, `key 0.2`, cut in fourths; the foam sits on the moat's waterline | the same stone spout pouring into the moat in four shapes of one loop                                                          | medium (a loop of water; white on magenta)             |

### Effects (keyed)

| Name           | Seed | Layer or use                                                                                                                                     | Parallax | Final game size                                                                                                    | How to cut                      | What it must show                                                                                                                | Risk                                                                    |
| -------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------ | -------- | ------------------------------------------------------------------------------------------------------------------ | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `kk-fx-debris` | 2723 | bits that fly when a thing breaks (16:9, magenta)                                                                                                | 1.0      | 6–20 s each                                                                                                        | `key 0.06`, `pieces`            | splinters, a plank, a rope end, stone chips, a block corner, brick, clay shards, straw, tarp, rice, leaves, bamboo, a wedge      | low                                                                     |
| `kk-fx-dust`   | 2724 | dust of footsteps, landings, falling blocks and the laterite road (16:9, magenta)                                                                | 1.0      | puffs 16–48 s, column 40 × 96 s, rolling cloud 96 × 32 s                                                           | `key 0.14`, `pieces`            | a footstep puff, a landing burst, a dust column, a rolling laterite cloud, falling grit, a ground ring, skipping stones          | low                                                                     |
| `kk-fx-leaves` | 2725 | what drifts down on the Jungle Road and, from the Upper Tiers on, streams to the left on the storm wind (16:9, magenta)                          | 0.6–1.3  | 4–12 s each                                                                                                        | `purekey`, `key 0.06`, `pieces` | tumbling dry leaves, a winged seed in four spins, a cream flower, twigs, a feather, grass seed                                   | low                                                                     |
| `kk-fx-blocks` | 2726 | the Pry Raiders' falling blocks, the hoist's dropped block and the boss's thrown one, with their warning shadows (16:9, magenta)                 | 1.0      | big block 48 s, medium 32 s, drum 40 s, rubble 12–20 s, shadows 48 and 80 s wide                                   | `key 0.1`, `pieces`             | a squared block flat, on its corner and cracked, a medium block, a column drum, rubble, two ground shadows, an impact mark       | low                                                                     |
| `kk-fx-ambush` | 2752 | the tell and the burst of a hidden raider: the leaf tuft twitches over the cover's top, eyes glint, then leaves fly as he vaults (16:9, magenta) | 1.0      | bursts 48–64 s, tuft 20 × 14 s, glints 8 × 3 s, marks 16 s                                                         | `key 0.12`, `pieces`            | two leaf bursts, a dust kick, a leaf-cape tuft still and shaking, a pair of eye glints, shake marks, a thrown fan of leaves      | medium (small odd things: the glints and the marks may come as symbols) |
| `kk-fx-boss`   | 2753 | the Stone Breaker's effects, each drawn over or beside his body in code, never painted on it (16:9, magenta)                                     | 1.0      | shockwave 96 × 40 s, crack 120 × 12 s, chunk ring 100 × 60 s, arc 130 × 110 s, streak 160 × 30 s, shadow 90 × 16 s | `key 0.2`, `pieces`             | a ground shockwave, a crack line, a ring of jumping paving, a maul arc, a charge streak, a block shadow, splinters, a dust whirl | medium                                                                  |

### Light, air and storm (on black, additive)

| Name               | Seed       | Layer or use                                                                                                                                                                                                                | Parallax                                | Final game size                                                                                        | How to cut                                                                                      | What it must show                                                                                                                    | Risk                                                                                       |
| ------------------ | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| `kk-fx-light`      | 2754       | additive (`lighter`) at 0.25–0.4: shafts through the canopy on the Jungle Road, leaf dapples on the road, lantern and candle glows in the tunnel and at the shrines, and the sunbreak fan when the boss falls (16:9, black) | 0.3–0.45 for shafts                     | shafts 160 × 100 w, dapple 60 × 14 w, pool 60 × 14 w, disc 48 w, candles 16 w, fan 200 × 120 w         | scale 0.28, no key, `pieces` by brightness                                                      | two slanting morning shafts, a ray bundle, leaf dapples, a floor pool, a lantern disc, candle glows, a storm sunbreak fan, a sparkle | medium                                                                                     |
| `kk-fx-rain`       | 2755       | additive at 0.3–0.6: the first fat drops on the last lift, then the rain of the boss's second phase, slanting with the storm wind (16:9, black)                                                                             | 1.2                                     | streak field 384 × 160 w, tiled; splashes 6–12 w                                                       | scale 0.28, no key; the upper three quarters `tile` both ways, the bottom row cut into `pieces` | slanting rain streaks that repeat, and a row of splash crowns, ripples and drops                                                     | medium                                                                                     |
| `kk-fx-boss-light` | 2756       | additive: the glow under the Stone Breaker's second phase (the charged maul, the ground ripple of his slam, the strike that marks a spot) (16:9, black)                                                                     | 1.0                                     | arc ball 64 w, ripple 160 × 24 w, column 40 × 180 w, ring 110 × 24 w, arc 60 w, sparks 48 w, disc 64 w | scale 0.3, no key, `pieces` by brightness                                                       | an arc ball for the maul's head, a ground ripple, a strike column, a shock ring, a jumping arc, sparks, a glow disc                  | medium                                                                                     |
| `kk-fx-lightning`  | 2705, 2706 | additive: far flickers inside the storm wall from the Upper Tiers on, the bolts that hit the iron-tipped mast, the strike on the summit (16:9, black)                                                                       | 0.05 for cloud flashes, 1.0 for strikes | bolts 40–60 × 200 w, cloud flash 160 × 80 w, ground burst 80 × 40 w, arcs 16–32 w                      | scale 0.28, no key, `pieces` by brightness; fold any violet toward `#9fd8f0`                    | three bolts, a flash inside a cloud, a ground strike burst, an arc ball, short arcs, a spark                                         | high (the storm's whole show; lightning drifts to violet), second seed `kk-fx-lightning-b` |

### Loot and pickups

| Name      | Seed | Layer or use                                                                                                                                                                                                      | Parallax | Final game size                       | How to cut                                         | What it must show                                                                                                                                          | Risk   |
| --------- | ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `kk-loot` | 2757 | loot: health and rations (sugar cake, sticky rice, jackfruit, bananas), treasure (bell, lotus bud, arm band, pouch, chisel), and the storm bead (a short time unhurt by lightning and shockwaves) (16:9, magenta) | 1.0      | 16 × 16 s frames, as `loot/apple.png` | `key 0.064`, `pieces`; expect to tidy each by hand | a palm sugar cake, sticky rice in bamboo, jackfruit, bananas, a bronze bell, a stone lotus bud, a gold arm band, a coin pouch, a chisel, a blue bead charm | medium |

### The two door buildings

| Name            | Seed             | Layer or use                                                                                                                                                                                                                                           | Parallax | Final game size                                        | How to cut                                                                                                                   | What it must show                                                                                                                                                                                  | Risk                                                                                                                                      |
| --------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- | ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `kk-door-entry` | 2720, 2721, 2722 | the mission's ENTRY building, `entry`: the hero walks out of it onto the Jungle Road. The game turns it round (doorway and steps on the right), so it is painted lit from the upper right and reads lit from the upper left in the game (1:1, magenta) | 1.0      | about 340 × 260 s (170 × 130 w), the doorway 40 × 80 s | `purekey`, `key 0.36`, `match`; `tools/side_doors.py` prints `opening` and `steps`; the bottom row must be one straight line | a small laterite rest house in three-quarter view: four steps on the left to a porch, the only doorway in the left wall, a boat-hull stone roof, flat on one ground line                           | high (the user's rule for doors: flat on one line, nothing under the steps; three seeds), more seeds `kk-door-entry-b`, `kk-door-entry-c` |
| `kk-door-end`   | 2723, 2724, 2725 | the mission's END door: the summit sanctuary at the right end of the boss arena; the hero climbs its steps and runs in. Mission 18 opens on it turned round (1:1, magenta)                                                                             | 1.0      | about 300 × 320 s (150 × 160 w), the doorway 40 × 80 s | `purekey`, `key 0.36`, `match`; `tools/side_doors.py` prints `opening` and `steps`; the bottom row must be one straight line | a small square summit sanctuary in three-quarter view: four steps on the left to a porch, the only doorway in the left wall, a stepped roof with a lotus bud, a fire bowl, flat on one ground line | high (the user's rule for doors: flat on one line, nothing under the steps; three seeds), more seeds `kk-door-end-b`, `kk-door-end-c`     |

### Raiders (reference pictures)

| Name              | Seed | Layer or use                                                                                                                                                                                       | Parallax | Final game size                  | How to cut                               | What it must show                                                                                                                | Risk                                                                                      |
| ----------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `kk-prybar`       | 2727 | `prybar` concept and stance: the Pry Raider levers a block loose from the tier above and sends it tumbling at the hero (stand-in: `roller`) (1:1, magenta)                                         | 1.0      | body 60 s tall                   | `key 0.07`, `match`                      | a tall lean raider dusted with stone, a leather cap, a tool belt, a long iron pry bar held like a staff; body only               | low                                                                                       |
| `kk-lurker`       | 2786 | `lurker` concept and stance: the Leaf Lurker, the raider who hides behind cover and leaps out (stand-in: `assassin`) (1:1, magenta)                                                                | 1.0      | body 52 s tall                   | `purekey`, `key 0.07`, `match`           | a small wiry raider in a hooded cape of dry leaves, clay-streaked, a brick-red krama over his face, two sickle knives; body only | medium                                                                                    |
| `kk-lurker-poses` | 2787 | the Leaf Lurker's two key poses for the ambush: hidden behind cover (his cape's top shows over it) and the leap out (16:9, magenta)                                                                | 1.0      | crouch 30 s tall, leap 64 × 44 s | `purekey`, `key 0.09`, `pieces`, `match` | the same raider twice: crouched as a heap of leaves, and stretched in a pounce with both sickles raised                          | medium (two poses of one figure can drift apart)                                          |
| `kk-porter`       | 2788 | `porter` concept and stance: the Stone Porter turns his back to block with the slab he carries, then swings his hammer; the slab breaks off after enough blows (stand-in: `shield`) (1:1, magenta) | 1.0      | body 62 s tall, the slab to 78 s | `key 0.08`, `match`                      | a big broad raider with a looted carved slab on a carrying frame on his back, a forehead strap, a stone hammer; body only        | medium (the slab on his back is an odd thing: it may come as a backpack or a held shield) |

### Boss: the Stone Breaker (reference pictures)

| Name              | Seed       | Layer or use                                                                                                                                                         | Parallax | Final game size                                                                   | How to cut                                | What it must show                                                                                                                                                                          | Risk                                                                                                  |
| ----------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------- |
| `kk-boss-weapons` | 2789       | the Stone Breaker's things as their own sprites: the maul (and the broken one he drops when beaten), the paving block he throws, what falls from him (16:9, magenta) | 1.0      | maul 170 × 44 s, paving block 40 × 32 s, pulley block 30 × 44 s, collar 40 × 20 s | `key 0.16`, `pieces`                      | the maul whole and broken, a ripped-up paving block, a pulley block and hook, the bronze collar, rope coils                                                                                | medium                                                                                                |
| `kk-boss`         | 2726, 2727 | boss concept, idle: the reference the animation tool works from (stand-in body: `colossus`) (1:1, magenta)                                                           | 1.0      | in a 256 × 160 s frame: body 110 s tall, feet at (128, 156)                       | `purekey`, `key 0.15`, `match` 48 colours | the Stone Breaker standing: a wrestler's body dusted with stone, bronze collar, rope harness with a pulley block, quarryman's apron, both hands on the upright maul; body only, no effects | high (the reference every boss frame is drawn from), second seed `kk-boss-b`                          |
| `kk-boss-slam`    | 2728, 2729 | boss reference, the slam's wind-up: how the idle figure of `kk-boss` looks with the maul overhead, the pose every attack starts from (16:9, magenta)                 | 1.0      | body 110 s tall, the maul to 170 s, in a 256 × 192 s frame                        | `purekey`, `key 0.2`, `match` 48 colours  | the same chief with the maul swung up over his head, arched back, one foot forward; body and maul only, no effects                                                                         | high (a second pose of the same figure; the maul may leave the picture), second seed `kk-boss-slam-b` |

### Zone mock (composition target, not a game asset)

| Name            | Seed | Layer or use                                                                                                              | Parallax | Final game size          | How to cut                                   | What it must show                                                                                                                                                                                               | Risk                                                                  |
| --------------- | ---- | ------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------ | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `kk-mock-tiers` | 2730 | composition target for the Lower Tiers, built as its zone map says: the look to build toward, not game art (16:9, no key) | —        | a look only: 384 × 216 w | scale 0.28, no key; never cut pieces from it | the tier terrace, the block stack, the torn gap with the tunnel and the scaffold decks, the hanging block, the back wall and the tiers above against a sky with the storm coming, the hero small on the terrace | high (a whole scene from one prompt: a target, so one seed is enough) |

## The second seeds

| Job                  | Why it has a twin                                                                        |
| -------------------- | ---------------------------------------------------------------------------------------- |
| `kk-sky-storm`       | the boss's whole look; a storm drifts to purple and to black                             |
| `kk-pyramid`         | the picture people know the place by; the tiers may be miscounted or a temple put on top |
| `kk-red-gate`        | the zone's building; brick on magenta can come out rose and lose paint to the key        |
| `kk-tiers-above`     | the pyramid's look from on it; three bands that must tile                                |
| `kk-summit-crane`    | the arena's whole frame: the legs may come too close together or with a load on the hook |
| `kk-cover-road`      | the user asked for these by name; each must read as something to crouch behind           |
| `kk-cover-stone`     | the lintel may lie flat (too low to hide behind) and the pillar may grow a carved face   |
| `kk-fx-lightning`    | the storm's whole show; lightning drifts to violet                                       |
| `kk-tile-tier-top`   | the kit's most used strip; two passes also give a second variant                         |
| `kk-tile-top-caps`   | the pyramid's drop to open air, in tile size, with the inner side cut straight           |
| `kk-tile-lift-frame` | a tall keyed strip that must tile upward and must not read as a ladder                   |
| `kk-lift-deck`       | the mission's first device: the deck may come too short to fight on, or with cargo       |
| `kk-lift-pedestal`   | a new device; the top may come too narrow or rounded, or with a statue on it             |
| `kk-door-entry`      | the user's rule for doors: flat on one line, nothing under the steps; three seeds        |
| `kk-door-end`        | the user's rule for doors: flat on one line, nothing under the steps; three seeds        |
| `kk-boss`            | the reference every boss frame is drawn from                                             |
| `kk-boss-slam`       | a second pose of the same figure; the maul may leave the picture                         |

## The rides: what the tall pictures must do

All three shafts are one screen wide. A `9:16` plate at 0.5 is 384 × 684 w.

| Ride     | From the bottom up                                                                                                                                                            | Height                           | At about                |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- | ----------------------- |
| Hoist    | `kk-hoist-foot` (station), `kk-tile-tier-backwall` (a band), `kk-shaft-low` (684 w), `kk-tile-tier-backwall` under `kk-hoist-head`; `kk-tile-lift-frame` in front all the way | about 1150 w: three screens      | 82 w a second for 14 s  |
| Pedestal | `kk-derrick` (station), `kk-tile-tier-backwall` going paler, `kk-shaft-high` (684 w), `kk-tile-tier-backwall` bleached, the upper `kk-derrick`'s boom                         | about 1500 w: four screens       | 107 w a second for 14 s |
| Last     | the second `kk-derrick`, the upper half of `kk-shaft-high`, the lip of the top platform, `kk-summit-crane`                                                                    | about 560 w: a screen and a half | 80 w a second for 7 s   |

- `kk-canopy-sea` is what makes each ride read as height: on the hoist it starts above the deck
  and ends level with it; on the pedestal ride it starts level and sinks out of the bottom.
- The hoist tower keeps a clear shaft 110 w wide between its two frames; the deck (100 w) runs in
  it. The frames are cut into a far pair (behind the fighters) and a near pair (after them,
  darkened 0.3, at 1.15).
- The pedestal has no tower. It hangs at the screen's middle and sways; its rope goes up in code.
- A plate's top and bottom rows will not match the back wall tile's. Hide each join behind a
  cornice with its grass lip (the top row of `kk-tiers-above`, cut as a strip).
- The light changes on both long rides: tint the back wall band from the lower zone's light to the
  upper zone's.

## Terrain: drafts for the specs

The shapes are the game's own (`src/data/missions/ground-shapes.js`) and the tile drawer of Ta
Prohm and Preah Vihear (`tiles`, `platforms` of kind `tile`, `blocks`, `backs`, `dress`). A fighter
walks up a step of 8 w or less and jumps a taller one. The maps in `plan.md` put the lowest walked
floor of some zones under the road line; the game has no ground under the road, so each draft
lifts its zone until its lowest floor is 0, as the Cliff Edge did with `[-300, 64]`. These are
drafts to start from.

**Jungle Road** (2.5 screens, kit `kk-road`, lifted 32):

```js
ground: [
  [-300, 32], [304, 32], [304, 40], [320, 40], [320, 48], [400, 48],
  [400, 0], [464, 0], [464, 16], [480, 16], [480, 32], [496, 32], [496, 48],
  [720, 48], [720, 64], [896, 64], [896, 56], [912, 56], [912, 48], [928, 48],
  [928, 40], [944, 40], [944, 32], [960, 32],
],
platforms: [
  { at: 368, width: 32, rise: 80, kind: 'tile', depth: 16 },
  { at: 400, width: 32, rise: 48, kind: 'tile', depth: 16 },
  { at: 432, width: 64, rise: 48, kind: 'kkTrunk', solid: true },
  { at: 624, width: 48, rise: 80, kind: 'tile', depth: 16 },
],
backs: [[400, 432, 32, 0, 'kk-tunnel-back']],
```

The root ledge, the bank's overhang (the hollow is under it), the fallen trunk over the gully, and
the lintel on its stumps. The entry building stands at the zone's left end on the +32 line.

**The Moat** (3.5 screens, kit `kk-moat`, lifted 32 to meet the road; the water lies at +24):

```js
ground: [
  [-300, 32], [112, 32], [112, 40], [128, 40], [128, 48], [336, 48],
  [368, 48], [448, 48], [464, 48], [480, 48],
  [544, 32], [576, 32], [576, 48], [608, 48], [608, 64], [736, 64],
  [800, 64], [976, 64], [976, 72], [992, 72], [992, 80], [1344, 80],
],
moats: [[336, 368], [448, 464], [480, 544], [768, 800]],
platforms: [
  { at: 208, width: 48, rise: 80, kind: 'tile', depth: 16 },
  { at: 480, width: 64, rise: 32, kind: 'kkBambooBridge' },
  { at: 736, width: 32, rise: 64, kind: 'tile', depth: 16 },
],
exit: { kind: 'lift', at: 1216, width: 96, ride: 420, ease: [40, 60], arriveAt: 8, art: 'kkDeck' },
```

Water that is seen, with a waterline, a splash and a way back, is new for a `moats` span: today a
moat's water lies under the screen. The lake of the Tonle Sap is the nearest thing in the game.

**Lower Tiers** (3 screens, kit `kk-tier`, lifted 16 so the tunnel's floor is 0):

```js
ground: [
  [-300, 16], [352, 16], [352, 0], [544, 0], [544, 80],
  [736, 80], [736, 96], [800, 96], [800, 80], [1152, 80],
],
platforms: [
  { at: 240, width: 48, rise: 48, kind: 'kkScaffold' },
  { at: 352, width: 32, rise: 32, kind: 'kkScaffold' },
  { at: 384, width: 32, rise: 48, kind: 'kkScaffold' },
  { at: 416, width: 32, rise: 64, kind: 'kkScaffold' },
  { at: 448, width: 96, rise: 80, kind: 'tile', depth: 48, solid: true },
  { at: 992, width: 48, rise: 112, kind: 'kkScaffold' },
],
blocks: [[448, 544, 80, 32, { solid: true }]],
backs: [[448, 544, 32, 0, 'kk-tunnel-back'], [-300, 1152, 160, 16, 'kk-tier-backwall', { cap: true }]],
exit: { kind: 'lift', at: 1056, width: 88, ride: 420, ease: [40, 60], arriveAt: 8, art: 'kkPedestal' },
```

The tunnel is 32 w high under a roof three blocks thick, lit by Ta Prohm's tunnel lights (a `wash`
and two lamp `cone`s). The back wall stands 144 w over the first terrace; `kk-tiers-above` goes on
above it at 0.8.

**Upper Tiers** (3 screens, kit `kk-top`, lifted 32 so the broken ledges are not under 0):

```js
ground: [
  [-300, 32], [304, 32], [432, 32], [464, 32], [480, 32], [480, 48], [736, 48],
  [736, 56], [752, 56], [752, 64], [768, 64], [768, 72], [784, 72], [784, 80], [800, 80],
  [800, 88], [816, 88], [816, 96], [832, 96], [832, 104], [848, 104], [848, 112], [1152, 112],
],
moats: [[336, 432, 'air'], [464, 480, 'air']],
platforms: [
  { at: 304, width: 32, rise: 32, kind: 'tile', depth: 16 },
  { at: 336, width: 96, rise: 32, kind: 'kkBambooBridge' },
  { at: 368, width: 16, rise: 64, kind: 'kkHangBlock' },
  { at: 400, width: 32, rise: 80, kind: 'kkHangBlock' },
  { at: 352, width: 32, rise: 0, kind: 'tile', depth: 16 },
  { at: 400, width: 16, rise: 16, kind: 'tile', depth: 16 },
],
exit: { kind: 'lift', at: 1056, width: 88, ride: 210, ease: [30, 40], arriveAt: 8, art: 'kkPedestal' },
```

The last stair gains 64 w in eight walked steps. The highest floor is 112 w over the road line: a
fighter's head is then near row 42, still on the screen, but the camera may want to follow the
ground up here as it wanted to on the Gate Stairs.

**The Summit** (boss, kit `kk-top`):

```js
ground: [[-300, 0], [160, 0], [160, 16], [224, 16], [224, 0], [540, 0]],
moats: [[-300, 64, 'air']],
platforms: [{ at: 272, width: 32, rise: 48, kind: 'kkHangBlock' }],
```

The lift arrives over the air at the left; the great pedestal is the 16 w step; the hanging block
is the boss's to drop; `kk-door-end` stands at the right end on the road line.

## Where the cover and the breakables go

| Thing                                      | States | Zones                                | Blocks the way                                                      | What it does                                                              |
| ------------------------------------------ | ------ | ------------------------------------ | ------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| cover (`kk-cover-road`, `-stone`, `-camp`) | 1      | every fight zone, two to four a zone | no: it stands at the back of the play plane, fighters pass in front | a Leaf Lurker hides behind the ones marked `!` on the maps and vaults out |
| low obstacles (`kk-obstacles`)             | 1      | every zone                           | no, jumped (18–24 w)                                                | clutter and footing                                                       |
| crate, rice sack                           | 2      | every zone, the stations             | no                                                                  | loot or nothing                                                           |
| water jar, palm sugar pot                  | 2      | Jungle Road, The Moat, Lower Tiers   | no                                                                  | loot; the sugar is health                                                 |
| palisade                                   | 3      | the Red Gate                         | yes                                                                 | opens the way                                                             |
| hoist block                                | 3      | Jungle Road, Lower Tiers             | no                                                                  | the block drops on who stands under it, then is a step or loot            |

Never broken and never stood on: the spirit houses, the offerings, the pedestals, the great stair,
the gates, the two door buildings, the cover.

## Used again from earlier missions (no new art)

- `pv-lift-signal` (lantern post dark and lit, the gong) and `pv-fx-lift-ready` (ring, column,
  chevrons): the "ready" cue of all three lifts.
- `pv-tile-braziers` and `pv-tile-fx-flame`: the fire bowls in the shafts' niches and on the Red
  Gate; the flame is mirrored on the upper tiers so it leans to the left.
- `tp-fx-mist`, `tp-fx-motes`: morning mist on the Jungle Road, haze on the moat, motes in the
  shafts of `kk-fx-light`.
- Kulen's `k2-fx-water` (ripple rings, splashes): the moat.
- Ta Prohm's falling block and its warning shadow: the Pry Raiders' blocks, with `kk-fx-blocks` as
  the stone.
- The powder keg, the campfire, the rolling boulder.

## Left to code, not to a second run

- The treadwheel turns (`kk-treadwheel` rotated about its hub) whenever the hoist moves, and creaks
  to a stop.
- Ropes and chains: the deck's four ropes, the pedestal's hook rope and the hanging platforms' go
  on up to the top of the screen as lines in code, in the rope colour of the sprite.
- The pedestal's sway and the hanging blocks' swing are a rotation about the top of their rope;
  wider on the upper tiers.
- The Red Gate's two jamb colonettes, cut from `kk-red-gate` and darkened, pass in front of the
  hero as he goes through.
- Reflections on the moat: each `kk-moat-mid` ruin and the pyramid, mirrored, squashed to 40 %,
  at 0.3 alpha, with a 1 px sideways wobble.
- The tell of a hidden Lurker: the leaf tuft of `kk-fx-ambush` drawn over the cover's top row and
  nudged 1 px every two seconds; the glints blinked.
- Wind lean on the upper tiers: shear the top rows of grass and tarps a pixel or two to the left
  in time with the gusts.
- Lightning: a white flash of the whole sky plate for two ticks (0.5, then 0.25), a cloud flash
  from `kk-fx-lightning` behind the storm wall, then a bolt on the mast; thunder a beat later.
- Phase two of the boss: `kk-sky-storm` pulled 0.2 toward `#2c4a5c`, `kk-fx-rain` scrolling to the
  lower left, wet paving as a 1 px pale line along the top strip.
- The tint of everything keyed, from green-gold on the road to pale gold and teal-slate on the top.

## Art direction

**Palette anchors.** These are what the prompts ask for. Sample them again from the four sky
plates once they exist.

| Use                                                         | Hex                                                              |
| ----------------------------------------------------------- | ---------------------------------------------------------------- |
| sky on the road: pale lemon, soft aqua                      | `#f4eec0`, `#9fd2c8`                                             |
| sky on the moat: hot blue, haze, cloud white                | `#4a9fd8`, `#f1e9c4`, `#f6f3e4`                                  |
| storm: cloud wall, deep teal, cloud base, sunlit cloud edge | `#3d5068`, `#2c5a66`, `#56687c`, `#f3e6b8`                       |
| haze for far and middle layers: road, moat, tiers, top      | `#e6e2a8`, `#f1e9c4`, `#e9ecc8`, `#cfdcc0`                       |
| key light: road, moat and tiers, storm                      | `#e9dc8a`, `#fff0b8`, `#ffe7a0`                                  |
| shadow tint: road, moat and tiers, storm                    | `#3f6a70`, `#3a6276`, `#2c4a5c`                                  |
| pyramid sandstone: lit, mid, shaded                         | `#e2c98f`, `#b79a66`, `#566a74`                                  |
| bleached top stone: lit, mid, shaded                        | `#efe2bc`, `#c4b48e`, `#4f6470`                                  |
| lichen: charcoal, rust                                      | `#55545a`, `#b8643a`                                             |
| laterite: lit, shaded                                       | `#c4622f`, `#7a3a2a`                                             |
| brick: lit, shaded                                          | `#c8552c`, `#8e3a26`                                             |
| leaves: olive, sage, bottle, dry                            | `#5a6b2c`, `#8a9a54`, `#2f5a44`, `#c9a24a`                       |
| moat water: surface, glint, deep                            | `#3f8f86`, `#e8f2c8`, `#235058`                                  |
| raider timber lit and shaded, bamboo, rope, rust, tarp      | `#a87a4c`, `#4a3c3a`, `#c8b25e`, `#cfae72`, `#8c3b2e`, `#b9a779` |
| bronze                                                      | `#d9a441`                                                        |
| lightning: core, halo                                       | `#f4fbff`, `#9fd8f0`                                             |
| the hero's green, used by nothing else                      | `#24be59`                                                        |
| outline of every sprite                                     | `#040000`                                                        |

In the palette fold, pull any pink toward `#c8552c` (brick) or `#f6f3e4` (flowers), any purple
toward `#3d5068`, and any violet in the lightning toward `#9fd8f0`.

**Light**

- One sun on the upper left, never painted: light on left and top edges, shade to the right and
  under. Shadows on the ground fall to the right and get shorter as the hero climbs toward midday.
- Shafts (`kk-fx-light`) slant from the upper left to the lower right at 0.25–0.4, only on the
  Jungle Road, three or four a screen, with a leaf dapple on the road under each.
- The storm wall of `kk-sky-storm` is the darkest large thing on the top, and it is behind
  everything: the play plane in front of it is lit hard from the left, pale stone against dark
  sky. That contrast is the look of the last two zones.
- Lightning is the only cold light in the mission, and only from the Upper Tiers on.

**How the hero stays readable**

- He is near black, 30 w tall. Behind rows 110–190 nothing wider than 8 w is darker than
  `#566a74`: far and middle layers are hazed, near layers get `groundhaze` from row 100 down.
- All four sky plates keep their lowest quarter pale and plain.
- On the tiers he fights in front of `kk-tile-tier-backwall`, asked "soft and pale with low
  contrast … so a dark figure shows clearly against it".
- In the tunnel he fights in front of the darkest wall in the batch: a lamp `cone` stands behind
  the fight's middle, and the wall is lifted toward `#566a74` if he sinks into it.
- Front layers stay below row 150 or above row 60 and carry a rim and little else.
- Additive light is drawn under the fighters' outline pass, never over 0.6; the lightning's white
  flash never covers the fighters.

## Code the art needs that the game may not have yet

A raider that hides behind a cover and vaults out, with its tell (`hideIn`); a moat whose water is
seen, with a waterline, reflections and a splash; a lift that hangs and sways; a wheel that turns
with a lift; a back plate swapped in mid-ride (the game has this from Preah Vihear); a hazard that
strikes on a timer with a warning (the lightning mast); a boss's hanging block that drops and is
hauled up; rain and a sky flash; three rides in one mission.

## Risks

- Nothing in this batch has been run. The 19 extra seeds are the only cover.
- **The doors.** The rule is new: flat on one line, nothing under the steps. Krea likes to seat a
  building on a mound or a slab. Three seeds each; the check is step 3 of the cut plan. A door that
  comes with a plinth can have the plinth cut off level if the steps still meet the cut.
- **Purple and black in the storm.** `kk-sky-storm`, `kk-sky-tiers`, `kk-card`, `kk-card-boss` and
  `kk-fx-lightning`. A purple plate can be folded toward slate-blue; violet lightning toward cyan.
- **Rose brick on magenta.** `kk-red-gate`, `kk-cover-road` (the brick shrine), `kk-road-mid`,
  `kk-moat-mid`. `purekey.py` takes strong pink for background: look at the brick's lit edges.
- **White on magenta** takes a pink fringe: the lotus, the orchids, the egret, the water of
  `kk-life-spout`, the cream flowers of `kk-canopy-sea` and `kk-tiers-front`.
- **The pyramid** (`kk-pyramid`) may come with five or nine tiers, a temple on top, or carved
  faces. Any count of even tiers from five up is the pyramid; a temple on top is not.
- **Cover too small.** A cart, a lintel or a wind-break may come low or see-through. Anything
  under 36 w tall when the hero is 30 w is used as a low obstacle instead, and that spot's Lurker
  moves to another cover.
- **Faces and figures.** The pillar and the lintel of `kk-cover-stone`, the pedestals with feet, the
  carved blocks, the Stone Porter's slab. Paint out any face; a pedestal that comes with a whole
  statue is not used.
- **The treadwheel** must be round, flat and alone to turn in code: tidy it by hand.
- **The lifts** may come with a floor too short to fight on, or with cargo, a statue or a rider.
  The prompts give the floor's width against its height and ask for nothing on it.
- **`kk-tiers-above` and `kk-canopy-sea`** must tile and may not. Cut one clean repeat by hand;
  `overlap` the canopy's ends.
- **Tiles.** As on Preah Vihear: a top strip may show its top surface; "every stone block the same
  size" holds inside one sheet at best; ends will not match exactly; counts ("ten low steps",
  "three blocks wide") are often off by one. Each sheet is scaled on its own.
- **Three states** (`kk-barricade-break`, `kk-hoist-block`) can come as three different things.
- **Loops** (`kk-life-spout`, `kk-life-oxen`, the hornbill, the winged seed) are key shapes, not
  smooth loops; expect to draw in-betweens or blend in code.
- **Tiny things** (`kk-life-insects`, `kk-life-birds`, `kk-fx-leaves`, `kk-loot`, the dressing
  sheets) come too big and too detailed; they are cut down hard and tidied by hand. Twelve things
  on a dressing sheet may come as ten or fourteen: use what comes.
- **The ambush marks** (`kk-fx-ambush`): the eye glints and shake marks may come as symbols. Then
  they are two pixels and three lines drawn by hand.
- **The boss** may come with dust, lightning or a second weapon, or with two different mauls in
  `kk-boss` and `kk-boss-slam`. `kk-boss-weapons` is the maul to keep.
- **The Stone Porter's slab** may come as a backpack or a held shield. A held shield is fine; a
  backpack is not him.
- **Seeds used twice.** Thirty seeds serve two prompts each. This is harmless, but a file is
  always found by its name, never by its seed.
- All of it still needs the palette fold, the haze and sizing against the 30 w hero before it sits
  beside the other roads.
