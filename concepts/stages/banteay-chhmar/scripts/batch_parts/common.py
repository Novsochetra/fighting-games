# words every Banteay Chhmar prompt shares, so the light, the colours and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

# one sun, always in the upper left, eaten a little more in every zone
L_BARAY = 'clear bright warm-gold morning sunlight from the upper left with crisp cool blue-teal shadows on the right sides and undersides'
L_CAUSE = 'thin pale silver-gold morning sunlight from the upper left, a little weak, with cool slate-blue shadows on the right sides and undersides'
L_GALLERY = 'thin cool pewter-silver sunlight from the upper left, weak and sharp, with hard-edged slate-teal shadows on the right sides and undersides'
L_YARD = 'weak cool steel-grey half-sunlight from the upper left with long sharp deep slate-blue shadows on the right sides and undersides, mid-bright and not dark'
# the yard's long shadows get cast onto the magenta of a sprite sheet, so its loose sprites are shaded on
# themselves only
L_YARD_ITEM = (
    'weak cool steel-grey half-sunlight from the upper left, shading only on the item itself, deep slate-blue on '
    'its right side and underside, no cast shadow on the background, mid-bright and not dark'
)
L_HEAP = 'dim cool blue-pewter eclipse light from the upper left with a thin pale bronze rim on the left edges and deep slate-teal shadows on the right sides and undersides, mid-bright and not dark'
# the boss arena is painted in the sun that comes back; code lays the bronze half-light over it
L_SANCT = 'clear full warm white-gold sunlight from the upper left with clean cool teal shadows on the right sides and undersides'
L_BRONZE = 'low bronze-amber eclipse half-light from the upper left with a thin pale gold rim on the left edges and deep umber-teal shadows on the right sides and undersides, mid-bright and not dark'
L_ALL = 'soft clear warm white-gold daylight from the upper left with cool teal shadows on the right sides and undersides'

GREEN = 'olive, dusty sage and deep green leaves, dry gold grass and no bright emerald green'
SHADE = 'the shade deep slate-teal and not black'
BANS = (
    'no ladders, no flags, no signs, no symbols, no text, no letters, no numbers, no mist, no dust clouds, '
    'no glow, no light rays, no pink, no purple, no black areas, clear readable details, dark outlines'
)
KEYED_END = f'{SHADE}, no people, {BANS}'
KEYED_FIGURES_END = f'{SHADE}, {BANS}'
PLATE_END = (
    'no mist, no fog, no light rays, no sun disc, no characters, no birds, no flags, no signs, '
    'no pink, no purple, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
BODY = (
    'no dust, no mist, no water, no splash, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
# plain temple stone: the kits carry no figures, so nothing a fighter stands on has a face
PLAIN = 'carved only with plain lotus petals and leaf scrolls, no human figures, no faces'
CARVED = (
    'carved in shallow low relief as one flat plane of weathered grey-buff sandstone, the figures small and simple '
    'with worn smooth faces, old carving and not living people, whole and undamaged with no broken faces and no '
    'missing heads'
)
STONE = (
    'a foot soldier of an old Khmer army carved from grey-buff sandstone and come alive, every part of him and of '
    'what he carries one weathered stone with chisel marks, pale grey-green lichen blooms and one hairline crack, '
    'bare-chested with two crossed chest bands, a short tucked waist cloth, his hair pulled back in a small knot, '
    'a calm worn face with blank smooth stone eyes'
)
# water that is keyed must be one solid colour, and nothing that stands in it paints its own
WATERLINE = 'cut off flat on one level water line at the bottom with no water painted'

# one palette a zone: its block sheet and every other job that joins its ground name it word for
# word, so what is cut from different paintings still sits together; neighbours differ clearly
PAL_BARAY = 'pale grey-buff clay, rust-red laterite, red-brown earth and straw-gold dry grass, the deepest shade a deep blue-teal and not black'
PAL_CAUSE = 'grey-buff sandstone, dark water-stain green, olive-brown mud, pale silt grey and dull lotus green, the deepest shade a deep slate-blue and not black'
PAL_GALLERY = 'grey-buff sandstone, pale pewter-silver, pale grey-green lichen and rust-orange lichen, the deepest shade a deep slate-teal and not black'
PAL_YARD = 'pale cream fresh-cut sandstone, pale sand, sawdust yellow and weathered grey-brown timber, the deepest shade a deep slate-blue and not black'
PAL_HEAP = 'mossy grey-buff sandstone, dark moss green, pale fig-root grey, dry-leaf brown and pale bronze, the deepest shade a deep slate-teal and not black'
PAL_SANCT = 'pale honey-grey sandstone, warm cream, soft gold and grey-green lichen, the deepest shade a deep teal and not black'
# the end of a keyed sheet that names its zone's palette, which says the deepest shade itself
PAL_END = f'no people, {BANS}'
ALONE = 'each item stands alone on the flat magenta, nothing under it, no floor, no ground, no tiles, no base, no ground patch, no shadow'
# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
BS = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
UNCARVED = 'no carving, no human figures, no faces'

# the block's edge is its `border`, never "rim": two light sentences say "rim" for a line of light;
# `mat` and `grid` stay because a zone's landmark pieces still use those words for its stone
ZONES = {
    'baray': {
        'light': L_BARAY,
        'pal': PAL_BARAY,
        'place': 'the bank and the dry bed of a great old reservoir',
        'ground': 'old reservoir bank',
        'border': 'a thick soft bumpy border of pale grey-buff sun-baked clay clods split by fine cracks and bound with dry straw-gold grass roots',
        'fill': 'small square rust-red pitted laterite blocks of one size in level courses with packed red-brown earth in the joints',
        'one_size': 'the laterite blocks and the clay clods',
        'lip': 'a packed red-brown earth cart road with two shallow wheel ruts and a low edge of dry gold grass that hangs a few pixels down its front, with small pebbles, wisps of rice straw and a few fallen sugar-palm leaves on it',
        'floor': 'the dry cracked bed of the reservoir, a crust of pale grey-buff clay plates split by uneven cracks like dried mud and not like bricks, their curled edges hanging a few pixels down its front, with low tufts of dry gold grass, short dead brown lotus stalks, small pebbles and a few white snail shells on it',
        'extra': f'{UNCARVED}, {GREEN}, ',
        'mat': 'rust-red pitted laterite blocks in level stepped courses with packed red-brown earth in the joints, dry gold grass roots and patches of pale grey-green lichen',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
    },
    'cause': {
        'light': L_CAUSE,
        'pal': PAL_CAUSE,
        'place': 'an old Khmer temple causeway over a wide moat',
        'ground': 'sandstone causeway masonry',
        'border': 'a thick chunky border of big worn grey-buff sandstone edge stones with softly rounded faces and fine dark joints between them',
        'fill': 'square grey-buff sandstone blocks of one size in level courses with fine dark joints, a few of them paler and a few with a dark green water stain',
        'one_size': 'the sandstone blocks and the edge stones',
        'lip': 'worn sandstone causeway paving with a rounded moulded kerb that hangs a few pixels down its front, with dry grass in the joints, pale lichen rings, a few fallen leaves and small stone chips on it',
        'floor': 'the mud flat of the moat, smooth olive-brown mud and pale grey silt with a wet sheen and a low edge that hangs a few pixels down its front, with round lotus leaves lying flat, cream-white lotus buds, short green reed shoots, bird tracks and small snail shells on it',
        'fringe': 'the stepped ends of corbel stones, broken sandstone teeth of different lengths, hanging strands of dry water weed, thin pale roots and a small mud-wasp nest',
        'extra': f'{UNCARVED}, {GREEN}, ',
        'mat': 'big weathered grey-buff sandstone causeway blocks with fine dark joints, pale grey-green and rust-orange lichen and one dark green water-stain line along the lowest course',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
    },
    'gallery': {
        'light': L_GALLERY,
        'pal': PAL_GALLERY,
        'place': 'the plinth of a carved Khmer temple gallery',
        'ground': 'sandstone temple plinth',
        'border': 'a thick smooth border of one plain rounded grey-buff sandstone moulding with blooms of pale grey-green and rust-orange lichen on it',
        'fill': 'long narrow grey-buff sandstone slabs of one size in level courses with fine dark joints, like a stack of thin courses',
        'one_size': 'the slabs and the moulding',
        'lip': 'big worn sandstone paving slabs with a plain rounded front that hangs a few pixels down, with pale stone dust, small chips of fresh-cut stone, a few dry leaves and tufts of dry grass in the joints on them',
        'extra': f'{UNCARVED}, {GREEN}, ',
    },
    # the rows of sorted stones are the yard's ground, and its sand floor lies on them as the second lip
    'yard': {
        'light': L_YARD,
        'pal': PAL_YARD,
        'place': 'a stone mason\'s sorting yard inside a ruined temple',
        'ground': 'sorted dressed sandstone blocks',
        'border': 'a thick border of bigger pale cream fresh-cut sandstone blocks with softly rounded edges dusted with pale sand',
        'fill': 'square dressed pale cream sandstone blocks of one size sorted in level rows with pale sand packed in the joints, each block clean and flat with one small plain white paint dot in the middle of its face',
        'one_size': 'the blocks and their white dots',
        'lip': 'the flat tops of the sorted blocks laid edge to edge, their front edge hanging a few pixels down, with pale stone dust, a few wood shavings and small stone chips on them',
        'floor': 'the floor of the yard, raked pale sand and sawdust with a duckboard walk of thick weathered grey-brown planks laid level on it and a low edge that hangs a few pixels down its front, with wood shavings, a few stone chips and footprints on it',
        'extra': f'each block marked only with its one white dot, no numbers and no writing on any block, {UNCARVED}, no plants, ',
    },
    'heap': {
        'light': L_HEAP,
        'pal': PAL_HEAP,
        'place': 'the fallen heart of a ruined Khmer temple',
        'ground': 'tumbled temple stone',
        'border': 'a thick chunky border of big worn mossy grey-buff sandstone blocks gripped by one thick pale grey fig root that runs along it',
        'fill': 'small tumbled grey-buff sandstone blocks of one size lying at small angles and packed tight, with dark earth, dry leaves and thin pale root threads in the gaps',
        'one_size': 'the tumbled blocks and the fig root',
        'lip': 'a walked path over fallen blocks, their worn flat tops set level with a root-bound front that hangs a few pixels down, with dry leaves, moss cushions and small ferns on it',
        'fringe': 'block corners and broken stone teeth of different lengths, thick hanging fig roots, thin root threads, beards of moss and a hanging creeper',
        'extra': f'{UNCARVED}, {GREEN}, ',
    },
    'sanct': {
        'light': L_SANCT,
        'pal': PAL_SANCT,
        'place': 'the top terrace of an old Khmer temple sanctuary',
        'ground': 'pale sandstone terrace',
        'border': 'a thick smooth border of two plain stepped rounded pale honey-grey sandstone mouldings with thin grey-green lichen in their joints',
        'fill': 'square pale honey-grey sandstone blocks of one size in level courses with fine joints, a few of them a shade warmer',
        'one_size': 'the blocks and the mouldings',
        'lip': 'big pale sandstone terrace paving slabs over a rounded front moulding carved with one plain row of lotus petals, every petal the same size, hanging a few pixels down, with a few dry leaves, small tufts of grass in the joints and scattered cream-white flower petals on them',
        'extra': f'no carving but the one row of lotus petals, no human figures, no faces, {GREEN}, ',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


# one painting, so the cells share one palette, one light and one stone size (see "Tile kits" in
# prompts.md). The frame is asked for at twice the block's width: it is cut at
# 96 x 96 w, the one size where a wall a third of its width lands on the 16 w grid, and only then
# has the block's own size of stone. No grid, numbers or labels are asked for: a model draws them
def block_pieces(words):
    pieces = [
        f'one big solid square block of {words["ground"]}, as wide as it is tall, with the same border all the way '
        f'round it on all four sides, {words["border"]}, its four corners rounded like a worn pebble, and its '
        f'whole inside filled evenly with {words["fill"]}, quiet and low in contrast, with no big feature in the middle',
        'beside it a square frame of the same ground, twice as wide as the block, a ring whose wall is one third '
        'as thick as the frame is wide round a square hole of flat magenta, with the same border round its '
        'outside and round the hole',
        'a flat level bar of the same ground, as wide as the block and three times as wide as it is tall, with the '
        'same border all round it',
        'one small single square block of the same ground, a third as wide as the big block, with the same border '
        'all round it',
        f'alone on the magenta, one long straight level strip of what lies on top of this ground, {words["lip"]}, '
        f'with a rounded end at each side',
    ]

    if words.get('floor'):
        pieces.append(
            f'alone on the magenta, a second long straight level strip of what lies on its low floor, '
            f'{words["floor"]}, with a rounded end at each side'
        )

    if words.get('fringe'):
        pieces.append(
            f'alone on the magenta, one long straight level strip of what hangs under this ground, cut straight '
            f'and flat along its top: {words["fringe"]}'
        )

    return pieces


def tile_blocks(zone):
    words = ZONES[zone]
    pieces = block_pieces(words)
    strips = 'long strip' if len(pieces) == 5 else 'long strips one above the other'

    return (
        f'{BS}, the ground of {words["place"]} as {len(pieces)} separate pieces set well apart with wide gaps of '
        f'flat magenta between them, the square and the flat pieces in the upper part of the picture and the '
        f'{strips} along the lower part, every piece in the same colours, the same light and the same style: '
        f'{"; ".join(pieces)}; the border is the same thickness and has the same rounding on every piece, '
        f'{words["one_size"]} are the same size on every piece, the inside is evenly patterned so that it repeats, '
        f'the sides are straight and the tops are level between the rounded corners, all of it in one palette of '
        f'{words["pal"]}, lit by {words["light"]}, {words["extra"]}nothing standing on any piece, no water '
        f'painted, nothing touching the edges of the picture, {PAL_END}'
    )


BLOCKS_SIZE = 'block 48 × 48 w, frame 96 × 96 w, bar 48 × 16 w, single block 16 × 16 w, strips 16 w tall: one 128 × 128 w atlas'
BLOCKS_CUT = 'see "Tile kits: one block painting, cut 3 × 3": `purekey`, one palette of 24 colours for the whole sheet, each piece cut on a 16 w grid'
BLOCKS_RISK = 'high (every piece must come in one stone, one size and one border; a model may add a grid, labels or a scene)'


def blocks_job(zone, use, show, twin):
    return job(f'bc-tile-{zone}-blocks', R16, True, tile_blocks(zone), use, '1.0', BLOCKS_SIZE, BLOCKS_CUT, show, BLOCKS_RISK, twin)


# what a landmark, a back wall or a dressing sheet says so that it sits on its zone's tiles in the same colours
def joins(zone, what='it joins'):
    return f'weathered into the colours of the ground {what}, {ZONES[zone]["pal"]}'


# naming the tiles or the ground the things sit on gets that ground painted under every thing, so this
# sheet names only the place and its palette, and says at the end that nothing lies under them
def dress(what, pieces, zone, extra='', light=None):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites of {what}, each item drawn alone on flat solid '
        f'magenta, seen from the side at eye level, flat with no perspective, two rows with wide gaps of magenta '
        f'between the items, each small and whole: {pieces}; in the colours {words["pal"]}, lit by '
        f'{light or words["light"]}, {extra}{GREEN}, {PAL_END}, {ALONE}'
    )


def far(what, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {what}, flat soft shapes with '
        f'little detail, the uneven top line sits in the upper third of the image, {light}, {extra}no bright emerald '
        f'green, no pink, no purple, no flags, no mist, no haze bands, no sun disc, no text, flat solid magenta sky '
        f'above the skyline, cut off flat along the bottom edge'
    )


def row(layer, count, where, pieces, look, light, extra=''):
    return (
        f'pixel art side-scrolling game {layer} background layer, straight side view, {count} {where} standing apart '
        f'with wide gaps of flat magenta between them, every one whole and complete inside the picture: {pieces}, '
        f'{look} lit by {light}, rich colours, {extra}{GREEN}, no pink, no purple, no black areas, no people, no flags, '
        f'no signs, no letters, no numbers, no mist, no glow, no light rays, no text, nothing touching the top or the '
        f'sides of the picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
    )


def front(pieces, tone, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close '
        f'to the camera rising from the bottom edge with very wide gaps of flat magenta between them: {pieces}, {tone} '
        f'shapes with a thin {rim} rim of light on their left edges, {light}, simple inner detail, solid shapes '
        f'with no holes, no faces, no bright emerald green, no pink, no purple, no black areas, no text, no mist, '
        f'nothing in the upper two thirds of the image'
    )


# five or six big shapes at 21:9 crowd into one run and leave the picture at its sides, so a front
# layer that came back that way asks for four small ones with margins
def front_apart(pieces, tone, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, four separate shapes '
        f'set far apart along the bottom of the picture, each small and whole inside the picture and rising from the '
        f'bottom edge, with a gap of flat magenta as wide as each shape between them and a wide margin of flat '
        f'magenta at the left and right ends: {pieces}, {tone} shapes with a thin {rim} rim of light on their left '
        f'edges, {light}, simple inner detail, solid shapes with no holes, nothing behind them, flat magenta between '
        f'them, nothing touching the left or the right side of the picture, no faces, no bright emerald green, no '
        f'pink, no purple, no black areas, no text, no mist, nothing in the upper two thirds of the image'
    )


# a long carved wall that stands right behind the fighters: three registers, so a figure in the lowest is a
# fighter's own height and one of them can step out of it
def wall(scene, light):
    return (
        f'pixel art side-scrolling game background wall, straight front view, flat with no perspective, the picture '
        f'filled from edge to edge with one long carved sandstone temple wall of the late 12th century: three level '
        f'registers of carving one above another, separated by plain raised bands, {scene}, {CARVED}, the fine dark '
        f'joints of the wall\'s big blocks running through the carving on a regular grid, paler worn high points, '
        f'blooms of pale grey-green and rust-orange lichen, lit by {light} that rakes across the wall so every '
        f'figure throws a thin sharp shade to its right, mid-bright all over, in the colours of the plinth it '
        f'stands on, {PAL_GALLERY}, the figures of the lowest register stand on its base band and are the '
        f'tallest, the left end matches the right end so the wall tiles sideways, '
        f'no paint, no gold, no sky, no ground, no plants in front, no scaffold, no mist, no light rays, no flags, '
        f'no banners, no signs, no letters, no pink, no purple, no black areas, no text'
    )
