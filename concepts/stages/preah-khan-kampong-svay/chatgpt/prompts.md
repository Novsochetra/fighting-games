# Preah Khan: pictures asked of ChatGPT

All scenery of this mission is cut from these paintings. There are two sets:

1. **The first pictures**, `pk-*.png` in this folder: the strips the ground kits are cut from, the elephant, the ox carts. Their words are below.
   `../build/picks.md` says what is cut from which.
2. **The paintings of the zones**, in `rework/`: scenes of one screen, and sheets of single things on magenta, each 1536 x 864, 384 x 216 game pixels. Their
   words are the letters `rework-1-look.md` to `rework-14-mound-devil-feather.md`, just as they were sent, in their order. `../build/rework/<zone>-screen.md` says
   which stone comes from which painting.

| Letter                                                                                     | What it asked for                                                                               |
| ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| `rework-1-look.md`                                                                         | the look: three whole screens (`outer-wall-a`, `outer-wall-b`, `galleries`)                     |
| `rework-2-wall-parts.md`, `rework-3-again.md`, `rework-4-rounded-stone.md`                 | the Outer Wall's middle; the third has the stone all later ones are measured by (`wall-face-2`) |
| `rework-5-wall-ends.md`                                                                    | the wall's two ends (`wall-scene-left`, `wall-things-left`, `gate-*`)                           |
| `rework-6-galleries.md`, `rework-7-galleries-stone.md`                                     | the split tower (`gal-scene` and its sheets)                                                    |
| `rework-8-galleries-rest.md`, `rework-9-galleries-sheets.md`, `rework-9-galleries-note.md` | the rest of the galleries                                                                       |
| `rework-10-four-samples.md`, `rework-10-note.md`                                           | road, lake, moat and court: one great scene of each, and sheets                                 |
| `rework-11-four-zones-rest-sent.md`                                                        | the rest of those four                                                                          |
| `rework-12-last-small-things.md`, `rework-13-palms.md`                                     | the court's door, small things, rice and egret; the tall palms                                  |
| `rework-14-mound-devil-feather.md`                                                         | a sheet of moving things; not used, PixelLab painted them (`../pixellab/orders.md`)             |

**Names.** A letter calls a picture by the name it was asked under. In `rework/` some have an ending: `-own` is the same painting at its own grid, 1 pixel of
the file is 1 of the painting (`pk_own_grid.py`), `-raw` as the painter gave it, before its squares were made clean. So `palms-tall` is `palms-tall-own`,
`small-things` is `small-things-raw`, `rice-and-egret` is `rice-and-egret-raw` and `-own`. The court's door (`door-day`) lies outside the repository, as nothing is
cut from it. The plans of places, the photographs of the game and the numbered requests that a letter names were sent along with it and are not kept.

**What makes a good letter**, learned on the way: one great thing a picture; sizes and rows in game pixels; an older painting as the measure for stone, light and
colour; "paint it, do not draw it with code"; magenta that is one exact flat colour; no thing touching another; and one look at the finished screen in the real game
before the next is asked for.

## The first pictures

Krea's block sheets have good rims and a flat, empty fill, so each ground got a picture with a real wall in it. Every one is saved as it came
and cleaned with Pixelize.

### Shared opening

```text
Pixel art ground pieces for a 2D side-scrolling game. Exact side view at eye level, completely flat, no perspective, no top faces.
```

### Shared ending

```text
One set of colours and one pixel size for all pieces: big clean square pixels. Dark thin outlines. Put these pieces far apart on a flat pure magenta background (#FF00FF).
No text, no grid lines, no characters, no shadows on the background. Landscape picture, 3:2.
```

### 1. Laterite Road (`pk-ground-road.png`)

An old raised road of rust-red laterite in dry forest, end of the dry season, Cambodia. Colours: rust-red
laterite, red-brown earth, ochre dust, straw-gold dry grass, deep dusty teal-blue shade. Calm, soft
colours, not bright, no pink, no purple, no green. Warm white-gold light from the upper right.

1. A plain wall of rough old laterite blocks, 6 blocks wide and 4 rows tall. The blocks are a little
   irregular, pitted like sponge, with rounded worn corners, packed red earth and small roots in the
   joints, some blocks cracked. Every second row is shifted by half a block. No frame, no border, no
   decoration, no plants.
2. One long flat strip for the top edge of the ground: packed red earth and gravel with short straw-gold
   dry grass on it, the grass tips hang down a little over the front edge; the left end and the right end
   are rounded.
3. One long strip that hangs under a floating ledge: the top is one flat straight line, under it broken
   laterite teeth of different lengths, dry brown roots and hanging dry vines with pointed ends.
4. A floating ledge, four times as wide as tall: dry grass on top, laterite blocks, a rounded broken
   underside with roots.
5. Three loose laterite blocks: one cracked, one with a broken corner, one small.
6. Four small ground things with flat bottoms: a tuft of tall dry grass, a pile of big brown dry leaves,
   a thorny bare bush, a small heap of laterite stones.

### 2. The Outer Wall (`pk-ground-wall.png`)

The old outer wall of a huge Khmer temple, rust-red laterite under a pale sandstone coping, late
afternoon. Colours: rust-red laterite, grey-buff sandstone, ochre sand, warm orange-gold light on the
right edges, deep dusty teal shade. Calm, soft colours, no pink, no purple, no bright green. Low
orange-gold light from the right.

1. A plain wall of big square-cut laterite blocks, 6 blocks wide and 4 rows tall, pitted like sponge with
   small round holes, worn edges, a few grey sandstone repair blocks among them, dry lichen stains. Every
   second row is shifted by half a block. No frame, no border, no decoration, no plants.
2. One long flat strip for the top edge: a rounded pale sandstone coping of long worn stones, a carved
   thin band under them, a little blown sand and a few dry grass tufts on top; the left end and the right
   end are rounded.
3. One long strip that hangs under a broken ledge: the top is one flat straight line, under it corbel
   stones, broken laterite teeth of different lengths and dry roots with pointed ends.
4. A floating corbel ledge, four times as wide as tall: sandstone coping on top, laterite blocks, corbel
   stones stepping in under it.
5. Three loose blocks: a cracked laterite block, a broken coping stone, a small heap of rubble.
6. Four small things with flat bottoms: a tuft of dry grass, a drift of blown sand, a bare thorn twig, a
   bird nest of twigs.

### 3. The Fallen Galleries (`pk-ground-gallery.png`)

The stone galleries inside an old Khmer temple, half fallen, warm light through holes in the roof.
Colours: grey-buff sandstone, ochre stains, charcoal-grey lichen, warm amber light on the right edges,
cool dusty teal-green shade. Calm, soft colours, no pink, no purple, no bright green. Warm amber light
from the upper right.

1. A plain wall of old sandstone blocks of different lengths in level rows, 6 blocks wide and 4 rows
   tall, thin dark joints, rounded worn corners, some blocks cracked, some with a small square peg hole,
   some with soft lichen. Every second row is shifted by half a block. No frame, no border, no plants.
2. One long flat strip for the top edge: worn paving slabs lying on a carved band of lotus petals, a
   little sand and dry leaves on top; the left end and the right end are rounded.
3. One long strip that hangs under a stone ceiling: the top is one flat straight line, under it a row of
   stepped corbel stones, two broken ones, and thin pale fig roots with pointed ends.
4. A run of old stone gallery roof seen exactly from its long side, five times as wide as tall: curved
   roof stones carved like tiles with a row of small lotus-bud tile ends along the front edge, a flat
   ridge on top.
5. Three loose blocks: a cracked block, a block with a carved scroll, a small heap of broken stones.
6. Four small things with flat bottoms: a fallen window baluster, a stone lotus bud finial, a dry fern, a
   pile of dry leaves.

### 4. The Garuda Court (`pk-ground-court.png`)

The central court of an old Khmer temple in a dust storm. Colours: grey-buff sandstone paving, ochre
blown sand, rust-red laterite kerb stones, copper-orange light on the right edges, deep umber-teal
shade. Calm, soft colours, not bright orange, no pink, no purple. Dull copper light from the right.

1. A plain wall under the paving: a course of big sandstone paving blocks, then rough laterite blocks, 6
   blocks wide and 4 rows tall, ochre sand packed in the joints. No frame, no border, no plants.
2. One long flat strip for the top edge: big worn sandstone paving slabs with a laterite kerb under them
   and low ridges of ochre blown sand on top; the left end and the right end are rounded.
3. A low stone step block, four times as wide as tall: a carved lotus-petal edge, a flat top with sand.
4. Three loose blocks: a cracked paving slab, a tilted slab half in sand, a small heap of stones.
5. Four small things with flat bottoms: two sand drifts, a bare dry bush, a broken stone baluster.
6. A low broken stone pillar, twice as tall as wide, with a carved base and a flat broken top.

### 5. The Dry Baray (`pk-ground-bed.png`)

The dry bed of a great old water reservoir, end of the dry season. Colours: pale grey-tan dry mud,
chalk-white cracked crust, clay-brown bands, bleached straw, deep dusty teal shade in the cracks. Calm,
soft colours, no pink, no purple, no bright green. Low amber light from the right.

1. A cut through the dry lake bed, 6 times as wide as a brick and 4 layers tall, no bricks: layers of dry
   mud and clay with deep cracks that run down from the top, a band of old shells, a band of small
   stones, thin dead roots. It can repeat to the left and to the right.
2. One long flat strip for the top edge: thick plates of cracked mud with curled edges, dark cracks
   between them, short dead reed stubs and bleached grass; the left end and the right end are rounded.
3. A low hump of cracked mud, four times as wide as tall, with dry reeds on top.
4. Three loose mud plates with curled edges.
5. Six small things with flat bottoms: dead reeds, three dry lotus seed heads on stalks, a mussel shell
   heap, a cracked clay pot half in the mud, an old broken paddle standing in the mud, a small thorn bush.
6. A strip of the last shallow pool: still green-brown water with a wet mud edge at both ends, a few lily
   pads.

### 6. The war elephant (`pk-elephant.png`)

One big old bull Asian elephant, exact side view, facing and walking to the right, drawn four times in a
2 x 2 grid: the four poses of a slow heavy walk. He wears a faded dark red saddle cloth, two thick rope
girths, a brass bell at his neck and a strong timber cradle on his back; the top of the cradle is one
flat straight level line for a deck. The deck itself is a separate piece.

He came as asked: four poses, the cradle's top one level line. Deck, dust and fighters are the game's.

### 7. The raiders' war cart (`pk-ox-cart.png`)

A heavy ox-cart with a tall timber frame and a flat plank deck as high as the elephant's cradle, two white
humped oxen at a fast trot, four poses in a 2 x 2 grid, nobody on it.

### 8. The raiders' works (`pk-works.png`)

Rope bridge, bamboo scaffold, crane, crated stone, roof slabs, in the same opening and ending. Only the ropes of the bridge that falls are cut from it.

### 9. Pieces drawn finer (`pk-gallery-pieces.png`, `pk-road-pieces.png`)

Their own pixel is about 2 to 2.3 pixels of the picture, so Pixelize was given `--width 512`.

- `pk-gallery-pieces.png`: three jars on one line, a heap of roof stones, a pillar whole and broken, a wall with balustered windows, a shrine. The jars that can
  be broken are cut from it.
- `pk-road-pieces.png`: a laterite bridge, a water gate, a dry bough, two palm fronds with a heap of big leaves. Nothing of the road today is cut from it.
