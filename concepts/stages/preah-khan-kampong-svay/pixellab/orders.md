# What PixelLab painted, and with which words

Each part names what was ordered, the tool, the seed and the job, then what helped and what did not. `scripts/pk_pixellab_<thing>.py` packs the frames in the folders
beside this file. Some first stills are named here and not kept, as no script reads them: `mound/heap-raw`, `feather/upright`, `feather/slanted`, `feather/small-64`,
`devil/still-raw`, `devil-slender/still-raw`, `devil-skirt/skirt-raw` and `stone/key-*`. The words and the seed make them again. Any other name whose picture is not in the
folder was a step on the way to one that is. "Not used" with a job number is a
warning: that way leads there.

## The heap of earth, and the feather all feathers begin with

- `mound/heap-raw.png`: `create_image_pro_from_style`, 64 px, candidate 10 of 16; style pictures `road-earth-own` and the foot of the termite hill in `road-mound-cart-own`. "A low wide heap of dry red-brown earth pushed up from below by something that crawls under the ground, like a mole hill. Flat side view ..." Job 5e792593. Cut at row 51: the round dark rim below it belongs to a view from above, and there is ground of the style picture under it.
- `mound/crawl-0..7.png`: `animate_image_pixminimax`, 8 frames, first and last frame the cut heap. "Something crawls under the heap ... slabs on top lift and settle one after another in a wave ..." Job eda69890.
- `feather/upright.png`, `slanted.png`: `create_image_pro`, 84 px, candidates 7 and 6 of 9, style Krut's own wing, reference the feather a script had drawn. Job eff345fa.
- `feather/small-64.png`: `create_image_pro_from_style`, 32 px, all 64 candidates in 16 columns, style the lower part of the upright feather. Job 3b0a0285.

## Dust devils through their whole life, the heap thrown open, a fall on the lake's bed

Packed by `pk_pixellab_devil.py` and `pk_pixellab_earth.py`. Moving pictures are `animate_image_pixminimax`,
view `side`, direction `south`, 1 generation each. What helped:

- the still first. A devil of smooth bands comes back as cloth from every order; one painted as dust stays dust in every order made from it,
- 8 pictures for a turn: an order of 12 closed the top to a flat lid,
- "exactly ONE full turn in the whole clip ... each band taking the place of the band above it", first and last picture the same,
- each thing by itself (the dust, the heap, one clod), laid over one another by the script: in one order they grow into each other,
- the going of a devil is not one order. "It dies" gave a thin spring with both seeds; "the wind stops and it falls down" gave four good pictures, and
  the dust it falls into is the cloud of the fall on the bed.

The devils:

- `devil/still-raw.png`: `create_image_pro`, 80 x 128, seed 31, the painted devil of `baray-parts-1-own` as reference (10 generations). "... made of fine dry DUST, not of ribbon,
  cloth or paper: every band is a stream of many short torn strokes and grains of sand, its edges ragged and broken ..." Job 25442c3e.
- `devil/turn-0..7`: the still first and last, seed 3, "Every band stays made of many short torn strokes ... The top band always stays wide, slanting,
  ragged and torn. ... no flat lid, no straight horizontal edge, no loose ribbon flying off." Job 0140f281.
- `devil/rise-0..7`: from low dust to the still, seed 7: "the dust begins to whirl round one upright axis, is drawn together in the middle and winds
  up, band over band ..." Job 75bb70d7. The first picture is a low cloud, so nothing pops up.
- `devil/sink-0..3`: from the still to low dust, 4 pictures, seed 7: "The wind stops and the dust devil falls down: ... the column gets lower and wider with every
  frame, dense below and torn above ..." Job 2fe4ed71. The brim of the first one is a long loose curl; the script cuts it off.
- `devil-far/turn-0..7`: the far devil of the plain at its own 40 x 64, seed 3, the words of the near one. Job d92f32dd. `rise-0..3`: 4 pictures, seed 7, job
  7606f679; it goes as it came. At this size it is cleaner than every second pixel of the near one, which is wires.
- `devil-slender/still-raw.png`: `edit_image` in reference mode, seed 7 (10 generations), the slender one made of the dust of the broad one: "Make this slender
  column the same blown dust as the reference ... It must not look like a smooth ribbon or a spring." Job ba45597a. `turn-0..7`: seed 3, job 1a5ccc87.
  `rise-*`: seed 7, job 45dd63b0; it goes down through three of these.
- `devil-skirt/skirt-raw.png`: `create_image_pro_from_style`, 84 px, seed 5, candidate 0 of 9, style the devil's own bands and a piece of the lake's bed: low
  torn strokes of dust dragged along the ground (15 generations). Job 6b2dd974. `sweep-0..7`: a loop, seed 7. Job 69109059.

The fall on the lake's bed, and what every one of these ends in:

- `bed-fall/up-0..4`: from low dust (candidate 12 of a sheet of the dust's helper, a37b1ede) to a wide torn cloud (a step of one of the bursts, turned over),
  seed 2: "the low dust jumps up a little and drives out low to both sides, fast at first, then slower ... No round balls, no puffs, no tongues, no
  spikes, no splash." Job 70606037.
- `bed-fall/down-2..12`: that cloud settles, seed 7: "... it gets flatter, holes open in it, it tears into flat strokes that lie on the ground ... The highest dust
  sinks first. Nothing hangs in the air." Job ddc29575. Its last pictures are the last wisps of the devils and of the heap as well.

The heap thrown open:

- `mound-burst/heap-1..12`: the first picture of `mound/crawl` breaks, seed 3: "first it cracks wide in the middle and its crown falls in ... Then both halves slump and
  crumble outward: clods slide and roll down their slopes ... the right half falls apart sooner than the left one." Job 7fc55a3a. `heap-14`: its end, seed 3,
  job 41ed5f71.
- `mound-burst/clod-0..7`, `lump-0..7`: one clod each (candidates 62 and 57 of the sheet of 64 lumps that the thrown stone did not need, 274909a6), a
  full turn end over end, seed 5: "It is as thick as it is wide ... The sun stands still high above: every face is pale while it is on top and dark once
  it is below." Jobs c7252b0d, de0866fa. `crumbs`, `lumps`: the last two pictures of a burst (job a3dccc56), of which
  only four small crumbs are cut out.
- `mound-burst/plume-0..8`: the dust between the halves is that of the wall's burst in "Dry dust without a ruled foot" below (`lick`, `rise-2`, `rise-4`,
  `sinks-2`, `sinks-3`, `thins-0..3`), turned over and in the colours of the stream. Its later pictures hang in the air as planks, so the end is `bed-fall`'s.
  The clods fly on arcs that the script reckons.
- `mound-burst/clod-breaks-1..4`, `lump-breaks-1..4`: the two large clods crumble where they came down. One clod to an order, on a canvas of 40 x 24; first picture the clod as it lands, last three of the small crumbs laid
  side by side, 4 frames, seed 3: "A crack runs down through its middle, its two halves tip apart, outward, and slump; they break into small angular bits
  that slide down onto the ground ... Everything only falls, down and a little outward. Nothing jumps up, nothing hangs in the air." Jobs a6bf0352,
  7f1633aa. The last lump of the heap ends in the clod's last two pictures. The clods come down by the tenth and eleventh picture, so that there is time for it.
  Not used: all of them in one order (e4f101fe, a3598799: the bits jump up; 5fd6bf08: they shrink in the air), 8 frames (877206d4, 81d3a1d0: bits hang).

Not used: the turns 9f82d5fa (12 pictures: a lid), 4ac71a11 and c915c894 (out of smooth bands: cloth), 7ba5aeae (its rim closes to a lid), e895d10c (smoother
than the one we took), 18b1d3c6 (far, its top a slab), f3644ef4 (slender, no better); the goings f2910935, 59802187, d5373b57 (a spring) and f18add08 (a piece of the
brim stays in the sky by itself); 5901c413 (dark pieces hang over the settling cloud), f6c33d13 (no better); 4496a54b (the halves of the heap stand up like two
teeth); 7243ced7, b374f8db (clods that turn into triangles), c6ae7172 (a flake that turns into a line); 07b08578 (`create_image_pro_from_style`, a sheet of clods and
flakes, 10 generations: outlined like signs).

## Krut's feathers

All start from `feather/upright.png` above. `animate_image_pixminimax` makes the motion, but leaves a bumpy outline; `edit_image` (text mode, up to 9 frames of 80 px in one call, 10 generations) then draws all frames clean, alike and at the same slant. `correct_pixelart` changed next to nothing.

- `feather/turn-0..90.png`, every 15 degrees: turned by `animate_image_pixminimax`, 20 frames, seed 2, first frame the upright feather, last the same turned by a quarter. "The feather turns slowly and evenly clockwise about its own middle, like the hand of a clock ... stiff and turns in one piece ..." Job 43afb378. Cleaned: "The same stiff feather, turned step by step. Redraw each picture as clean, crisp pixel art: a smooth, even, one pixel thin dark outline without bumps, teeth or loose pixels ... Keep each feather's exact slant, length, place and colours, and keep the light on its upper left side." Job 21ad6b53.
- `feather/quiver-0..4.png` (strong right, strong left, weak right, weak left, still): seeds 11 to 13, jobs 3f420c10, 37ed03d0, 2dd7eaa8; cleaned in job a06de191.
- `feather/rock-0..15.png`, one swing there and back: 16 frames, seed 7. "The feather rocks widely like a falling feather ... both its light ends blown up into a deep curve like a bowl ... Big, soft, slow swings of 40 degrees each way." Job b0fd47f6. Cleaned: frames 1 to 9 job c76533cb, the rest job c34c81de with two finished frames beside them and "one single small notch, in the upper edge" (without that a second notch came).
- `feather/lies-0..3.png`, the glint: 4 frames, seed 3. "Everything keeps still. Only a small soft patch of paler gold ... slides slowly along the upper edge inside the golden tip ..." Job c75052e7.
- The small ones are 24 long and 7 broad, without black and without a glow: larger ones lie on the hero's face and are louder than the feathers that hurt.
  `feather/plume-0..16.png`, by slant from tip down to tip up: `create_image_pro`, 32 px, seed 101, 64 candidates, of which 13, 40, 26, 30, 5, 57, 2, 58, 25, 9, 3, 49,
  42, 63, 27, 20 and 32 are used; style `turn-45` (outline, detail, shading), reference `lies-0`, eight colours without black and without pale gold. "One very small, slender
  body feather of a red bird, floating in the air, seen flat from the side. It is exactly 24 pixels long and only 7 pixels wide at its broadest ... In every
  picture the same feather hangs at another slant: lying level, tilted a little, half up, steep, tip to the left or to the right, tip up or tip down ... only the
  last quarter a flat dull gold tip with a clear edge where the red begins, no fade between them, no glow, nothing white or pale ... It is a feather, not a flame,
  not a leaf ..." Job e0f1fda8. All 64 are one feather, so its rocking needs no animation, only the choice by slant.
- `feather/plume-lies-0..6.png`: candidate 57 and how it goes, the first six of 8 frames, seed 4. "The little feather lies still on the ground and fades away from its
  quill to its golden tip. It stays in its place and keeps its thickness ... No smoke, no fire, no sparks, no glow, nothing flies up, nothing new appears." Job decfb5fa.
  Seed 1 (7d6cb728) not used: half gone it looked like a small fish.

Packed by `scripts/pk_pixellab_feather.py` and `scripts/pk_pixellab_plumes.py`.

## The thrown stone and what it breaks into, shards of a clay jar, Krut's chest

Packed by `pk_pixellab_stone.py`, `pk_pixellab_chest.py` and `pk_pixellab_shards.py` (which `pk_goods_pieces.py` lays on its strip). Moving pictures are
`animate_image_pixminimax`, view `side`, 1 generation each. What helped:

- To make a body turn with the light standing still, say how it turns and what the light does: "tumbles end over end towards the viewer ... The sun
  stands still high above: every face is pale while it is on top and dark once it is below". "Turns clockwise" turned the flat picture and
  its light with it (80936284, b6fd3d77, 3e958e10, not used).
- A burst out of one picture and words was the same left and right, with dust like fir trees (2bebdfe9, 00ee0018, f5d32963, a9315f94, not used). So
  its moments were laid first out of painted pieces (`stone/key-*`, not kept; cut and moved, nothing drawn), and it only had to go from one to the next.
- Dust and stones in two orders: together, the dust became a crust on the stones.

- `stone/turn-0..7`: the still is `create_image_pro_from_style`, 32 px, seed 11, candidate 35 of 64, style the stone in the raider's hands (his own sheet, cut
  out) and a pale stone of the road, in the thirteen colours of his stone. Job adf740ec. The turn: 8 frames, first and last that still, seed 5, words as above.
  Job 9cf13f70. `turn-3`, `-4` and `-7` are of it.
  The others are chosen from more orders, so that each of the eight is one solid stone with a bright broken face, a sixth of it or more: the still has a deep cleft
  and looks like a bun in the raider's hands, and a dark picture is no warning before the brown wall of the galleries. `turn-0` is the first picture on the way with seed 8
  (a8551a29), `turn-1` the third and `turn-2` the last on the way with seed 3 (81db5636), `turn-5` the sixth of the turn from candidate 41 (7963f3df), `turn-6` the seventh of
  the whole turn from `turn-7` (f899f975). The way goes from `turn-7` to `turn-2`, 4 frames: "The boulder tumbles end over end towards the viewer, one steady part of a turn, in place. The faces on top
  roll forward and down, new flat broken faces come up from behind. It is one single solid stone: only a thin short scratch, no cleft, no gap, no
  split into halves. The sun stands still high above ..." Job 81db5636. Its second picture is darker than all others and round like a potato.
  Not used: the same way with seed 5 (104da2d0), other ways (1bf7880b, 33a2d49d), and
  whole turns from `turn-7` (but for one picture of f899f975, a block; a6aeeaf0: large black undersides; 9b73772f: one picture all pale, like a loaf), `turn-5` (975f5f00) and
  `turn-6` (275ff922).
- The pieces in `key-peak`, `-lies`, `-chips`: `create_image_pro_from_style`, 64 px, seed 41: "broken pieces of field stone", wedges, slabs, splinters. Job
  1f8fea6b. The small chips are from two orders of a whole burst (8e41273e, 8d2732c4).
- `stone/up-1..4`: boulder (the first still, with its cleft) to `key-peak`, 4 frames, seed 3: "The boulder on the ground is smashed: it splits along its crack, falls apart into angular pieces, and
  they shoot up and outward, fast at first, each turning, until they hang in the air in a wide uneven fan. Only stones ... No dust, no smoke, no lines, no
  flash." Job 66395668.
- `stone/down-1..4`: `key-peak` to `key-lies`, seed 3: "... fall out of the air in arcs, outward and down, faster and faster, each turning over as it falls. They strike
  the ground one after another, the low ones first, hop a little and lie still." Job 132f210f. Seed 11 (a948fd82) not used.
- `stone/crumble-2..4`: `key-lies` to `key-chips`, seed 3: "... crumble where they lie, one after another ... until only a few small chips are left". Job 53f8204b;
  its first picture, all cracks, is left out, the pieces lie still instead. Seed 6 (ca99e46b) not used.
- `stone/dust-0..8`: `key-dust` is the dust of the burst 8d2732c4, cut free of its stones; 8 frames, seed 2: "Thin dry dust on the ground runs out further to the left
  and to the right, slower and slower. It tears into separate ragged strips and wisps ... It stays low on the ground and does not billow, no round clouds."
  Job f9d6d95a. Dust ordered by itself (db36938d, 80 x 40, seed 51) was too even, not used.
- `stone/roll-0..7`: one small piece of 1f8fea6b, 8 frames, first and last the same, seed 5, words as for the boulder. Job f71eb487. Lumps of 16 px (0867cdec) and
  their turns (c001e1b9, 55fba95b, 3c009924) not used.
- In the game the burst goes off behind the fighters (`behind` of `pkShards` and `pkShardsBrown`): its pieces fly as high as a head, and before the
  hero the largest one would cross his chest and face.
- `chest/*`: `create_image_pro`, 32 px, seed 61, candidate 21 of 64, style the court's own door and lotus, reference a chest a script had drawn ("the size, the build and
  the straight front view; paint its wood, gold and lotus better"), fifteen colours. Job e95c202b. It opens: 8 frames, seed 7: "The chest stays where it
  stands, its box never moves. Only the lid opens: it jumps up a little, then swings up and back on its hinges behind the box ..." Job 1ef28f46, pictures
  0, 2, 3 and 5. Seed 3 (6ae7c94a) not used.
- `shards/*`: `create_image_pro`, 16 px, seed 71, candidates 49 (rim), 43 (side) and 20 (small) of 64, reference the painted jar, eight colours. Job 274909a6. Their
  poses are from two turns each, seed 5 end over end (1819f6f7, 95ea3eba, ce58ea97) and seed 8 round their upright axis (801552a8, 6781cd75,
  7399d18a): those seen on edge are nearly all outline and were left out. 0 and 4 of each lie flat, as the game lets a shard rest in those.
- Pieces of a wooden crate (40577e52, 16 px, seed 72): flat, not used; those of `pk_goods_pieces.py` fit the crate.

## The elephant's jet, the light of three oil cups, the small wings

Packed by `pk_pixellab_spray.py`, `pk_pixellab_light.py` and `pk_pixellab_birds.py`. What helped:

- Water between a first and a last picture became a zigzag sack with rings (fede5217, 7523609e, a1a7692c, b5fab96c, not used). So its great moments
  were painted one by one with `inpaint_image` (10 generations), which keeps the good part and paints the rest, and `animate_image_pixminimax` only goes from one to the next
  (1 generation). "Never a ring, never an ellipse" keeps a pool seen from the side flat.
- A bird of 15 pixels: `create_image_pro_from_style` at 32 px gives 64 of them for 10 generations, all one bird, so its poses need no animation.

- `spray/*`, canvas 128 x 184. The jet at its fullest: `create_image_pro`, 112 x 162, seed 11, candidate 3, style the game's own splash in the lake's tones.
  "Only water, nothing else: the jet an elephant blows out of its lifted trunk, at its fullest, frozen in one moment. Flat side view ... tight solid
  stream 6 px thick ... climbs steeply ... bends over ... tears: ragged sheets and strings of water with holes in them, then torn rags, then single
  drops of many sizes ... No round balls, no outline, no elephant, no trunk, no ground ..." Job 3b6a5faf. What falls and splashes under it: inpainted, seed 3, job 4779e708.
  The torn sheet with its long strings: seed 5, job 952549e9. The last drops and the high splash
  (`splash`): seed 5, job 3636f4ad; its small one: job e84c24fe. `rise-1..5`: 8 frames, seed 4, job e82b03d5. `blows-1..3`: 4 frames, seed 1, job f298bd54.
  `sinks-1..4`: 4 frames, seed 6, job 74fa4ee7. Not used: 5976abb5, 0309582a, 2cd2c86b, 8380f583, d8e20360, 96646eec, 02728216.
- `light/shimmer-0..3`: first and last picture the strokes under the lamp of ChatGPT's `gal-last-tower` with their dark water, 36 x 24, 4 frames, seed 3. "Light of
  three small lamps lies on dark still water and shimmers gently ... each flat stroke of light gets a little longer or shorter, slides one or two pixels
  to the left or right, breaks in two and joins again, each row in its own time. The light never goes out and never gets dimmer as a whole ..." Job 986e5121.
  Without the last sentence it went out half way (23720792, e0f674a5). Strokes ordered by words alone lay like a grid (f16228c1) or like two men (876757b8). Not used: 8454862e, calmer.
- The way down of the jet, so that its water never jumps up as it lets go and does not stand at the end like blades of grass. A moment is painted with
  `inpaint_image` over its neighbour, and `animate_image_pixminimax` goes from one to the next:
  - `lands` (over `falls-1`, everything under row 106; seed 3, job b325b7cc): "The lower half of a falling curtain of water ... the wet strings above go on
    straight down, get thinner, tear, and break into short torn rags and then single falling drops of many sizes ... all the way down to the pool ... three
    ragged little splashes stand side by side and join ..." Of it the game shows only the splash.
  - `lets-go`: `blows-3` to `lands`, 4 frames, the first, seed 1, job 9753f7db. "The jet of water is cut off at its left end ... lets go, tears into drops and
    follows the rest over the top of the arc ... Water only moves forward along the arc and downward, never up." Its own splash was cut by the picture's edge.
  - `drops` (over `falls-3`; seed 3, job 9f3e1fb9): "The very last drops of a jet of water ... about twenty single falling drops of many sizes, 1 to 5 px, no
    two alike, each a little longer than wide ... two small torn rags ... Below them the crown of the splash is closed ..."
  - `comes-down-1..2`: `lands` to `drops`, 8 frames, the first two, seed 2, job 62008ab8. The later ones sank as one block and stood on the pool as blades.
  - `torn` (over the second of 4 frames of the same way, job 5e9b3ce1; seed 5, job 8d5f7e79): "The tail of a jet of water ... It has just been torn across: a loose
    falling cluster of about fifteen ragged shreds and flakes of water, 3 to 14 px, crooked, forked, with holes, like bits of a torn wet net, no two alike ...
    No teardrop shapes, no long upright strings, nothing standing on the splash ..." Asked for "rags, heavy and rounded at the lower end", it drew cartoon
    teardrops (9a99a432, not used).
  - `leaps`: `drops` to `splash`, 4 frames, the first, seed 1, job dab4ebf1; its crown stands under `torn`. Not used: 513dbebe, 11fefbfb.
- `birds/wings-*`: **24 px**, seed 21, candidates 7 (up), 27 (level), 13 (down) of 64, style the wall's own tree sparrow sitting and picking, its colours as the palette. "One small
  brown tree sparrow on the wing, 13 px long from beak to tail and never longer, the same bird in every picture ..." Job d8e96f9c. On a canvas of 32 px
  the same bird came out 17 px long (f6c154ee, 78fedcfc, not used), as large beside the hero as a dove: the canvas sets the size, more than the words do.
  `birds/sits`, `looks`, `picks`: 24 px, seed 41, candidates 34, 28 and 38 of 64, the same style and one of the new wings. Job 4a05d934. None of them turned
  round, so the one that looks behind it is `looks` mirrored whole.
  The three on the trestle of the Laterite Road are the same birds (`road/sparrows-0..3`; on the wing they are the landing's).
- `birds/butterfly-*`: **16 px**, 9 x 8 each, with its dark body between both wings. At 12 x 11 it was as large as the hero's head, and half shut it looked like a leaf
  (bb7c9146, not used):
  - `wings-wide`: seed 53, candidate 1 of 64, style two of the first order at this size (66e3a339, seed 51, candidates 35 and 19). "The very same tiny yellow
    butterfly, now with its wings spread wide open ... In the middle a slender dark slate body, one pixel thick ... the air shows as a deep notch down to the
    head ... not a heart, not a bow, not a cat's head ..." Job 42e60790. It came 10 wide; the script cuts it at 9, by the outer edge of the far wing.
  - `wings-half`: `create_image_pro`, seed 56, candidate 18 of 64, the open and the shut one as references. "... Left of the body the near wing, four pixels broad,
    clean bright yellow ... Right of the body the far wing, only three pixels broad, a darker orange yellow ..." Job 34294038.
  - `wings-shut`: seed 55, candidate 2 of 64: "... wings almost shut and upright ... the near wing three pixels broad, the body beside it, and a strip of the far
    wing ... behind the body ..." Job fb4f60ca.
  - What helped: style pictures that are already the right size. A number of pixels in the words did not: `edit_image` told "exactly 9 pixels wide" gave 12
    (95474f02). Two pale specks on open wings make a face with ears of it. Not used: d35063b2, 84405ece, d003c6fc.

## Dry dust: what a raider throws up, what a broken stone drives over the floor, what a gust drives

Packed by `pk_pixellab_dust.py` into `dust-burst`, `dust-burst-wall`, `dust-burst-stone`, `dust-ring`, `gust-bank`, `gust-tail` and `gust-brown`. Of these
pictures `bank-*` and the ring's first four are in use; the bursts, the ring's end and the tail come from the next two parts, which began with these. What helped:

- "Like sand that smokes off the crest of a dune", "torn", "as much air as dust" and "no round balls, no puffy cloud, no mushroom" give dry dust. "Strokes that lean to the
  right" gives heaps of hay (c4923c79, not used), "curl" gives a wave of water, "sheets" and "tongue" alone a cloth.
- Style picture: our own painted dust. Palette: six browns. Afterwards each of the six is swapped for one of the ground's (`HAY`, `WALL`, `DUSK`, `HALL`, `COPING`).
- Dust between two pictures (`animate_image_pixminimax`, 1 generation for 4 or 8 frames) stays torn only if the words say so: "It stays ragged and torn the whole time, made of the
  same small torn strokes". "Swells up into a puff" gives popcorn (6224cc0a, not used). A loop has the same first and last picture; the last one is left out.
- Small dust before dark stones looks like planks, thatch or roots when it is pale: tones only a shade off the stones make it dust.

Stills, all `create_image_pro`, 84 x 84 if not told otherwise:

- The low cloud: seed 41, job 7d40e601. "A light cloud of dry dust that has just been knocked up off the top edge of a wall and is being torn apart by the air, like sand that smokes
  off the crest of a dune, but blown to both sides ... Low down it is broad and ragged; above, it thins out upward into torn horizontal layers and flakes with holes and gaps
  of air between them ... Its lower edge is ragged and uneven, not a line ... No round balls, no puffy smoke, no mushroom, no splash of liquid, no horns, no spikes ..."
- The highest moment (candidate 0 on the wall, 4 on the road): seed 51, job 80c5622b. "... at its highest moment. It shoots up in the middle and is torn apart by the air ... Two torn
  plumes stand up out of a ragged low foot ... between them there is a wide gap of air ..."
- The small one of the galleries (candidate 0): seed 41, job 738e8feb, the low cloud's words with "off the rim of a stone jar", "only about 46 pixels wide and 22 pixels high" and "torn
  slanting strokes".
- The last wisps, cut apart and set anew: `create_image_pro_from_style`, seed 21, job c3d4142d. "Four or five thin torn sheets of dust, one behind the other, like rags in the wind ..."
- The licks a burst and the ring begin with: 128 x 128, seed 61, job 4d702378. "Three moments of one event, one below the other ... thin dry dust runs out over the floor to both sides ..."
- The gusts, 300 x 224: the bank seed 81, job 52f4074c, second row ("Five separate low gusts of fine dry sand seen flat from the side ... a low torn head made of many short ragged
  strokes and thin sheets of sand, one lying over the other, with clear gaps between them ... no solid body, no smooth hill, no wave, no cloth ..."); the tail and the streaks
  seed 52, job 20f05f05 ("Six separate pictures one below the other ... only thin torn streaks of sand close to the ground ...").

Between them, canvas 96 x 96 for the bursts:

- `lick`: a step of job 4b486759, seed 2. Wall: `rise-*` seed 2, job 600957a1; `sinks-*` seed 2, job 004677a8; `thins-*` 8 frames, seed 2, job 8001f68e. Road: `cloud-*` seed 2, job
  0bfff2d0; `cloud-sinks-*` seed 2, job 3bf72e58; `cloud-thins-*` 8 frames, seed 2, job b8f1c17e. "The tall ragged plume of dry dust sinks back and spreads out low to both sides ... its top is
  blown off to the right in thin streaks ..."; "A light wind carries the low dry dust away: from frame to frame there is less of it. Its strokes slide slowly to the left and to the
  right, get shorter and thinner one after another and vanish, the dark ones first ..."
- Galleries: `puff-0..2` seed 2, job 1818590a; `puff-3..8` 8 frames, seed 2, job a3728bb3, the same words. Not used: 37-pixel mounds (a37b1ede and its fae1085e, 7908144f, 035558d0,
  1a578a4c: a hat of straw that flies up before his face), two tongues (13deda95, abb4957e, 63235beb: roots).
- `ring-*`, 128 x 32, 8 frames, seed 1, job 80e6e7e3. "Thin dry dust runs out over the floor to both sides from the middle: the left lick slides fast to the left, the right lick
  slides fast to the right, each stretches into a low torn tongue made of short ragged strokes, never higher than now. The middle becomes empty ..."
- `bank-*`, 256 wide, 8 frames, loop, seed 3, job 4854037e. "Fine sand blows low over flat ground. The torn head at the left stays where it is and keeps its height. Over its back the pale
  ragged strokes slide to the right at an even pace ... they fray, tear into flat bits, thin out and vanish at the far right, while new thin strokes come out over the head at the
  left ... Smooth endless loop." `tail-*` seed 8, job c021534c; `streaks-*` seed 3, job c3a8ac53, nearly the same words.

## Dry dust without a ruled foot, and the stones' own dust

Packed by `pk_pixellab_dust.py` (the three bursts, the ring's end) and `pk_pixellab_stone_dust.py` (`stone-burst`, `stone-spill`, `wall/fall-dust`, `pkStepPuff`). What helped:

- **Compose, then have it mended.** Whole painted pieces were laid together with their hard cuts, and `edit_image` (10 generations for four frames up to 128 px) made one torn
  picture of each: "Keep the same small torn strokes, the same six brown tones, the same places and size ... The lower edge is uneven ... no straight base line". A new still never
  gave a foot without a line; this did at once.
- Ends out of small torn flakes work; ends out of loose grains make a net of wire on the way there (d358a279, not used).
- Smooth flakes turn into rings and balls as they thin (6b254b1d, 859fdff7, 2f0fab47, not used). Torn ones do not.
- Say what does not come: "a stone strikes the floor", "a foot comes down" painted a stone and a foot (af57c5f6, ed7eef42, not used). "Only dust moves here, nothing else comes into the
  picture: no object" did not.
- Two tufts that lean away from each other look like a bird's wings before a sky.
- The raider leaps in front of his dust (`DUST_TELL`, `plane: 'behind'`): the best burst hides his leap while it lies over him.

Stills:

- Four keys of the bursts, `edit_image`, 96 x 96, seed 111, job 64dae5d6: `burst-1` (rising), `wall-3`, `road-3` (highest moments), and the low dust all `thins-*` begin with.
- Four low tufts, `edit_image`, 128 x 96, seed 112, job 84e05fd2: the gallery's, the stone's, the step's and the ring's end. "Finish them as whole small torn tufts of dust: replace every
  hard cut vertical edge by a ragged, thinning end with loose flakes and holes ... The strokes fan out to both sides away from the middle at different slants, none of them long,
  straight or level ... No round balls, no smooth outlines, no doughnuts, no planks ..."
- Dust that pours out of cracks, `create_image_pro`, 112 x 88, seed 103, job 2cf218a5, candidates 1 and 2, its four streams set at their own heights.
- Little used: `create_image_pro_from_style`, 64 px, seed 101, job 2ab147f4 (torn heads of the streams); `create_image_pro`, 96 x 96, seed 102, job 010d979b (tongues of a foot).

Between them, all `animate_image_pixminimax`, 1 generation each, view side, direction south:

- Wall: rises seed 5, job 6a72d07c (`wall-2`); sinks seed 2, job e12a2f53 (`wall-4`; what stayed in the sky is cut off, `LEFT_BEHIND`). Road: rises seed 5, job 579cc6b7 (`road-2`); sinks
  seed 2, job f02be07b (`road-4..6`). Both thin out by `thins-*`, 8 frames, seed 2, job 6c71b3e8: "holes open in it, it falls apart into small ragged flakes that sink down slowly, each at its
  own pace, get smaller and vanish ... No flat slab, no long straight lines, nothing rises."
- Galleries: `burst-low` seed 2, job f9570351, then `thins-*`. Not used: its own two tufts, c6e9d84a.
- `strike-*`: up seed 5, job d73b4e95; down 8 frames, seed 2, job e5a01995. `step-*`: out seed 5, job adac853f; away 8 frames, seed 2, job c916ba21. `ring-4..8`: seed 2, jobs 06cd56cf (it tears)
  and 4f9f3e9c (it goes). `pours-*`: seed 2, jobs e85695a6 (4 frames) and d7d9593d (8 frames).

## Dry dust that falls: no slanted strips, no mirrored fans

The torn strokes of the part before this thin out into slanted strips that hang in the air. So these were painted anew: the ends of the galleries' burst, of the ring, the
spill and the roof's clouds, the whole stone burst, the elephant's step, and the first two pictures of a dust devil that goes. What helped:

- **A grainy still first, then its fall.** Out of a picture made of strokes come strokes, whatever the words say. `create_image_pro` at 64 x 64 without a style picture gave dust of
  grains and uneven clumps (seed 32, job 53034be9, 10 generations for 16): "A thin torn body low in the middle with many holes in it, ragged and grainy at its top, thins out to both sides
  into loose crumbs and single grains. One side is longer and lower than the other: not symmetrical. The crumbs are uneven clumps of 2 to 5 pixels and point every way ... As much air as
  dust. No long strokes, no strips, no sticks, no straw, no leaves, no fan, no rays, no round balls ..." Three of its stills begin everything below. The same words with two of our
  bursts as style pictures gave the strips again (`create_image_pro_from_style`, seed 31, job 93521ba2, 10 generations, not used): a style picture is copied, words or no words.
- **No last picture.** With an end picture given, the way there is a fade between the two; without one the dust falls.
- Say that nothing comes after it: "No more dust comes from above". "Curtain" paints a cloth.
- "Clumps drop down" makes round balls when there are loose crumbs in the first picture (a8a720c9, not used), and good clods when its body is whole.
- A script may break a thin flake into crumbs (`pk_pixellab_crumbs.py`: whole pieces of the painting, fewer and lower each time). A thick cloud broken that way is a grid.

All `animate_image_pixminimax`, 8 frames, 1 generation each, view side, direction south if not told otherwise, no last picture:

- `heap-*` (the stone burst; the galleries' burst from its third picture on): seed 2, job e6c1832f. "The knocked-up stone dust settles. First it slides out a little to both sides ... then it
  falls apart: from the top down the body crumbles into uneven clumps and single grains, holes open and grow in it, it gets lower and thinner in every frame. The crumbs lie still on
  the floor, get smaller and vanish one after another ... Nothing rises, no round balls, no strips, no smooth hill, no smoke." The two highest would hide the fallen stone: not used.
  The same words on three other stills, not used: 9ee015e6, 42c68ab0, 813a67ef.
- `lumps-*` and `clods-*` (the roof's clouds break up): seed 2, jobs d0c410f0 and 3682d097. "... The clumps drop down past its lower edge at different speeds, get smaller and vanish one after
  another, those at the sides first. In the last frame only a few single grains fall low down ..."
- `puff-*` (the elephant's step; the right side of the ring's end): seed 3, job f550e717. "The low roll of dust, just struck out of dry mud, spreads out over the level ground and thins out.
  It rolls outward along the ground, far to the left, only a little to the right, and gets lower and wider in every frame ..." Seed 2 (1f300925) was not used.
- `slides-*` (the left side of the ring's end): from the ring's fourth picture, seed 7, job 5da5ffa5. "The left heap runs far to the left and lasts longest, the right one stops soon and falls
  apart first ..." Its right side stayed a fan, so that comes from `puff-*`. Not used: 3582d64e, be84e2d8.
- `trickle-0`, `-1` (the roof's streams break up): from the spill's fourth picture, seed 9, job 6398c1de. "No more dust comes from above. The dust breaks up at once into a loose shower of
  fine separate grains ... No cloth, no curtain, no solid body, no straight side edges ..." `trickle-3` (loose grains): seed 2, job 961b1e9e. Its frame before that stood on the floor
  like icicles, and seed 3 (54707bfe) stayed a cloth: not used.
- `tail-*`: a loop, first and last picture the same, direction west, seed 4, job 93f4b4f9. "The ragged body of sand at the left stays where it is and keeps its place; its shape changes in every
  frame, grains roll over its top, holes open and close in it. From its back grains and short torn bits let go, slide slowly to the right close to the ground, fray, thin out and
  vanish ... no closed body, no smooth wedge, no dark flat base." A few of its bits were red, white and black: `of_dust` takes them out. Not used: 7927c57e, bca7eb7a, 0548c906, 5cfe9f78.
- `devil/tear-*`, `devil-slender/tear-1` (the first pictures of a devil that goes, at its full height): seed 3, jobs 88d2d0fb and 3e2b324f. "The wind lets go. The wide pale top band of the dust
  devil falls apart into fine falling grains of dust: it tears into many short bits, they rain down round the column and are gone ... No loose ribbon, no curl left in the air, no wire,
  no flat lid, nothing rises." With a last picture given (97eee293) the top went out like a lamp.

## What a foot throws up, and what was put together from the rest

Under feet, packed by `pk_pixellab_feet.py` into `pkLeapPuff`, `pkFallPuff` and `pkHeelPuff` (`feet/`):

- Sixteen stills, `create_image_pro`, 64 x 64, the six browns as the palette, seed 61, job 5535648e (10 generations): "A very small, very low bit of dry dust just knocked up off sandy ground
  where two feet came down ... Two separate torn licks of dust lie low along the ground, one running out to the left and one running out to the right, with an empty gap of air between
  them ... about 56 pixels wide and only 9 pixels high ... Ragged and grainy at the top, many small holes, as much air as dust ... No long strokes, no strips, no sticks, no straw ... no
  round balls, no puffy cloud ..." None drew two equal licks: each has one tall bit at an outer end and a thin one. So whole bits of two stills were laid together with their tall ends to the
  middle: candidates 15 and 14 for the landing, 13, 12 and the small one of 9 for the body.
- `lands-*`: 64 x 32, `animate_image_pixminimax`, 8 frames, no last picture, view side, direction south, seed 2, job 3ee1311d. "The knocked-up dry dust runs out over the ground and settles.
  The left torn bit slides a little further to the left, the right one a little further to the right, never higher than now ... it crumbles from the top down into uneven clumps and single
  grains that sink to the ground, lie still, get smaller and vanish one after another ... Nothing rises, no round balls, no strips, no smooth hill, no smoke, no ground line."
- `falls-*`: 96 x 32, the same words and seed, job bf8bcd95.
- Not used: the body out of candidates 5 and 4, whose holes are round, ended in small caps (1d30faf2); out of 9 and 8 it got white and black specks (0fa47cc1); a heel of its own fell apart
  into lumps (b6ddd79c), so the heel is the left bit of the landing once it has sunk.
- "No ground line" did not help: every still stands on one. The script opens it where the same dust, lying as crumbs, has its gaps (`torn_foot`).

Out of the orders above:

- `shower-0..4` (`dust/`): pictures 3 to 7 of job 54707bfe (the words of `trickle-0`, seed 3), whose stream stayed a cloth: only the grains round it are used.
  They run out under the clouds of the falling roof and of the hole in the hall (`pk_pixellab_roof_dust.py`: `wall/fall-dust`, `wall/gap-puff-*`), which thin by `thins-0`, `-2`, `-3`, sink
  and crumble. A cloud that ends in grains needs a wisp before them: straight from the cloud to the grains it jumps.
- `dust-burst-stone` goes from its lick to `heap-2` without the wide fan between.
- `gust-tail` is no PixelLab picture: a thin run of grains, 5 rows high, is better on the coping than all three loops painted for it.
- The slender devil comes up into its own turn. A rise and a turn painted apart never had the same width.
