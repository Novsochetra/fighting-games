# Ta Prohm's ground from ChatGPT pictures

Each zone's ground is cut from a ChatGPT picture, cleaned with Pixelize onto its own pixels, into the
game's block tile and cap. The scripts share `../scripts/chatgpt_tiles.py`:

| Zone           | Picture                                    | Script               |
| -------------- | ------------------------------------------ | -------------------- |
| Temple Yard    | `chatgpt-yard.png`                         | `chatgpt_yard.py`    |
| Root Tunnels   | `chatgpt-tunnels.png`                      | `chatgpt_tunnels.py` |
| Gallery Roof   | `chatgpt-roof.png`                         | `chatgpt_roof.py`    |
| The Great Tree | the tunnels' stones under the roof's slabs | `chatgpt_tree.py`    |

Two more pictures followed the ground:

| What                    | Picture                                                | Script                |
| ----------------------- | ------------------------------------------------------ | --------------------- |
| The road's breakables   | `chatgpt-props.png` (halved, its outlines kept)        | `chatgpt_props.py`    |
| The Yard's middle layer | `chatgpt-yard-shrines.png`, `chatgpt-yard-gallery.png` | `chatgpt_yard_mid.py` |

`hanging_ropes.py` runs the ropes of the Roof's hanging stones up out of the view, and
`shaft_vine_tips.py` draws the vines before the lift's shaft to points where they start and end.

`root_fist.py` puts the stone that falls into the grip of the Tunnels' root, `pediment_top.py` gives the
broken pediment there its peak, and `gap_mist.py` closes the mist in the Roof's gaps. They redraw parts of
a picture as it was first committed (`first_picture.py`).

`yard_fall.py` builds the Yard's fall from its own ground: the hole its floor leaves, the broken
sides of the shaft under it and the pieces that tumble past, as Bokor's and Banteay Srei's falls are
drawn. `yard_brick_tree.py` moved the tree on its brick plinth from the Yard's trunks layer onto the road,
so it stands still and its plinth is a ledge. The Yard's naga balustrade is `chatgpt-naga.png`,
halved by `chatgpt_naga.py`; its prompt is below.

The Great Tree's prompt and the back wall's were never painted: the two pictures were enough, and the
hall's back wall (`back-hall.png`) is built from the tunnels' own stones round a bay of
`back-niches.png`. Both prompts stay here for a later try.

What the yard taught, and the prompts below ask for:

- A plain wall with no frame: the yard's decorated frame could not be used for ground.
- Stones one and a half times as wide as tall, which become 24 x 16 px in the game.
- Calm colours: the yard's red and lime had to be toned down to sit under the fighters.
- Plants and roots as separate pieces: the yard's long strips had to be cut and cleaned of specks.

## Root Tunnels

```text
Pixel art ground pieces for a 2D side-scrolling game. Straight side view, flat, no perspective.
Stone galleries under an old Khmer temple, taken back by tree roots.
Colours: grey-green sandstone, cool slate, dark moss, pale root tan. Calm, soft colours, not bright. Dim cool daylight from the upper left.
Use one set of colours and one pixel size for all pieces. Dark thin outlines.
Put these pieces far apart on a flat magenta background:
1. A plain wall of grey-green sandstone blocks, 6 stones wide and 4 rows tall. Each stone is one and a half times as wide as it is tall. Every second row is shifted by half a stone. No frame, no border stones, no decoration, no plants.
2. One long flat strip for the top edge: 4 worn pale sandstone floor slabs, side by side. Each one is as wide as one wall stone and half as tall. The left end and the right end are a little rounded.
3. Three single wall stones, apart from each other: one with a crack, one with a broken corner, one with stains.
4. Three separate ground plants, small, medium and wide: moss, small mushrooms, little ferns. Each one has a flat bottom.
5. Three separate hanging pieces, short, medium and wide: pale tree roots. Each one has a flat top.
6. One long flat strip for the bottom edge of a ceiling: 4 grey-green sandstone blocks, side by side. The top is flat. The bottom is broken and uneven, with small moss and short roots.
No text, no grid lines, no characters, no shadows on the background.
```

## Root Tunnels, the back wall

The hall where the heroes land (`backs` 0 to 224 in `15-ta-prohm-tunnels.js`) takes a picture of
224 x 184 px or more: clean this one with `--width 288`.

```text
Pixel art background wall for a 2D side-scrolling game. Straight side view, flat, no perspective.
The inside back wall of a dark stone gallery under an old Khmer temple.
The wall fills the whole picture, from edge to edge. Landscape picture, 3:2.
Large old sandstone blocks of different sizes in level rows. Two worn flat pillars. One old apsara carving between them, half covered by tree roots. A few thin pale roots come down from the top. Some damp stains and a little moss.
Colours: dark slate blue, dark grey-green, a little pale root tan. Dark, soft and low contrast, because the fighters stand in front of it. The stone lines are only a little darker than the stones.
Dim cool daylight from the upper left. Use one pixel size for the whole picture.
No floor, no ceiling, no bright spots, no light beams, no characters, no text, no magenta.
```

## Gallery Roof

```text
Pixel art ground pieces for a 2D side-scrolling game. Straight side view, flat, no perspective.
The stone roof of an old Khmer temple gallery, high among the trees.
Colours: grey-green sandstone, pale grey lichen, warm tan, moss green. Calm, soft colours, not bright. Warm late afternoon light from the upper left.
Use one set of colours and one pixel size for all pieces. Dark thin outlines.
Put these pieces far apart on a flat magenta background:
1. A plain wall of rounded grey-green sandstone roof stones, 6 stones wide and 4 rows tall. Each stone is one and a half times as wide as it is tall. Every second row is shifted by half a stone. No frame, no border stones, no decoration, no plants.
2. One long flat strip for the top edge: 4 worn pale sandstone ridge stones, side by side. Each one is as wide as one wall stone and half as tall. The left end and the right end are a little rounded.
3. Three single wall stones, apart from each other: one with a crack, one with a broken corner, one with stains.
4. Three separate ground plants, small, medium and wide: moss, small ferns, fallen leaves. Each one has a flat bottom.
5. Three separate hanging pieces, short, medium and wide: tree roots and thin vines. Each one has a flat top.
No text, no grid lines, no characters, no shadows on the background.
```

## The Great Tree

```text
Pixel art ground pieces for a 2D side-scrolling game. Straight side view, flat, no perspective.
The paved court of a giant old tree in a Khmer temple.
Colours: pale cream sandstone, grey-green stone, pale root tan, moss green. Calm, soft colours, not bright. Soft gold light from the upper left.
Use one set of colours and one pixel size for all pieces. Dark thin outlines.
Put these pieces far apart on a flat magenta background:
1. A plain wall of grey-green sandstone blocks, 6 stones wide and 4 rows tall. Each stone is one and a half times as wide as it is tall. Every second row is shifted by half a stone. No frame, no border stones, no decoration, no plants.
2. One long flat strip for the top edge: 4 big pale cream sandstone paving slabs, side by side. Each one is as wide as one wall stone and half as tall. The left end and the right end are a little rounded.
3. Three single wall stones, apart from each other: one with a crack, one with a broken corner, one with stains.
4. Three separate ground plants, small, medium and wide: moss, grass with fallen leaves, thin pale roots lying flat. Each one has a flat bottom.
5. Three separate hanging pieces, short, medium and wide: thick and thin pale tree roots. Each one has a flat top.
No text, no grid lines, no characters, no shadows on the background.
```

## The Yard's naga balustrade

```text
Pixel art prop for a 2D side-scrolling game. Straight side view, flat, no perspective.
A short old Khmer naga balustrade from a temple causeway, like at Angkor and Ta Prohm, weathered and a little mossy.
The whole piece is visible and complete, from its left end to its right end:
on the left, a square stone end post; in the middle, a low stone railing on 4 round balusters; on the right end, the rearing seven-headed naga serpent, its heads fanned out like a hood.
It stands on a flat stone base with a straight bottom line. Nothing is cut by the picture edge.
Colours: soft grey-brown sandstone, a little moss green. Calm, soft colours, not bright. Light from the upper left. Dark thin outlines.
The piece fills about one third of the picture width. Landscape picture, 3:2. Flat magenta background.
No ground, no plants, no characters, no text.
```

## The Tunnels' wall lights

The first candle shelf and lamp were drawn from above and a little from the side, so they never lay
flat on the stones. These are seen straight from the front (`chatgpt-wall-lights.png`), halved by
`chatgpt_wall_lights.py`, which takes their brown stones to the wall's grey-green and keeps their
flames. In the game the shelf is 34 x 23 px and the lamp 28 x 30 px.

```text
Pixel art wall pieces for a 2D side-scrolling game. Exact front view at eye level, completely flat, like a drawing on paper. No perspective: no top faces, no side faces, nothing seen from above or from the side.
Old lights on the inside wall of a dark stone gallery under an old Khmer temple.
Colours: grey-green sandstone, cool slate, dark moss, soft amber flames. Calm, soft colours, not bright. Dark thin outlines.
Use one set of colours and one pixel size for all pieces.
Put these pieces far apart on a flat magenta background:
1. A small stone wall shelf with 5 short candles of different heights. The shelf is only a thin straight stone strip, and its top is one straight horizontal line. All candles stand on that line. Under the strip, in the middle, one small carved lotus bracket. Left and right halves match.
2. A small arched hole cut into the wall, with a flat frame of 7 stones around it. The hole is dark inside. A clay oil bowl with one small flame stands in the middle. Left and right halves match.
3. The same arched hole with 3 small candles in place of the bowl.
4. The shelf from piece 1 with the candles burned out and a little moss.
Every piece is whole and has nothing behind it. No wall, no glow, no light beams, no smoke, no shadows on the background, no characters, no text, no grid lines.
```

## The Tunnels' timber prop

The hall's trap: one blow knocks the prop out, and its stone comes down and rests on the broken wood.
The first prop was bright orange, clean and round, and read as a table with a cube on it. This one
(`chatgpt-timber-prop.png`) is halved by `chatgpt_timber_prop.py`: 40 x 55 px standing under its stone.

```text
Pixel art props for a 2D side-scrolling game. Exact side view at eye level, flat. No perspective: no top faces, nothing seen from above.
A very old wooden support in a dark stone gallery under an old Khmer temple. Workers put it there long ago to hold up a heavy loose stone, like the wooden supports at Ta Prohm.
Colours: dull grey-brown weathered wood, grey-green sandstone, cool slate, a little dark moss. Dark, calm, soft colours. No orange wood, no red wood, no bright spots. Dim cool light from the upper left. Dark thin outlines.
Use one set of colours and one pixel size for all pieces.
Put these 4 pieces far apart on a flat magenta background:
1. The standing support, about twice as tall as it is wide. Two rough square wooden posts, a little crooked, with cracks. One thick short beam lies across their tops. One thin diagonal board joins the posts. Old rope is tied around the two corners. Small wedges sit under the beam. A heavy broken block of grey-green temple stone, as wide as the beam, presses down on it, and the beam bends a little under the weight. The posts stand on one flat straight ground line.
2. The same support with no stone on it.
3. The same support after it broke: a low flat pile of broken posts, the snapped beam, splinters and loose rope, about twice as wide as it is tall. No stone. It lies on one flat straight ground line.
4. Only the heavy broken stone block from piece 1, with nothing under it.
Every piece is whole. No wall, no floor, no plants around it, no shadows on the background, no characters, no text, no grid lines.
```

## The Gallery Roof's gallery wall

The low gallery's back wall (`chatgpt-gallery-wall.png`), whole from its foot to its broken top. The
wall before it ended in loose stones cut on a straight line. `chatgpt_gallery_wall.py` takes it to the
shade under the roofs; it is 208 x 80 px, the width of the gallery. Clean this one with `--width 213`.

```text
Pixel art background wall for a 2D side-scrolling game. Exact front view at eye level, completely flat, like a drawing on paper. No perspective: no top faces, no side faces, no floor.
One whole piece: the back wall of a small roofless stone gallery in an old Khmer temple (Ta Prohm), in the shade. The wall is twice as wide as it is tall. From top to bottom:
(1) a finished top edge: one row of long pale sandstone ridge slabs with rounded ends, each slab with a dark thin outline, and under it one row of big rounded roof stones, each stone whole with rounded corners and a dark outline. The top edge is old: in one place, near the middle, two slabs are gone, so the edge steps down one row and steps up again, but each stone beside the hole is still whole and rounded.
(2) a carved flat band of small lotus petals.
(3) a plain wall of grey-green sandstone blocks with three dark doorways, the same size, evenly spaced, each with a simple carved stone frame; inside each doorway it is almost black, with a few fallen stones.
(4) a straight flat bottom line.
The left end and the right end are straight vertical ends made of whole corner stones with rounded corners and a dark outline.
The top slabs are a little lit by warm late afternoon light from the upper left. Everything under them is in cool blue-green shade, dark and calm, low contrast, so characters in front of it are easy to see.
Colours: grey-green sandstone, cool slate, dark moss, warm tan only on the top slabs. One pixel size everywhere, big clean square pixels, dark thin outlines.
The wall fills most of the picture and is not cut by the picture edge. Landscape picture, 3:2. Flat pure magenta background (#FF00FF).
No plants, no tree roots, no characters, no text, no grid lines, no shadows on the background.
```

## The Gallery Roof's root bridge

The bridge before it had stone ends that lay over the road. This one (`chatgpt-root-bridge.png`) fills
its gap from bank to bank and no more: `chatgpt_root_bridge.py` joins its two ends at a crossing of the
roots, 64 px in all. Clean this one with `--width 98 --colours 48`.

```text
Pixel art prop for a 2D side-scrolling game. Exact side view at eye level, flat, no perspective: no top faces, nothing seen from above.
A short living root bridge that fills a gap between two stone walls, on the roof of an old Khmer temple (Ta Prohm). The bridge is four times as wide as it is tall. 4 or 5 thick old tree roots, twisted together like a strong rope, run from the left side to the right side.
The top line is almost flat, so a hero can walk on it; it hangs down only a very little in the middle. Three thin roots are tied around the thick ones, and a few short thin rootlets and a little moss hang under it, with natural pointed ends.
At the left end and at the right end the roots open like the fingers of a hand and press flat against an invisible vertical wall: each end stops on one straight vertical line, and at each end the bridge is a little taller than in the middle, because some root fingers go up and some go down along that line. Do not draw the walls, no stones, no posts, no platforms.
Colours: warm tan and grey-brown root bark, honey light on the top edge from the upper left, dark cool blue-brown shade under it, a little moss green. Calm, soft colours, not bright. One pixel size everywhere, big clean square pixels, dark thin outline around the whole piece.
The whole bridge is visible and is not cut by the picture edge, and it fills most of the picture width. Landscape picture, 3:2. Flat pure magenta background (#FF00FF).
No ground, no leaves in the air, no characters, no text, no grid lines, no shadows on the background.
```

## The Great Tree's gate tower

The court's painting ended on the left in a building seen from its side, cut in half by the picture's
edge. `court_tower.py` clears that building away and cuts this whole tower (`chatgpt-court-tower.png`)
to 108 px, in the court's own colours. Clean this one with `--colours 64`.

```text
Pixel art building for a 2D side-scrolling game. Exact front view at eye level, completely flat, like a drawing on paper. No perspective: no side faces, no top faces, nothing seen from above. One whole building: an old Khmer temple gate tower (gopura) from Ta Prohm, taller than it is wide, about 2 wide to 3 tall. From bottom to top: (1) one straight flat foot line; (2) a square stone body with one tall narrow doorway in the middle, dark inside and half filled with fallen stones, a carved stone frame, and a carved pediment over it; (3) four stepped tiers that get smaller toward the top, each with a ledge of small carved lotus teeth; (4) a worn round lotus top. The whole tower is visible and complete. Its left outline and its right outline are both whole: every stone at the edge is a whole stone with rounded corners, some ledges are broken, nothing is cut on a straight line. Two thick pale tree roots of a strangler fig grow from the second tier down over the left side of the tower to the ground, with a few thinner roots. Small ferns and moss grow on the ledges. Colours: weathered pinkish tan and warm brown sandstone in soft late afternoon light from the upper left, deep teal and blue-green shade under the ledges and on the right side, moss green, pale root tan. Calm, soft colours, not bright. One pixel size everywhere, big clean square pixels, about 130 pixels across the tower, dark blue-green thin outline around the whole piece. The tower fills most of the picture height and is not cut by the picture edge. Portrait picture, 2:3. Flat pure magenta background (#FF00FF). No ground, no sky, no other buildings, no characters, no text, no grid lines, no shadows on the background.
```

## The Great Tree's face and crate

These two are the local Krea-2's (`../krea/`), as `gen.py` queues it, on magenta. The face before was a
head seen a little from the side, stuck on the wall; `court_face.py` keeps the stones it is carved across
and gives it the wall's own colours. The crate before was seen from a corner, its roots in the air;
`court_crate.py` cuts the first of this picture's three props. Seeds 27101 and 27102.

```text
pixel art piece for a side-scrolling game, exact front view, completely flat like a drawing on paper, no perspective, one single piece in the middle of the picture: a big calm smiling stone face carved in low relief into an old Khmer temple wall, like the faces of Bayon, carved across a patch of flat wall blocks, the horizontal and vertical joints of the big square sandstone blocks run straight through the face, the face looks straight at us, closed lips with a wide gentle smile, broad nose, heavy half closed eyes, a simple carved headband, long ears; the patch of wall blocks around the face has an uneven stepped outline of whole square blocks, the face lies flat in the wall and does not stick out, no neck, no head shape cut out, one thin old tree root runs down over one side of the face; all in weathered pinkish tan and grey-green sandstone with dull moss stains, soft and low in contrast, lit by soft warm light from the upper left, thin dark blue-green outlines, no text, no people, no sky
```

```text
pixel art props for a side-scrolling platform game, exact side view at eye level, completely flat like a drawing on paper, no perspective, only the front face of each thing is visible, no top faces and no side faces, 3 separate props side by side set well apart: first an old square wooden supply crate with planks and iron corners, held by thick pale tree roots that grew over it and spread out flat on the ground at both sides; second the same crate with its lid broken and two thinner roots over it, small ferns at its foot; third a low rectangular block of carved grey-green temple stone gripped by pale tree roots that spread out flat on the ground; every prop stands level on one straight flat bottom line, roots and wood both end on that line, nothing hangs under it; dull brown weathered wood, pale tan roots, grey-green moss, calm soft colours, warm light from the upper left, thin dark outlines, no text, no people
```
