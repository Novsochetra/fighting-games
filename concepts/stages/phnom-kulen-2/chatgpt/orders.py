"""The paintings ordered from ChatGPT, one message each: `python3 orders.py <name>` prints one, no name lists them."""
import sys

PLACE = (
    'Create one image, landscape 1536x1024. It is art for the first place of a side-view run and gun game with the '
    'richness of Metal Slug, original design only: THE LYCHEE TRAIL at the foot of a Cambodian sandstone mountain, '
    'a cool misty morning. Rules: true 16-bit pixel art with hard square pixels of exactly 4 picture pixels, crisp '
    'shapes, few shades with clear steps; no blur, no gradient, no glow, no loose single pixels. Seen perfectly flat, '
    'straight from the side: no top side visible, no perspective. Soft cream light from the left; shade is umber or '
    'deep teal-brown, never black, never purple; greens are dull olive and grey moss, never bright. Old and natural, '
    'never plastic: rough old sandstone, warm grey and tan, with small holes, pits, chips, cracks, broken corners, '
    'stains, moss and pale lichen, every stone a different size and shape, no smooth surface, no shine line along an '
    'edge, light in broken patches; wood is weathered grey to straw with cracks, splits and knots. No letters, no '
    'flags, no people, no gods, no faces; nothing may look like a ladder. '
)
FREE = (
    'Everything stands free on one flat magenta #FF00FF background: no shadow on the magenta, wide gaps, nothing cut '
    'off unless said, no magenta tint on the edges. '
)

ORDERS = {
    'ground/block': PLACE + FREE + (
        'PICTURE: GROUND BLOCK, three separate pieces. Material: the mountain\'s own sandstone in thick uneven layers, '
        'with dark leaf earth between the stones. (a) left, 768 wide and 768 tall: one square block of ground with a rim '
        'of stones all the way round without a break. Upper side: a row of five or six worn pale warm-grey slabs, each a '
        'different width, about 64 thick, each with soft uneven rounded top corners and a small dip between it and the '
        'next. Left, right and lower side: rough layered sandstone 50 to 64 deep, some stones sticking out, some gone. '
        'The middle is one flat very dark umber with nothing in it. (b) right below, 448 wide and 448 tall: the same dark '
        'square with a square window of 192 x 192 cut through its centre, magenta showing in it, the same rim of stones '
        'round the window, slabs on the window\'s lower side. (c) right above, 640 wide and 90 tall: a thin strip of '
        'fallen russet leaves, short olive grass and small ferns, uneven, both ends thinning out.'),
    'ground/top': PLACE + FREE + (
        'PICTURE: GROUND WALK. Two long rows of slabs, one above the other, 200 of magenta between them, each from the '
        'left edge of the picture to its right edge and cut off by both, so that its two ends meet when repeated. Each '
        'row has 8 to 10 pale warm-grey sandstone slabs, 90 to 280 wide, 56 to 88 thick, no two alike. The upper side is '
        'level within 6 pixels, with soft worn round corners and small dips. The lower side is crooked. Pits, chips, moss '
        'in the joints, one long crack, one slab broken in two.'),
    'ground/earth': PLACE + (
        'PICTURE: GROUND INSIDE, filling the whole picture edge to edge, no magenta: the hill cut open. Uneven broken '
        'layers of brown sandstone blocks of very different size, 40 to 260 wide, lying crooked, in packed umber earth; '
        'between them thin roots, a round river stone, a broken clay jar, one old carved stone corner. Middle '
        'brightness, clearly lighter than chocolate but darker than the walked-on slabs, the same strength of detail '
        'everywhere. Its left edge fits its right edge and its upper edge fits its lower edge.'),
    'ground/under': PLACE + FREE + (
        'PICTURE: GROUND UNDERSIDE. Two long strips, one above the other, each the whole picture wide so that its ends '
        'meet, wide magenta below each. Each about 150 tall at its solid part: lower ends of sandstone blocks of very '
        'different size, some far out, some gone; the lower edge very ragged, never a comb. From the first hang a few '
        'thin roots of different length with long empty stretches between; from the second nothing hangs.'),
    'trail/far': PLACE + (
        'PICTURE: FAR SIDE, filling the whole picture, no magenta: a pale, soft, flat view, low contrast, at most 16 '
        'colours. Upper part: pale cream morning sky turning to very pale jade, two long thin clouds. In the middle the '
        'long flat-topped mountain far away in pale blue-jade, with one tiny thin white waterfall at the right third. '
        'Below it three rows of misty forest, each row a little nearer and a little stronger, still all pale, natural '
        'uneven tree crowns of many kinds, a few tall thin trees standing out, never round balls, flat bands of mist '
        'between the rows. The lowest quarter is almost plain pale mist. Left and right edge meet.'),
    'trail/rock': PLACE + FREE + (
        'PICTURE: THE HANGING ROCK, the one big thing of the screen, 1440 wide and 900 tall: one huge natural sandstone '
        'rock shaped like a leaning mushroom, with layered bands, pits and holes worn by rain. Its back is broad and '
        'nearly level, 1000 wide, so that one can run on it, with two low natural steps at its left end. Under its left '
        'half is a wide open shelter, 800 wide and 400 tall, open to the left side, its back wall quiet, plain and in '
        'middle tones so that a dark figure reads well in front of it. In the shelter stands a hermit\'s poor camp, small: '
        'a low bamboo bed with a mat, a hanging lamp, two clay pots, a small cloth on a line. The rock stands on one '
        'thick leg at its right. Moss, small ferns and thin hanging roots on its upper edge, one small crooked tree '
        'growing from a crack at its top right.'),
    'trail/trees': PLACE + FREE + (
        'PICTURE: TREES, three, wide gaps. (1) left, 760 wide and 960 tall: an old wild lychee tree, short crooked '
        'trunk with a hollow, two strong nearly level boughs, natural uneven leaf masses in dull olive with gaps one '
        'sees through, and about thirty small dull-red lychees in bunches of three. (2) middle, 300 wide and 980 tall: '
        'one very tall thin pale tree trunk, slightly bent, with peeling bark and a few high leafy twigs. (3) right, 420 '
        'wide and 560 tall: a clump of old bamboo, straw and olive, stems of different thickness, some broken, few leaves.'),
    'trail/ways': PLACE + FREE + (
        'PICTURE: WAYS AND STEPS, wide gaps. A bridge of living roots and uneven planks between two stumps, sagging a '
        'little, 760 wide and 240 tall. A fallen mossy trunk on two stones, its upper side level, 620 wide and 190 tall. '
        'A fruit pickers\' platform of crooked poles with a strong level floor and half a thatch roof, 480 wide and 560 '
        'tall, open below. A single free sandstone boulder with a flat top, 420 wide and 300 tall. An old low stone '
        'boundary marker, broken, plain, 90 wide and 200 tall.'),
    'trail/things': PLACE + FREE + (
        'PICTURE: SMALL THINGS, natural bodies, no cartoon eyes, wide gaps: a sitting grey macaque eating a fruit; the '
        'same macaque looking up; a macaque hanging from one arm; a hornbill sitting; a hornbill flying with wings up; '
        'the same hornbill with wings down; a green-brown lizard on a stone; a wicker basket full of dull-red lychees; '
        'an empty wicker basket on its side; a clay water jar; a small heap of firewood; a smoking campfire ring, no '
        'flame; three different ferns, one large, two small; a tuft of dry grass; a cluster of brown mushrooms; a low '
        'bush with russet young leaves; two hanging creepers of different length.'),
}

BOSS = (
    'Create one image, square 1024x1024. DESIGN for the end boss of a 2D run and gun game in the class of Metal Slug: a '
    'futuristic science-fiction ALIEN that has sat for ages in the open top of a mountain. Original design only. Style: '
    'rich, detailed, hand-made 16-bit pixel art with clean pixel clusters, a dark outline, about 24 colours, hard edges, '
    'no blur, no smooth gradient. Surface matte and rough: scratched plates, dents, stone dust, mineral crust, worn edges; '
    'no plastic shine, no long clean highlight, no smooth round toy shapes. Light from the upper left. One whole figure, '
    'seen exactly from the SIDE, facing LEFT, in a strong ready pose with a clear outline that reads at a small size. Flat '
    'magenta #FF00FF background, no shadow or glow on it, a wide empty edge, nothing cut off, no text. The figure is about '
    '850 pixels high, one drawn pixel is a square of about 6 picture pixels. Colours: it stands before a dusk sky of slate '
    'and peach, so its body is pale sandstone-coloured ceramic plates over dark warm iron joints, with strong pale yellow '
    'light in eyes, seams and core. No purple, pink, bright green, ice blue, orange or gold. Pure science fiction: nothing '
    'from any culture, no temple, crown, carving, cloth, jewel, god, demon face or animal head. '
)
ORDERS |= {
    'boss/core-breaker': BOSS + (
        'THE CORE BREAKER: a mining giant from another world. A broad hunched body, a small head sunk between its '
        'shoulders with one wide light slit, one arm a great turning ring of cutting teeth, the other a heavy plain '
        'hammer block. An open furnace core in its back between four ribs. Short strong bent legs with wide splayed feet.'),
    'boss/prism-hunter': BOSS + (
        'THE PRISM HUNTER: a tall, lean, fast alien on two long legs bent backwards. A narrow long helmet with three '
        'lenses in a row. One arm is a long folding beam lance, the other carries three loose mirror plates that float '
        'beside it and bend its beam. Thin sharp fins on the back, a light core in the open chest.'),
    'boss/storm-loom': BOSS + (
        'THE STORM LOOM: a floating weather machine with its alien pilot. A great broken upright ring of plates with '
        'an open middle, in it sits a small thin pale alien with a long bare head and four small eyes, joined to the ring by '
        'cables. Two long jointed arms hang from the ring, each ending in a three-finger claw that holds a charged rod.'),
}

if __name__ == '__main__':
    print(ORDERS[sys.argv[1]] if len(sys.argv) > 1 else '\n'.join(ORDERS))
