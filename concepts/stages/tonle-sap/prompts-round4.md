# Tonle Sap, round 4: one scene per zone

35 Krea jobs in `scripts/batch17.json` (names `r4-…`, seeds 2401–2435), written from what the
play-test said is missing: a scene of its own for every zone, an open lake with a horizon, a real
Floating Market, Croc's Pool as an arena, foreground framing, lamp light, a lightning state, mist,
a pier at each end of the lake, and a way-in from the Bayon.

Two rules run through every prompt:

- **Paint it lit, tint it in code.** No keyed prop says "night" (Krea paints those near black). They
  ask for warm lamp-lit wood with pale blue moonlight on the top edges, and the night tint of
  `scripts/match.py` (`night`, strength 0.5–0.7, lamps and flames left out of it) puts them in the
  storm.
- **Light is painted on black, not on magenta.** A glow has no hard edge to key. The light jobs sit
  on flat `#000000`, are scaled without a key, and are drawn with `lighter` (additive), or their
  brightness becomes their alpha.

Sizes: a `21:9` painting is 1568×672, so `key 0.3214` gives 504×216, a full-height strip. A `16:9`
sheet is 1368×768 and a `1:1` is 1024×1024. Every keyed sheet goes through `scripts/purekey.py`
first, then `painting_layers.py key <scale>`, `pieces` where it holds more than one thing, and the
palette fold (48 colours a layer, 32 a sprite).

## Tested on the pod (2026-12-01)

Eight of the riskiest prompts ran as `r4test-…` (in `~/ComfyUI-Shared/output/tonle-sap/`). Same
prompt and seed as the batch, so the batch draws the same pictures again.

| Test                    | Result | Note                                                                                                                                                                                  |
| ----------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `r4test-lake-back`      | pass   | indigo and violet clouds with teal edges, moon and silver path, a line of village lamps on the horizon, hill with a spire on the left; horizon at 69% of the height                   |
| `r4test-village-houses` | pass   | five different houses with gaps, turquoise and blue paint, tin and thatch, lit doors, laundry, a boat under the shed                                                                  |
| `r4test-wayin-bayon`    | pass   | kept the order left to right: face gate with fig roots and palm, seven-headed naga, stone steps, fire bowl, pier posts, lantern, boat; a near-black shadow under the causeway to trim |
| `r4test-pool-raft`      | pass   | truly edge-on: a row of round log ends under a thin plank line, a lantern at each end; no fence wall                                                                                  |
| `r4test-fx-glow`        | pass   | black ground works: deck pool, light cone, orange and silver reflection streaks, blue glow; the halo came as a hollow ring (the `-b` job asks for a filled disc)                      |
| `r4test-fx-bolts`       | pass   | three forked bolts and a lit cloud with a bolt, clean on black                                                                                                                        |
| `r4test-market-hanging` | pass   | awning edge, seven lanterns on a swag, fish, bananas, garlic, chillies, pennants; the two nets are an open mesh, so magenta shows through (cut them, or fill the holes dark)          |
| `r4test-fx-mist`        | fail   | a grey band with flame curls, and Krea added magenta by itself; both mist jobs in the batch are rewritten and not tested                                                              |

## The jobs

Parallax 1.0 is the play plane (the road, the boats). `once` means drawn one time at its zone, like
`way-in.png`, not tiled.

### Way in

| Name               | Zone              | Layer or use                  | Final game size | How to cut                                                      | What it must show                                                                                                                                                                  |
| ------------------ | ----------------- | ----------------------------- | --------------- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `r4-wayin-bayon`   | start of the road | way-in, `once`, parallax 0.45 | 384–504 × 216   | `key 0.3214`, trim the black shadow, haze 0.15 toward `#3d5378` | the Bayon road ending at the lake, left to right: face gate with fig roots, naga balustrade, stone steps into the water, fire bowl, the first pier posts with a lantern and a boat |
| `r4-wayin-bayon-b` | start of the road | second seed of the same       | same            | same                                                            | same; pick one                                                                                                                                                                     |

### Stilt Village (2 screens)

| Name                   | Zone                  | Layer or use                                                            | Final game size                                       | How to cut                                                               | What it must show                                                                                                                                                                          |
| ---------------------- | --------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `r4-village-houses`    | Stilt Village         | near layer, parallax 0.45, replaces the one row of the same house       | 504 × 216 strip, a house 95–140 tall, a door about 45 | `key 0.3214`, `pieces` into 5 houses, `place` them with gaps over 730 px | five different stilt houses with gaps: tin and turquoise hut, two-storey thatch, boat shed, blue-shutter porch house, lookout hut; lit doors and windows, laundry, a lantern on each porch |
| `r4-village-houses-b`  | Stilt Village         | second seed of the same                                                 | same                                                  | same                                                                     | five more houses to mix in, so no house shows twice in 2 screens                                                                                                                           |
| `r4-village-setpieces` | Stilt Village         | near layer landmarks, parallax 0.45 (the pagoda may sit at 0.25, hazed) | each 120–150 tall                                     | `key 0.2`, `pieces`                                                      | the village pagoda (tiered orange roof, gold finials, candles), the raiders' watchtower (fire basket, black flag, bell, shields), the meeting hall (bronze drum, lantern row)              |
| `r4-village-life`      | Stilt Village, Market | dressing on the near layer's porches, parallax 0.45                     | people about 30 tall, animals 10–16                   | `key 0.10`, `pieces`                                                     | fisherman mending rope, woman at a shutter, child behind a jar, cat, sleeping dog, rooster, stove with coals and a steaming pot, fish rack                                                 |
| `r4-village-front`     | Stilt Village         | foreground front layer, parallax 1.2                                    | pieces 40–110 tall, on a 504 × 216 strip              | `key 0.3214`, `pieces`, place with gaps of 200 px or more                | dark mooring post with a lit lantern, naga prow tip, drying-fish rack, oars and a rolled net, reeds                                                                                        |

### Floating Market (3 screens)

| Name                 | Zone                              | Layer or use                                                                                       | Final game size                                      | How to cut                                                            | What it must show                                                                                                                                                                                             |
| -------------------- | --------------------------------- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `r4-market-stalls`   | Floating Market                   | near layer, parallax 0.45                                                                          | 504 × 216 strip, a stall about 110 wide, 80–100 tall | `key 0.3214`, `pieces`, `place` over 900 px with the boats between    | four stalls on rafts and boats: fruit boat (saffron awning), noodle boat (steam, charcoal glow, striped awning), shop hut (tin roof, teal walls, bottles), dried-fish stall (red umbrella); a lantern at each |
| `r4-market-stalls-b` | Floating Market                   | second seed of the same                                                                            | same                                                 | same                                                                  | four more stalls, so 3 screens never repeat one                                                                                                                                                               |
| `r4-market-boats`    | Floating Market                   | near layer between the stalls, parallax 0.45; the flat raft can also be `raft` platform art at 1.0 | each about 110 × 40–60                               | `key 0.3214`, `pieces`                                                | cargo sampan with a woven roof and watermelons, rowing boat with fish baskets and a krama, houseboat with laundry, bamboo raft with jars, rice sacks and a lantern                                            |
| `r4-market-gateway`  | Floating Market, its first screen | near layer landmark, `once`, parallax 0.45                                                         | about 160 × 160                                      | `key 0.16`                                                            | the market's gateway: carved posts, curved beam with Khmer tips, blank signboard, a row of red and orange lanterns, saffron, red and teal pennants                                                            |
| `r4-market-hanging`  | Floating Market                   | foreground front layer from the top edge, parallax 1.2                                             | 504 × about 100 (rows 0–100)                         | `key 0.3214`; cut the two nets out or fill their holes with `#141a2e` | lantern swag, awning edge, dried fish, bananas, garlic, chillies, pennants hanging over the fight                                                                                                             |

### Boat Chase (4 screens, the open lake)

| Name                  | Zone                                 | Layer or use                                                                                     | Final game size                                     | How to cut                                                                                                               | What it must show                                                                                                                                                                            |
| --------------------- | ------------------------------------ | ------------------------------------------------------------------------------------------------ | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `r4-lake-back`        | whole road, seen most on the lake    | back plate, parallax 0.03                                                                        | 536 × 216                                           | `plate`, top 8% cropped so the horizon lands near row 142, 48 colours                                                    | storm clouds in indigo and violet with teal edges, moon in a gap, silver path, a flat horizon with a line of far lamps, Phnom Krom with its spire on the left                                |
| `r4-lake-back-b`      | whole road                           | back plate, other wording (no "night", a rose band on the horizon that answers the Bayon's dusk) | same                                                | same                                                                                                                     | the same lake with a last thin rose light under the clouds; pick one plate                                                                                                                   |
| `r4-lake-far-village` | Boat Chase                           | far strip on the horizon, parallax 0.08                                                          | 504 × about 28                                      | `key 0.3214`, its foot on the plate's horizon row, haze 0.35 toward `#3d5378`; code mirrors it at 35% for the reflection | a very far floating village: dozens of tiny houses and boats, amber windows, masts, one pagoda roof                                                                                          |
| `r4-lake-mid-props`   | Boat Chase                           | middle layer, parallax 0.25 (hut, fence, wreck) and 0.45 (marker pole, treetop, fisherman)       | pieces 40–90 tall                                   | `key 0.2`, `pieces`, haze 0.25 on the 0.25 ones                                                                          | a lone hut on stilts with a lantern, fish-trap fence, channel pole with lantern and red flag, drowned treetop with an egret, fisherman's boat with a lantern, half-sunk hull, hyacinth clump |
| `r4-lake-front`       | Boat Chase                           | foreground front layer, parallax 1.5, for the feel of speed                                      | pieces 50–120 tall                                  | `key 0.3214`, `pieces`, gaps of 300 px or more                                                                           | leaning channel post with a lit lantern, drowned treetop, broken prow, wind-bent reeds, oil-drum buoy with a flag                                                                            |
| `r4-pier-market`      | end of the market, start of the lake | ground art on the play plane, 1.0                                                                | about 274 × 150, its deck on the road's surface row | `key 0.2`                                                                                                                | the boarding pier: a long level deck on braced stilts ending in open air on the right, ticket hut, crates, ropes, three lanterns, bell, tyre fenders                                         |
| `r4-pier-forest`      | end of the lake, start of the forest | ground art on the play plane, 1.0                                                                | about 274 × 150                                     | `key 0.2`                                                                                                                | the landing: a crooked deck ending in open air on the left and built onto tree roots on the right, spirit house with candles, torch, a board of crocodile skulls                             |

### Flooded Forest (2 screens)

| Name               | Zone                     | Layer or use                                                                                                                | Final game size                          | How to cut                                                      | What it must show                                                                                                                       |
| ------------------ | ------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `r4-forest-far`    | Flooded Forest           | far layer, `once`, parallax 0.12, in front of the shared sky (keeps the moon, where `forest-back` would swap the whole sky) | 504 × 216                                | `key 0.3214`, haze 0.3 toward `#5b6f96`, both ends dithered out | a far wall of drowned trees in three depths of blue haze, mist at their feet                                                            |
| `r4-forest-shrine` | Flooded Forest, mid zone | near layer landmark, `once`, parallax 0.45                                                                                  | about 240 × 192, the crown under the HUD | `key 0.25`                                                      | a strangler fig over a half-sunk shrine tower: roots on carved stone, a stone face, a lit doorway, naga head, spirit house, white lotus |

### Croc's Pool (boss)

| Name             | Zone        | Layer or use                                                                 | Final game size                                                     | How to cut                                            | What it must show                                                                                                                                            |
| ---------------- | ----------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `r4-pool-raft`   | Croc's Pool | ground: the raft the fight stands on, 1.0                                    | about 392 × 34                                                      | `key 0.25`; lantern posts cut off as their own pieces | a long raft seen edge-on: round log ends in a row, a thin plank line, rope, a lantern at each end, claw marks                                                |
| `r4-pool-raft-b` | Croc's Pool | other build of the same (logs lengthwise)                                    | same                                                                | same                                                  | pick the one whose top line is straight                                                                                                                      |
| `r4-pool-props`  | Croc's Pool | arena dressing, near layer 0.45 over `pool-back`, the small ones on the bank | pieces 30–110 tall                                                  | `key 0.2`, `pieces`                                   | wrecked hulls, skull stakes with red cloth, altar with gold bowls and candles, nest with eggs, fallen naga head, fire bowl on a post, bones and rusty swords |
| `r4-pool-front`  | Croc's Pool | foreground front layer, parallax 1.15                                        | 504 × 216, paint only in the bottom 40 rows and the two top corners | `key 0.3214`                                          | a dark frame: lotus leaves and buds, short reeds, bones along the bottom, a root arching up at each end, the middle empty                                    |

### Light, weather and life (every zone)

| Name                  | Zone                                            | Layer or use                                                                           | Final game size                                                 | How to cut                                       | What it must show                                                                                                                                    |
| --------------------- | ----------------------------------------------- | -------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `r4-lamp-posts`       | Village, Market, piers                          | props on the play plane and the near layer; each one is where a light pool comes from  | posts 70–90 tall, small ones 24–40                              | `key 0.14`, `pieces`; left out of the night tint | bamboo lamp post, fire basket on a pole, storm lamp on a crate, lantern string between two posts, spirit house with candles, torch on a mooring post |
| `r4-fx-glow`          | every zone                                      | FX, additive (`lighter`) at 0.25–0.4                                                   | halo 48, deck pool 96 × 16, cone 40 × 80, streaks 12–40 × 60–90 | scale 0.2, no key, `pieces` by brightness        | lamp halo, pool of light on a deck, light cone, orange lamp streak on water, silver moon path, blue-white glow                                       |
| `r4-fx-glow-b`        | every zone                                      | second seed, the halo asked as a filled disc                                           | same                                                            | same                                             | same; take the best of each kind from the two sheets                                                                                                 |
| `r4-fx-mist`          | every zone, thickest in the forest and the pool | FX, additive at 0.3–0.5, drifting at 0.3 behind the fight and one bank at 1.1 in front | wisps 80–200 × 16–40                                            | scale 0.2, no key                                | four fog shapes on black: flat wisp, thick bank, curling ribbon, puff                                                                                |
| `r4-fx-mist-b`        | every zone                                      | other wording: one fog bank across the bottom                                          | 504 × about 70, tiles after `overlap`                           | scale 0.3214, no key                             | a long low bank with a ragged dithered top                                                                                                           |
| `r4-fx-bolts`         | sky                                             | FX, additive over the back plate for 2–4 frames of a flash                             | bolts 120–150 tall                                              | scale 0.2, no key                                | three forked bolts and a cloud lit from inside                                                                                                       |
| `r4-fx-lantern-swing` | Village, Market                                 | prop frames: lanterns swing in the storm wind                                          | 3 cells of about 24 × 40                                        | `key 0.1`, cut in thirds                         | the same paper lantern straight, left, right, hook fixed                                                                                             |
| `r4-fx-flag`          | watchtower, engine boats, buoy                  | prop frames                                                                            | 4 cells of about 36 × 48                                        | `key 0.1`, cut in fourths                        | the same ragged black flag in four wave shapes                                                                                                       |
| `r4-life-egret`       | lake, forest                                    | life, back plane at 0.25, crosses the sky band now and then                            | 4 cells, the bird about 24 wide                                 | `key 0.06`                                       | the same egret: wings up, level, down, glide                                                                                                         |
| `r4-life-fish`        | lake                                            | life on the play plane's water                                                         | 4 cells of about 28 × 36, the fish about 14                     | `key 0.07`                                       | the same fish: ring, leap, top of the jump, dive with a splash                                                                                       |

## Art already made that stays

Nothing here is asked for again: `ground2` (boardwalk), `market-ground` (raft deck), `water3`,
`water-front`, `mid-layer` (far village behind the Stilt Village at 0.2), `market-mid` (far market
row at 0.2), `props-market`, `pod-lanterns` (lantern string, fish, trap, float), `breakables`,
`planks-break`, `fence-break`, `docks2` (small jetties), `obstacles2`, `gate2`, `front-layer`
(reeds), `forest-mid`, `forest-canopy`, `forest-platforms2`, `props-forest`, `pool-back` (the
arena's plate, `once`), `splash-fx`, `wake-fx`, `fx-storm`. `village-near` stays as two or three
single houses cut out of its row, mixed in with the new ones. `back2` and `back-flash` are the
fallback if neither new plate is kept.

### The flash, after a plate is picked

A painted flash has to sit on the same horizon as its plate, so it is made from the plate, not in
this batch: `r4-fx-bolts` over the plate already gives the flash with no second painting. For a
fully repainted flash, upload the chosen plate to the pod's `input/tonle-sap/` and queue:

```json
[
  {
    "name": "r4-lake-flash",
    "ratio": "21:9 (Ultrawide)",
    "seed": 2441,
    "init": "tonle-sap/r4-lake-back.png",
    "denoise": 0.55,
    "text": "pixel art, wide side-scrolling game background, the open Tonle Sap lake in a monsoon storm, a bright lightning flash lights the storm clouds from inside in white, pale blue and violet, the whole lake reflects the flash, the same flat horizon with a thin line of tiny amber village lamps, the same low hill with a temple spire on the left, no rain, no characters, no boats in front"
  }
]
```

`gen.py` stops at the first job whose `init` file the pod does not have, which is why no job in
`batch17.json` uses one.

## Art direction

The earlier roads set the bar: the Bayon and Firefly Hollow are saturated (violet, indigo, one warm
accent), have one large thing to look at on every screen, and keep a pale band behind the fighters.
Tonle Sap so far is grey-navy, one house repeated, and near black exactly where the hero stands.

**Palette anchors**

| Use                                                    | Hex                                        |
| ------------------------------------------------------ | ------------------------------------------ |
| cloud shadow, deepest sky                              | `#0b091c`                                  |
| storm indigo                                           | `#14173a`                                  |
| storm violet (answers the Bayon's `#4a215a`)           | `#242258`                                  |
| cloud edge, moonlit blue                               | `#2f5274`                                  |
| lit cloud rim, moon glint on water                     | `#658a8f`, `#b9d4e0`                       |
| moon                                                   | `#dfe6c8`                                  |
| lake, deep and mid                                     | `#032231`, `#10333b`                       |
| haze colour for far layers                             | `#3d5378`                                  |
| mist, the pale band behind the fight                   | `#5b6f96`, `#a8b6d8`                       |
| lamp core, lamp amber, ember                           | `#ffd27a`, `#f08a3c`, `#b4472a`            |
| lamp-lit wood, wood in shadow                          | `#8a5a3a`, `#2e2238`                       |
| village paint: teal, tin-roof rust, saffron, krama red | `#2f7a78`, `#8c3b2e`, `#e0a030`, `#b8323a` |
| ruin stone, lit and shaded                             | `#79887a`, `#47544c`                       |
| front layer body and its rim                           | `#0a1020`, `#6f8fc0`                       |
| the hero's green, used by nothing else                 | `#24be59`                                  |
| outline of every sprite                                | `#040000`                                  |

**Light sources and where they fall**

- The moon, high and right of the middle: a 1 px pale blue rim on every top edge, the silver path on
  the lake, glints on wave crests. It is the only cool light.
- Lamps, fire baskets and candles, amber: a halo of 24–40 px round each (rows 90–130 for hanging
  lanterns), a flat pool on the deck under it (rows 184–190), and a broken streak on the water
  below. Additive, never over 0.4, so the hero's outline holds. One lamp every 90–140 px in the
  village and market, one every screen or two on the lake, candles and one fire bowl in the forest
  and the pool.
- Lit doors and windows are back light: amber rectangles behind the play row.
- Lightning: for 2–4 frames a bolt on the sky plane and everything below lifted toward `#b9d4e0`
  by 0.25; front layers stay black against it.
- Mist takes the lamp colour within a halo and the moon colour elsewhere.

**Depth plan** (parallax; the sky plate is shared by every zone, so the moon never jumps)

| Zone            | 0.03              | 0.08–0.25                                | 0.45 near                                    | 1.0 play plane                           | front                        |
| --------------- | ----------------- | ---------------------------------------- | -------------------------------------------- | ---------------------------------------- | ---------------------------- |
| Way in          | lake plate        | —                                        | `r4-wayin-bayon` (`once`)                    | boardwalk                                | `front-layer` reeds 1.2      |
| Stilt Village   | lake plate        | `mid-layer` 0.2, pagoda 0.25             | new houses, watchtower, hall, villagers      | `ground2`, lamp posts, `gate2`           | `r4-village-front` 1.2       |
| Floating Market | lake plate        | `market-mid` 0.2                         | gateway, stalls, moored boats                | `market-ground`, rafts, `r4-pier-market` | `r4-market-hanging` 1.2      |
| Boat Chase      | lake plate, bolts | far village 0.08, hut, fence, wreck 0.25 | marker pole, treetop, fisherman, spaced wide | boats, `water3`, `water-front`, fish     | `r4-lake-front` 1.5          |
| Flooded Forest  | lake plate        | `r4-forest-far` 0.12                     | `forest-mid` trunks, `r4-forest-shrine`      | `r4-pier-forest`, `forest-platforms2`    | `forest-canopy` 1.2, reeds   |
| Croc's Pool     | —                 | `pool-back` 0.3 (`once`, covers the sky) | `r4-pool-props`                              | `r4-pool-raft`                           | `r4-pool-front` 1.15, canopy |

A near strip at 0.45 needs 730 px for a 2-screen zone, 900 for the market and 1075 for the lake;
neighbouring zones overlap by about 380 px there, which is where one zone's last pieces thin out
and the next one's begin.

**How the hero stays readable**

- The Moss Shade is near black with a green glow, 60 px tall, on rows 124–188. Behind those rows
  nothing wider than 8 px is darker than `#14173a`: near layers are hazed 0.2–0.3 toward `#5b6f96`
  from row 110 down, and the mist band lies on rows 150–190.
- Dark on warm reads best, so doors, windows and lamp halos sit at his height; black doorways and
  bare black stilts (the current `near.png`) do not.
- `#24be59` is his alone: no green lanterns or fireflies, mangoes and bananas dulled toward
  `#5a7a3a` and kept on stalls above row 120, the forest in teal, the crocodile in olive.
- Front layers cover at most a quarter of the screen's width at once: pieces that rise from the
  bottom stay below row 150, pieces that hang stay above row 100, and both carry no detail but a
  rim. The boss arena's front is only its bottom strip and two corners.
- Rain and additive light are drawn under the hero's outline pass, so `#040000` stays whole.

## Risks

- Only 8 of 35 were tested. Mist failed once; its two new wordings are untested, and the game's own
  `mist` ambient is the fallback.
- Frame sheets (`lantern-swing`, `flag`, `egret`, `fish`) can come with frames that barely differ
  (as `fx-fire` did) or as four different things; the egret and the fish are the likeliest to fail.
- Sheets of many pieces set their own scale, so the `key` scale in the table is a start: size each
  piece against the hero (a door about 45 px, a person on a porch about 30).
- `purekey.py` treats strong pink as background. The prompts for keyed sheets avoid pink and
  purple, but check the red lanterns, the rambutan and the krama red after it runs. (The rose band
  of `r4-lake-back-b` is safe: a plate is not keyed.)
- Nets and anything woven show magenta through the mesh (seen again in the test): cut them or fill
  the holes.
- The signboard of the gateway may get fake letters; paint it blank.
- Krea's stone in the way-in is cleaner than the Bayon's own; if it clashes, keep Krea's steps and
  pier and set real pieces of `bayon/near.png` on the left, dimmed, as the README does for Angkor.
- The new plate's horizon is at 69% of its height; cropped as in the table it crosses the hero's
  chest on the lake, so the lake's teal there must stay mid-dark, not black (it is `#10333b`).
- Code the art needs and the game may not have yet: zone layers placed `once` at an offset, a front
  layer per zone, additive drawing for light sprites and bolts, a reflection of the far village.
- All of it still needs the palette fold, the night tint and the haze before it sits beside the
  other roads.
