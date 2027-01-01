# Picture list

Each picture the mission needs, the painting it comes from, and whether it went through Pixelize.
Folders: **R1** = `~/ComfyUI-Shared/output/banteay-srei-24/bs-<name>_00001_.png`, **R2** = `~/ComfyUI-Shared/output/round-2/banteay-srei/`,
**GPT** = `chatgpt/` beside this file. All 209 paintings were looked at on 2026-12-29.

Verdict: **use** = good as it is; **part** = only some pieces; **no** = do not use; **order** = a new painting is needed.
Pixelize: `no` = not yet. Nothing goes in the game while it says `no`.

## All zones

| Picture                                                         | Painting                           | Verdict | Why                                                                                                | Pixelize                                                 |
| --------------------------------------------------------------- | ---------------------------------- | ------- | -------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| egret (stand, eat, fly)                                         | R1 life-egret                      | use     | true shape, matte                                                                                  | no                                                       |
| buffalo (stand, graze, lie in water)                            | R1 life-buffalo                    | use     | shade is plum: turn to umber                                                                       | no                                                       |
| mynah                                                           | R1 life-mynah                      | use     |                                                                                                    | no                                                       |
| frog, dragonfly, lizard, hen, ducks, kingfisher, squirrel, fish | R1 life-small                      | part    | the cut duck: no; dragonflies seen from above: far and small only                                  | no                                                       |
| falling leaves                                                  | R1 life-leaves                     | use     |                                                                                                    | no                                                       |
| lamps                                                           | R1/R2 lamps, lamps-r2              | part    | hanging pots of r2b; the brass storm lamp looks modern: no                                         | no                                                       |
| bell on a post                                                  | R2 lamps-r2                        | use     |                                                                                                    | no                                                       |
| offerings, spirit house                                         | R1 dress-offerings, road-near      | part    | not the tin with sticks                                                                            | no                                                       |
| crates, tubs                                                    | R2 breakables-crates-r2b           | part    | rough wood; not the shiny iron-bound tub                                                           | no                                                       |
| jars                                                            | R1 breakables-jars                 | no      | shiny like plastic                                                                                 | order                                                    |
| sacks                                                           | R1 breakables-sacks                | part    | the sacks, not the bamboo rack                                                                     | no                                                       |
| loot                                                            | —                                  | use     | the game's own                                                                                     | done                                                     |
| dawn light, mist, dust, shafts                                  | code                               | —       | light may be code                                                                                  | —                                                        |
| end gate, rose stone                                            | GPT gate/rose-gate (request 41)    | use     | seen from the side since 2027-01-01 (user: the first faced the wrong way; kept in gate/front-view) | yes: 20 colours, two picture pixels to one of the game's |
| start gate, village                                             | GPT gate/village-gate (request 41) | use     | seen from the side too; laid as painted so its light comes from the left                           | yes: 20 colours                                          |

## 1 Sugar-Palm Road

| Picture                                                                          | Painting                                                                                                                    | Verdict | Why                                                                                                                                                 | Pixelize                                     |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| sky                                                                              | R1 sky-first                                                                                                                | use     | blue with a rose-gold band; its mauve band turned to slate                                                                                          | yes, 24 colours                              |
| far trees                                                                        | GPT far/road-far (R1 road-far is out: one tree again and again)                                                             | use     | pale, uneven, no two alike                                                                                                                          | yes, 14 + 8 colours                          |
| rice field                                                                       | GPT far/road-field (R1 road-paddy is out: the rows are a grid)                                                              | use     | lilac water turned to slate first                                                                                                                   | yes, 16 colours                              |
| near water, its light                                                            | code (scripts/road_water.py)                                                                                                | use     | water and light may be code; the floor and the fish are EMPTY until they are painted                                                                | not a painting                               |
| farm house on long legs, three sugar palms                                       | ChatGPT road/house.png (request 6)                                                                                          | use     | one landmark; no ladder                                                                                                                             | yes: timber sheet 24 colours, plant sheet 18 |
| banana, jars, basket and mortar, lamp, grass, front plants                       | ChatGPT road/things.png (request 7)                                                                                         | use     | the straw heap is left out: only loose dots at this size                                                                                            | yes: same two sheets                         |
| hen (6 poses), chicks (4), egret (5)                                             | ChatGPT road/animals.png (request 6)                                                                                        | use     | true shapes, legs whole in every pose                                                                                                               | yes: 14 colours                              |
| field bank half way out: scarecrow, fence, palms, bamboo                         | ChatGPT road/middle.png (request 8)                                                                                         | use     | its house and shelter are seen from a corner, so they stay out                                                                                      | yes: 14 colours                              |
| buffalo (4 poses), washing (4), cooking fire (4)                                 | ChatGPT road/living.png (request 8)                                                                                         | use     | only what moves differs between two poses                                                                                                           | yes: 12, 14 and 14 colours                   |
| bamboo bench                                                                     | ChatGPT road/climb.png (request 8)                                                                                          | use     | its slats are seen from above, so only its flat front is kept; cart and palm log are spare                                                          | yes: 12 colours                              |
| the house's porch as a deck                                                      | cut of the pixelized house                                                                                                  | use     | the same pixels lie on the same place                                                                                                               | yes, with the house                          |
| cooking smoke (8)                                                                | Beng Mealea's fx/smoke                                                                                                      | use     | its soft edge made hard, drawn half clear                                                                                                           | yes: 5 colours                               |
| egrets on the wing (8), swallow (4)                                              | ChatGPT road/birds.png (request 9)                                                                                          | use     | Banteay Chhmar's flying birds are drawn by code, so they stay out                                                                                   | yes: 8 and 7 colours                         |
| palms, house, haystack, banana, open kitchen                                     | R1 road-mid                                                                                                                 | spare   | best sheet of the zone                                                                                                                              | no                                           |
| palm pair, spirit house, cart, jars                                              | R1 road-near                                                                                                                | part    | not the bamboo fence                                                                                                                                | no                                           |
| stilt house one fights under                                                     | R1 stilt-deck, R2 stilt-deck-r2                                                                                             | part    | r2 has the whole house; long legs are needed                                                                                                        | order                                        |
| ground                                                                           | GPT ground/road-block (rim, corners), road-top-2 (slabs), road-earth (inside, request 11), road-under (ceiling, request 12) | use     | the first inside, road-wall, was blank and nearly black: the user said no                                                                           | yes, tile set 7 `sd-road`, 31 colours        |
| old things in the earth: carved beam, jar, lamp hole, millstone, shells, pillars | GPT ground/road-earth-things (request 11)                                                                                   | use     | root knot and water spout are spare                                                                                                                 | yes: 20 colours                              |
| water wheel (10), its stand, boat; fish traps; ox cart                           | GPT road/wheel, road/dike (request 10), road/climb (request 8)                                                              | use     | one spoke is turned twelve times round the hub, so the wheel comes round without a jump; lift net and termite hill are spare                        | yes: 18 colours                              |
| sugar camp: shelter, oven (4), pots, bamboo tubes, lamp                          | GPT road/camp, road/dike (request 10)                                                                                       | use     | firewood is spare                                                                                                                                   | yes: 20 colours                              |
| stone yard: hoist (5), two stacks                                                | GPT road/quarry (request 10)                                                                                                | use     | the rope and block alone are turned; sledge, tools and rope coil are spare                                                                          | yes: 18 colours                              |
| lotus                                                                            | GPT road/dike (request 10)                                                                                                  | use     |                                                                                                                                                     | yes: 12 colours                              |
| second field bank: old tree, straw stack, small house                            | GPT road/middle-2 (request 10)                                                                                              | use     | its far blue bushes are left out: the first bank has none                                                                                           | yes: 14 colours, with the first bank         |
| fern, cane (front)                                                               | GPT road/middle-2 (request 10)                                                                                              | use     | young banana is spare                                                                                                                               | yes: 12 colours                              |
| drain: pillars, shaded wall, row of slabs as its walk                            | GPT ground/drain-1 (request 13)                                                                                             | use     | the first wall (drain-wall) was blurry and cut in the air, the first deck looked like stone and wood at once: the user said weird; drain-2 is spare | yes: 24 colours                              |
| timber deck (sluice)                                                             | GPT ground/decks                                                                                                            | use     | rosy grey turned to brown first; stone decks showed the floor's own stones                                                                          | yes, 16 colours                              |
| culvert, sluice                                                                  | R1 road-works                                                                                                               | no      | seen from above                                                                                                                                     | order                                        |
| walkways                                                                         | R1 tile-road-ledges, trunk-bridge                                                                                           | no      | seen from above, shiny                                                                                                                              | done by the timber decks                     |
| palm-trunk bridge                                                                | R2 drift-trunk-r2                                                                                                           | part    | the trunk's bark is good, too short                                                                                                                 | order                                        |
| cart, straw heap, sledge (cover)                                                 | R1 hide-road                                                                                                                | use     | rough and old                                                                                                                                       | no                                           |
| sugar pan and oven                                                               | R1 road-mid (kitchen), R2 dress-village-r2b                                                                                 | part    |                                                                                                                                                     | order with fire                              |
| front plants                                                                     | R1 road-front                                                                                                               | part    | banana, reeds, trunk; darken to teal-brown                                                                                                          | no                                           |

## 2 The Causeway

Laid out in Pixelize Scenes, scene 2. Every picture went through Pixelize.

| Picture                                                                      | Painting                                                                       | Pixelize                     |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ---------------------------- |
| sky                                                                          | GPT way/sky (request 17)                                                       | 16 colours                   |
| far view: temple in the mist, old wood, quiet lake, meadow (`way-vista`)     | ChatGPT `way/vista-*` (requests 20, 21), joined by `way_vista.py`              | 48 with the two middle trees |
| middle trees (`way-mid-tall`, `way-mid-rain`)                                | ChatGPT `way/trees-tall`                                                       | in the 48                    |
| peacock and monkey, eight poses each (`fx/way-peacock-*`, `fx/way-monkey-*`) | ChatGPT `way/peacock-poses`, `way/monkey-poses` (request 34), `way_animals.py` | 28, one sheet                |
| all of zone 2 as it stands in the game                                       | laid out by `way_scene.py`; birds and smoke are zone 1's                       | 170                          |
| water at the landing                                                         | ChatGPT `moat/water`, `moat_mirror.py`                                         | 20                           |
| middle trees                                                                 | GPT way/far-trees (15)                                                         | same sheet                   |
| ground: slabs, blocks, inside, underside                                     | GPT way/way-block, -top, -earth, -under (14)                                   | tile set 20 `sd-way`, 31     |
| gallery, gate, great tree, posts, broken wall                                | GPT way/gallery, east-gate, great-tree, posts (15)                             | one near sheet, 48           |
| raiders' camp, sledge, frame, barricade, boat                                | GPT way/raiders, front (15)                                                    | near sheet                   |
| piers and back wall under the terrace, wooden stage, logs                    | GPT way/piers, wood (16)                                                       | near sheet                   |
| peacocks, monkeys, doves                                                     | GPT way/animals (15)                                                           | own sheet, 20                |

## 3 The Moat, and the hoist

Scene "Zone 3, The Moat (design)" in Pixelize; 182 colours in all. Every picture went through Pixelize.

| Piece                                                                                                 | Painting (all ChatGPT, `chatgpt/moat/`)                           | Script           | Colours         |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------- | --------------- |
| ground tiles, Pixelize set 21 `sd-bank`                                                               | `bank-block`, `bank-top`, `bank-earth`, `bank-under` (request 18) | `moat_ground.py` | 31              |
| sky                                                                                                   | `sky` (19)                                                        | `moat_far.py`    | 14              |
| far view: shore, shady shore, temple across the water, shore                                          | `vista-shore`, `vista-shade`, `vista-temple` (22)                 | `moat_far.py`    | 48              |
| near water and its mirror                                                                             | `water` (21), mirror from the zone's own pieces                   | `moat_mirror.py` | 20              |
| bridge, leaning tree, pier, boats, ferry, raft, outer wall, hut, traps, basket, jetty                 | `bridge`, `tree`, `pier`, `boats`, `wall`, `fishers` (19)         | `moat_pieces.py` | 56 on one sheet |
| crane with a round wheel                                                                              | `crane-wheel` (23)                                                | `moat_pieces.py` | in the 56       |
| hoist floor                                                                                           | `crane` (19; its own wheel looks like a ladder and is not used)   | `moat_pieces.py` | in the 56       |
| egrets, cormorant, kingfisher, turtle, monitor lizard, ducks, lotus, reeds, lily leaves, mooring post | `life` (19)                                                       | `moat_pieces.py` | 31 on one sheet |

Cut but not placed: net, bell, loot, ferry.

In the game (`moat_scene.py` cuts and lays out the pictures above, `road_water.py` the moving water; 269 colours in all):

| Piece                                                                      | Painting (all ChatGPT, `chatgpt/moat/`)                    | Script                       | Colours         |
| -------------------------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------- | --------------- |
| egret, cormorant, duck, duckling, kingfisher, monitor lizard, 4 poses each | `egret-cormorant-poses`, `small-animal-poses` (request 35) | `moat_animals.py`            | 31 on one sheet |
| moving water: face, line, depth, shores                                    | `water` (21)                                               | `road_water.py`, look `MOAT` | 30 and 22       |
| boat at the Causeway's landing                                             | `boats` (19)                                               | `way_scene.py`               | in the 56       |

The mirror in the water is the game's own, of what stands over the line. The raiders are the game's own real sheets; the
divers are the Reed Diver of the flooded roads.

## 4 The Courts

Scene "Zone 4, The Courts (design)" in Pixelize; 202 colours in all. Every picture went through
Pixelize. The lion's ice-blue eyes and cracks and the lamp's flame are painted too small to stay: they are lights in the game.

| Piece                                                                                                                                                         | Painting (all ChatGPT, `chatgpt/court/`)                                       | Script            | Colours         |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ----------------- | --------------- |
| ground tiles, Pixelize set 22 `sd-court`                                                                                                                      | `court-block`, `court-top`, `court-earth`, `court-under` (request 24)          | `court_ground.py` | 31              |
| sky                                                                                                                                                           | `sky` (26)                                                                     | `court_far.py`    | 16              |
| far view: plain, old wood, temple, plain, old wood                                                                                                            | `vista-plain`, `vista-wood`, `vista-heart` (26)                                | `court_far.py`    | 48              |
| library, low gates, court walls, two door keepers, stages, planks, props, hanging stone, dug heap, camp, barricade, stolen lintels, fallen stones, tree, jars | `library`, `gate`, `wall`, `keepers`, `stages`, `dig`, `stones`, `plants` (25) | `court_pieces.py` | 56 on one sheet |
| back of the cellar and of the pits                                                                                                                            | `court-earth`, `court-top` (24)                                                | `court_pieces.py` | in the 56       |
| lion keeper                                                                                                                                                   | `keepers` (25)                                                                 | `court_pieces.py` | 18              |
| cats, squirrels, mynas, doves, gecko, incense, flowers, straw, ferns                                                                                          | `animals`, `plants` (25)                                                       | `court_pieces.py` | 31 on one sheet |

Cut but not placed: pedestal, bare tree, end of the wall, squirrels, gecko, flying birds.

In the game (257 colours in all, the ground 31), new since the design (all ChatGPT, request 36; made by `court_scene.py`, `court_light.py`, `court_animals.py` and
`court_hoist.py`):

| Piece                                                                     | Painting                                            | Script             | Colours           |
| ------------------------------------------------------------------------- | --------------------------------------------------- | ------------------ | ----------------- |
| cat, myna, dove, squirrel: four poses each                                | `chatgpt/court/animal-poses`                        | `court_animals.py` | 31 on one sheet   |
| cold light in the stone lion, 4 pictures                                  | `chatgpt/court/keepers`                             | `court_light.py`   | on the lion's own |
| the great wall of the hoist ride, three storeys, and its foot in the Moat | `chatgpt/hoist/wall-end`, `wall-middle`, `wall-old` | `court_hoist.py`   | 62                |
| the hoist's frame on the wall                                             | `chatgpt/hoist/frame`                               | `court_hoist.py`   | 24                |
| rope of the hoist                                                         | cut from `moat-hoist-floor`                         | `court_hoist.py`   | on its own        |

The crane of the Moat lost its painted hook: the hoist's rope hangs there now.

## 5 Under the Courts (new zone)

Scene "Zone 5, Under the Courts (design)" in Pixelize; 227 colours in all. Every picture went
through Pixelize.

| Piece                                                           | Painting (all ChatGPT, `chatgpt/hall/`)                           | Script           | Colours         |
| --------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------- | --------------- |
| ground tiles, Pixelize set 23 `sd-hall`                         | `hall-block`, `hall-top`, `hall-earth`, `hall-under` (request 27) | `hall_ground.py` | 31              |
| back wall: fall of light, deep row, root wall                   | `back-light`, `back-deep`, `back-roots` (29)                      | `hall_far.py`    | 48              |
| ceiling, ceiling with a hole, water                             | `ceiling`, `ceiling-hole` (30), `water` (28)                      | `hall_far.py`    | 30 on one sheet |
| bridge, roots, pillars, fallen stones, pump, lamp stand, raft   | `bridge`, `roots`, `drains`, `pump` (28)                          | `hall_pieces.py` | 48 on one sheet |
| the buried machine with its cables                              | `machine` (28)                                                    | `hall_pieces.py` | 26              |
| drain mouth                                                     | `drains` (28)                                                     | `hall_pieces.py` | 18              |
| bats, toad, crab, fish, mushrooms, ferns, candles, water leaves | `life`, `plants` (28)                                             | `hall_pieces.py` | 28 on one sheet |

Not used: `ceiling-hole-first` (smooth pink slabs seen from above). Cut but not placed: great root, level root, plank walk,
barrels, small drain, snake, jar, shelf mushrooms, moss, loose stones.

In the game (317 colours in all, the ground 31), new since the design (all ChatGPT, request 37; made by `hall_scene.py`,
`hall_light.py`, `hall_fall.py`, `hall_animals.py` and `road_water.py`):

| Piece                                            | Painting                                       | Script            | Colours              |
| ------------------------------------------------ | ---------------------------------------------- | ----------------- | -------------------- |
| toad, crab, fish, bat: four or five poses each   | `chatgpt/hall/animal-poses`                    | `hall_animals.py` | on one sheet         |
| blue light in the buried machine, 8 pictures     | `chatgpt/hall/machine`                         | `hall_light.py`   | on the machine's own |
| the way down from the Courts into the hall       | `chatgpt/hall/fall-left`, `fall-right`         | `hall_fall.py`    | on one sheet         |
| broken boards and stones that fall, near and far | `chatgpt/hall/fall-parts`                      | `hall_fall.py`    | on one sheet         |
| dust, 6 pictures                                 | `chatgpt/hall/fall-dust`                       | `hall_fall.py`    | on one sheet         |
| planks over the hole                             | `chatgpt/court/` planks, the Courts' own stone | `hall_fall.py`    | on their own         |
| broken stones under the old tank                 | the ceiling's own torn edge                    | `hall_scene.py`   | on the ceiling's own |

## 6 Central Platform

Scene "Zone 6, Central Platform (design)" in Pixelize; 189 colours in all, the boss apart.
Every picture went through Pixelize.

| Piece                                                                                   | Painting (all ChatGPT, `chatgpt/platform/`)                                       | Script               | Colours           |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | -------------------- | ----------------- |
| ground tiles, Pixelize set 24 `sd-plat`                                                 | `platform-block`, `platform-top`, `platform-earth`, `platform-under` (request 31) | `platform_ground.py` | 31                |
| sky                                                                                     | `sky` (33)                                                                        | `platform_far.py`    | 16                |
| far view: tree tops, holy hills                                                         | `far-trees`, `far-hills` (33)                                                     | `platform_far.py`    | 32                |
| great tower, side tower, low hall, carved terrace, slab, torn slabs                     | `tower-great`, `tower-side`, `low-hall`, `terrace`, `slabs` (32)                  | `platform_pieces.py` | 48 on one sheet   |
| monkey and eagle keepers                                                                | `chatgpt/court/keepers` (25)                                                      | `platform_pieces.py` | on the same sheet |
| ground behind the dig, paving under the towers                                          | `platform-earth`, `platform-top` (31)                                             | `platform_pieces.py` | on the same sheet |
| crown of the buried machine, two signal masts, cable                                    | `crown`, `masts` (32)                                                             | `platform_pieces.py` | 26                |
| kapok tree, basin, straw, ferns, egrets, swallows, doves, squirrel, lizard, butterflies | `plants`, `life` (32)                                                             | `platform_pieces.py` | 32 on one sheet   |

The Signal Tyrant in the scene is a guide only: `chatgpt/boss/design-d.png` brought to 96 high through Pixelize with 24 colours.
Not placed: kapok branch, second slab, both stubs, round and flat stone, both ferns.

In the game (426 colours in all with the way up, 361 without it, the ground 31), new since the design (all ChatGPT, request 38;
made by `platform_scene.py`, `platform_well.py`, `platform_light.py`, `platform_animals.py`):

| Piece                                                           | Painting (`chatgpt/platform/`)         | Script                | Colours         |
| --------------------------------------------------------------- | -------------------------------------- | --------------------- | --------------- |
| the cut ground on both sides of the old well, its far wall      | `well-left`, `well-right`, `well-lift` | `platform_well.py`    | 60 on one sheet |
| rope lift, gantry with its wheel, lamp and winch                | `well-lift`, `well-head`               | `platform_well.py`    | 30 on one sheet |
| the well's rim (two), heap with a basket                        | `well-head`                            | `platform_well.py`    | 26 on one sheet |
| egret, lizard, butterfly, dove: four poses each                 | `animal-poses`                         | `platform_animals.py` | 28 on one sheet |
| blue light in the crown (8 pictures) and the two masts (4 each) | `crown`, `masts`                       | `platform_light.py`   | on their own    |
| rope, squirrel, egrets and swallows on the wing                 | from zones 4 and 1                     |                       | on their own    |

Daylight in the well is code: flat steps of one pale colour.

## The boss, the Signal Tyrant

Pure machine, no sign of any old culture on him. 27 colours, one set for all his poses (`palettes/tyrant.hex`).
The user found his first colours, cold dark blue, wrong for the zone (2027-01-01). Now: warm dark iron, sandstone plates, blue
lamps. The paintings are toned first (`toned` in `tyrant_poses.py`), then each goes through Pixelize with the new set; the
colours of the paintings are in `palettes/tyrant-painted.hex`.

| Piece                                                        | Painting (all ChatGPT, `chatgpt/boss/`) | Script                               | Colours                       |
| ------------------------------------------------------------ | --------------------------------------- | ------------------------------------ | ----------------------------- |
| the boss, all poses, one sheet                               | `tyrant-1` to `tyrant-14`               | `tyrant_poses.py`, `tyrant_sheet.py` | 27                            |
| his shot, its burst, his floor wave, the knot of his threads | `tyrant-fx`                             | `tyrant_sheet.py`                    | 13 to 18 each                 |
| the big slab, tipped left and right, two pictures each       | `chatgpt/platform/slabs`                | `platform_slab.py`                   | 36, its own                   |
| the lamps of the crown, masts and pipe when he is beaten     | the pieces themselves                   | `platform_dark.py`                   | 3, the pieces' own dark metal |

Light is code: columns from the sky, threads, rings on the floor, glow of his eye, water of light in the dig.
The lamp pictures are only the lamp pixels of pieces that went through Pixelize, set in the metal's own colours by script.

## Raiders

First the game's own real sheets. New: the Pry Bar man (R2 prybar-r2b: good) and the Poler (R1 poler: good) have one
pose each. They need whole strips from ChatGPT, or stay out.
