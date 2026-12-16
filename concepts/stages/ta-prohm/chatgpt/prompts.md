# Ta Prohm's ground from ChatGPT pictures

Each zone's ground comes from one ChatGPT picture, cleaned with Pixelize onto its own pixels, then cut
into the game's block tile and cap. The Temple Yard is done: `chatgpt-yard.png`, cut by
`../scripts/chatgpt_yard.py`.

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

The hall where the heroes land (`backs` 0 to 224 in `15-ta-prohm-tunnels.js`) names no painting, so it
shows the kit's plain dark squares. It needs a picture of its own, at least 224 x 184 px: clean this
one with `--width 288`.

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
