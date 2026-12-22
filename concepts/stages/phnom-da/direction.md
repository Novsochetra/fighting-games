# Phnom Da (mission 21): direction

What everyone who builds the mission follows. `plan.md` is the story, the beats and the art list;
where this file differs from it, this file wins. The look to reach is the user's own
picture: stacked terraces at many heights with ragged
hanging undersides, water and arches under the path, warm lamps on cool shade, something alive on
every screen.

## The user's rules

1. High quality, great composition, great colour, a scene that feels alive. Every pixel matters.
2. Terrain is never flat: many levels, drops, cliffs, overhangs, gaps, tunnels, bridges.
3. Tiles merge like a 3x3 block set: no visible grid, seam or repeated mark.
4. Everything is seen flat from the side. Nothing from above, in three-quarter view or in
   perspective, except the doors. Look at each painting before using it and reject a wrong view.
5. Nothing is cut off, floats, hangs from empty air, or stands half in a wall. No flat black holes:
   what is open shows a back wall, water or the far scene.
6. No ladders, and nothing that reads as one (a post with evenly spaced bars does).
7. No faces, figures, letters or signs in scenery; nothing holy is hit, stood on or hidden behind.
8. Pieces meet the ground exactly: no gap, no overlap over the road.

## Decisions

| Question             | Decision                                                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Tile kits            | the strip kit of `docs/architecture.md`: autotile edges, a world-space fill, a hanging fringe, clear rims                                  |
| Undersides of ground | the zone field `hollows: [[from, to, bottomRise]]`: ground that ends in the air, over water                                                |
| Storm                | comes from the left: rain falls down and to the right, the curtain and the light too                                                       |
| Canal                | a zone of its own, 3 screens, Tonle Sap's lake with one rope ferry                                                                         |
| Height               | every zone's 0 is screen row 184 and the camera never moves up or down, so a zone whose underside shows keeps its path between +32 and +96 |
| Rope bridge          | level at +48: the village ends at +48 and the Laterite Cut starts at +48. Planks fall behind the hero                                      |
| Scaffold             | two jumped stages, then the raiders' roped stage hauls him up: a short `lift`                                                              |
| Flood                | one engine feature (`flood` in a zone), one colour everywhere: opaque silty ochre-brown with pale pewter reflections, never blue           |
| Raiders              | Reed Diver, Pole Raider, Oar Brute, each with art of its own; the boss Yeak with art of his own                                            |

## Zones, places and grid

`offset = blocks * 16 + pad`. A screen is 24 blocks wide. Fight floors stand on rises that are
multiples of 16; 8 w treads only in stairs.

| #   | Zone              | Scene      | Kit          | Left | Width | Pad | Path between       | Leaves by                         |
| --- | ----------------- | ---------- | ------------ | ---- | ----- | --- | ------------------ | --------------------------------- |
| 1   | Drowned Fields    | `fields`   | `pd-fields`  | 300  | 1152  | 4   | 0 to +64           | walks down the levee to the stage |
| 2   | The Old Canal     | `canal`    | `pd-fields`  | 1752 | 1152  | 8   | 0 (a lake must be) | ashore                            |
| 3   | Stilt Village     | `village`  | `pd-village` | 3204 | 1152  | 12  | +16 to +80         | the rope bridge at +48            |
| 4   | The Laterite Cut  | `cut`      | `pd-cut`     | 4656 | 1152  | 0   | +48 to +96         | falls through the plank cover     |
| 5   | The Cave          | `cave`     | `pd-cave`    | 6108 | 1152  | 4   | +16 to +80         | the hoist                         |
| 6   | Brick Terraces    | `terraces` | `pd-terrace` | 7560 | 1152  | 8   | +16 to +96         | the scaffold's lift               |
| 7   | The Tower's Court | `court`    | `pd-court`   | 9012 | 384   | 12  | +32 to +48         | the tower's door                  |

World x 0 to 300 is level at rise 0.

## What each screen must have

- at least three ground heights, and one of them reached by a jump or by stairs,
- at least one hollow or overhang with its fringe over water or over a lit back wall,
- one perch, walkway or roof over the path, which raiders use too,
- **one** focal piece, bigger or brighter than all else, and a calm place beside it,
- foreground, play plane, near, middle, far and sky all readable: far things pale and flat, near
  things darker and richer, the play plane sharpest, front pieces almost silhouettes under row 186
  at a fight spot,
- one warm light, with its pool on what stands near it,
- at least three moving things of different kinds (water, weather, leaves, animals, cloth, flame),
- no bare face wider than 3 blocks without a drain, niche, root, vine, stain or hollow, and no level
  run longer than 13 blocks.

## Colour script

| Zone     | Sky and air                                            | Ground                                        | Accent                                                   | Contrast             |
| -------- | ------------------------------------------------------ | --------------------------------------------- | -------------------------------------------------------- | -------------------- |
| Fields   | pewter, pale straw break low on the left               | grey-brown clay, olive and rice green         | straw gold, marigold, one red krama                      | soft, wide, quiet    |
| Canal    | pewter turning slate as the rain front passes          | ochre water                                   | the ferry's lamp, the village's lit eaves ahead          | darkening            |
| Village  | slate blue-green rain                                  | silver-brown timber, thatch tan               | hearths and lamps under every eave: the warmest zone yet | warm on cool         |
| Cut      | slate, the storm at its worst, weak lightning          | wet rust-red and orange-ochre laterite        | the stone itself, olive moss, one candle niche           | richest colour       |
| Cave     | none: pale cold shafts through cracks                  | grey-brown rock, cream flowstone, rust stains | torches, candles, water light                            | dark but never black |
| Terraces | silver, the cloud tearing, first gold edge on the left | orange brick, grey-buff paving, moss          | frangipani white and yellow, oil lamps, one gold shaft   | opening              |
| Court    | low gold under slate-blue cloud                        | laterite in a gold-lit sandstone kerb         | everything the light touches                             | bright, long         |

## Files

Art goes in `apps/web/games/steel-and-dust/assets/backdrops/phnom-da/` (`dress/`, `decks/`, `fx/` in
it); the theme key is `phnomDa`. Data: `src/data/backdrops/phnom-da*.js`,
`src/art/painted-themes/phnom-da.js`, `src/data/missions/specs/21-phnom-da*.js`. Cutters:
`concepts/stages/phnom-da/scripts/pd_*.py` over `pd_art.py`, which holds the paintings, Pixelize,
the splitting into pieces and the grading. Scenery 32 colours, sprites, props, doors and fighters
16, tiles one palette a kit.

One game pixel is one pixel of a picture in `assets/backdrops/`. A painting is put at the size it is
seen at by `painting(name, width)`; never scale a finished picture, and keep neighbours at one
pixel size.

## Terrain sketches

The starting point for each zone's builder, who improves it in the real game. `b` is a block of 16
counted from the zone's left end, `R` a rise. Main floors stand at R 72 or lower, short tops at R 96,
loot ledges at R 112 at the most. A fight floor is 7 to 13 level blocks of real ground. "Hollow" is
the engine's `hollows`; "two-level" is a `roof` deck over a lower ground, both ways walkable.

**1 Drowned Fields.** Wide and quiet, then washed out from under. Low on the first screen, lifted on
the next two.

- Screen 1, _the first dike_: the landing at R 0 with Banteay Srei's door, a spirit house and sugar
  palms (b -19 to 3); five clay treads (b 3 to 7); wave 1 on the dike at R 48 (b 8 to 18), washed out
  under it by two hollows with rice roots hanging to the water; a bamboo watch stage 48 over it; the
  hay rick that hides a raider; a heron.
- The breach (b 19 to 22): four blocks of open water, the bed of a half-sunk ox-cart low in the middle.
- Screen 2, _the old sluice_ (focal): the road dike at R 64 (b 26 to 37, wave 2, a stranded boat);
  then the brick sluice, two-level: its stone lintel to walk over at R 64, its channel at R 0 to R 16 to
  wade under past the culvert where the fields' water falls through (b 38 to 44, loot).
- Screen 3, _the levee camp_ (focal: the raiders' fire under a tarp): down to R 32 (b 45 to 48), up
  again to the levee at R 64 (b 51 to 63, wave 3), a big culvert under it with a moored boat and a lamp;
  the drying platform over it; then the way down to the ferry's stage, whose rope goes out to the right.

**2 The Old Canal.** One lake, deck and banks at R 0 (the engine's rule). The levee comes down to the
stage in treads of 8 on the road before it. The far bank is the village's landing. The picture is the
sky turning, the rain front, the village's lights coming nearer, reflections.

**3 Stilt Village.** Every floor is a deck on posts: ground drawn hollow, a plank edge 16 deep, posts
every 4 or 5 blocks, the water, boats, fish baskets and lamplight under it.

- Screen 1, _the market_: up from the landing (b 0 to 6, R 0 to 32); the market deck at R 48 (b 7 to
  17, wave 1, the jars that hide a raider); a plank walkway 48 over it that runs onto the eaves of the
  second house.
- The gap (b 18 to 22): open water between two houses, a duck-house roof as a stepping stone at R 40, a
  moored boat with loot far below.
- Screen 2, _the long house_ (focal: its lit front with the raiders at its door): the veranda at R 64
  (b 23 to 35, wave 2), the thatch roof over it as the upper way (`roof`), the boat shed under it with
  a lantern and the buffalo swimming by.
- The flooded yard (b 36 to 42): stair down to R 32, a raft that sinks, a piglet on another.
- Screen 3, _the headman's house_: stair up to R 64 (b 47 to 59, wave 3, the hanging jar, the boat
  barricade, the granary); down to the bridge's head at R 48 (b 61 to 71), its post, lamp and ropes going
  out into the rain toward the red hill.

**4 The Laterite Cut.** Hard cut steps in wet red stone, water running down every face, everything
under-dug.

- The bridge on the road before it: level at R 48 over the flood.
- Screen 1, _the first bench_: the red bank with its candle niche at R 48 (b 0 to 4); one jump to the
  bench at R 64 (b 5 to 16, wave 1, the block stack on its sledge); a dug gallery under it with a lamp
  and a stream falling out of it into the flood; a cut shelf over it.
- The gully (b 17 to 22), two-level: the fallen trunk over at R 64, the torrent at R 8 to R 16 under it,
  a waterfall at its head.
- Screen 2, _the shear legs_ (focal: the raiders' crane with a block hanging): a knoll at R 80 (b 23 to 26) with the fallen tree's root plate, the second bench at R 64 (b 27 to 38, wave 2), a natural arch
  under it.
- Screen 3, _the pit_: the cart ramp goes **down** in treads (b 39 to 44) into the quarry yard at R 32
  (b 45 to 62, broken by a low block at R 48), cut walls on both sides up to R 112, a tall lit back wall with
  niches and three streams, a trestle deck over it; the plank cover near its end. Cornered.

**5 The Cave.** A roof of its own shape over a floor of its own shape, never two level lines.

- Screen 1, _the landing_: a heap of planks and rubble in a shaft of grey light at R 48 (b 0 to 5);
  down to R 32 (b 7 to 15, wave 1, stalagmites, torches).
- The sump (b 16 to 22), two-level: the natural arch over at R 64, the still pool under a crack of
  light below, loot.
- Screen 2, _the cell_ (focal: candles in the hand-cut cell, warm on cold): R 48 (b 23 to 35, wave 2),
  the roof high.
- The squeeze (b 36 to 42): R 32 under a roof at R 80 to 88, drips, water light running on the rock.
- Screen 3, _the great chamber_ (focal: daylight and a thin fall of water through the chimney): R 64
  (b 46 to 59, wave 3) over an underground lake with a lit canoe, a shelf at R 112; the hoist (b 61 to 67).

**6 Brick Terraces.** Old, made, broken: straight courses and straight stairs, then a collapse.

- Screen 1: the hoist's head frame at R 32 (b 0 to 6); a stair with rain water running down it (b 7 to
  10); the first terrace at R 64 (b 11 to 22, wave 1, the fallen gable) on a row of brick vaults whose
  drains pour into the flood far below; frangipani.
- The collapse (b 23 to 28), two-level: a scaffold stage over, the broken drain tunnel under.
- Screen 2, _the false door_ (focal, the first gold on it): the sunk court at R 48 (b 29 to 41, wave 2,
  the tarped loot heap), lintels over it; a wide stair up (b 42 to 46).
- Screen 3, _the gate_: the upper terrace at R 64 or R 72 (b 47 to 58, wave 3), the raiders' palisade;
  the scaffold's stages and its lift (b 61 to 69) against the last wall, the gold shaft behind it.

**7 The Tower's Court.** One screen: a causeway of laterite at R 48 on low arches with the gold water
going through under it, the sky mirrored in the water, the empty pedestal and the guardian's
beside the tower's steps, and the Yeak, waist-deep.
