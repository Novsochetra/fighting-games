# words every Phnom Da prompt shares, so the light, the colours and the bans are said the same way
# in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_FIELDS = 'flat pewter-grey monsoon daylight from the upper left under a low cloud ceiling with cool grey-green shadows on the right sides and undersides'
L_VILLAGE = 'soft rain-grey daylight from the upper left with slate blue-green shadows on the right sides and undersides, mid-bright and not dark'
L_FOOT = 'storm-grey daylight from the upper left on wet stone, the wet red laterite rich and saturated, with deep olive-brown shadows on the right sides and undersides'
L_CAVE = 'cool pale grey daylight falling in from the upper left with warm umber shadows on the right sides and undersides, mid-bright and not dark'
L_TERRACE = 'clearing silver after-rain daylight from the left with a first pale gold edge on the left sides and cool slate-green shadows on the right sides and undersides'
L_SUMMIT = 'low warm gold sunlight from the left through a break in the storm clouds, a bright gold rim on the left edges and long cool slate-blue shadows on the right sides and undersides'
L_ALL = 'soft neutral grey daylight from the upper left with grey-green shadows on the right sides and undersides'

GREEN = 'rice-green, olive and deep grey-green leaves and no bright emerald green'
# laterite and old brick drift to pink on a magenta ground, and pink is keyed away with it
RED = 'the laterite dark rust-brown and deep orange-ochre and the brick burnt orange-brown, never pink and never rose'
# a block sheet of laterite alone leaves the brick out, so no brick comes into its one painting
RUST = 'the laterite dark rust-brown and deep orange-ochre, never pink and never rose'
# the flood is one water all through the mission; code tints it gold on the summit
WATER = 'opaque silty ochre-brown flood water with pale pewter-grey reflections'
# everything keyed stands dry: the flood is its own layer, so it can rise over the picture's foot
DRY = 'standing dry with no water painted round its foot'
# the end of every keyed sheet
NOS = (
    'the deepest shade a deep slate-brown and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no fog, no mist, no rain, no glow, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = 'no fog, no mist, no light rays, no rain, no characters, no birds, no boats, no flags, no signs, no pink, no purple, no black areas, no text'
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
BS = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
BODY = (
    'no water, no splash, no rain, no mist, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
LEAF = 'plain with no figures and no faces, any carving only leaf scrolls and lotus petals'

# the end of a sheet that names its zone's palette, which says the deepest shade itself
NOS_END = NOS.split(', ', 1)[1]

# one palette a zone: the block sheet and every other job that joins the zone's ground name it word
# for word, so what is cut from different paintings still sits together; neighbours differ clearly
PAL_FIELDS = 'grey-brown clay, olive-brown silt, pale straw and rice-green, the deepest shade a deep grey-green and not black'
PAL_VILLAGE = 'silver-brown timber, pale driftwood grey, straw tan and dark rope tan, the deepest shade a deep slate blue-green and not black'
PAL_FOOT = 'dark rust-brown, deep orange-ochre, wet orange and olive moss green, the deepest shade a deep olive-brown and not black'
PAL_CAVE = 'grey-brown rock, pale cream flowstone, rust-orange stain and warm umber, the deepest shade a deep umber and not black'
PAL_TERRACE = 'burnt orange-brown brick, dark rust-brown laterite, grey-buff sandstone, pale grey lichen and olive moss green, the deepest shade a deep slate-green and not black'
PAL_SUMMIT = 'dark rust-brown laterite, grey-buff sandstone, bright gold on the left edges and olive moss green, the deepest shade a deep slate-blue and not black'

# `mat` and `grid` stay because the zone's landmark pieces still use those words for its stone
ZONES = {
    'fields': {
        'light': L_FIELDS,
        'pal': PAL_FIELDS,
        'place': 'a rice-field dike in a monsoon flood',
        'ground': 'packed wet rice-field clay',
        'rim': 'a thick soft bumpy rim of darker olive-brown clay clods bound with grass roots',
        'fill': 'grey-brown clay in soft level bands with short pale straw stalks, small snail shells and thin rice roots pressed into it',
        'one_size': 'the clods, the bands and the straw specks',
        'lip': 'a low thick mat of wet rice-green grass and young rice shoots on a thin crust of trodden clay, hanging a few pixels down its front, with small puddles and a few fallen straw stalks in it',
        'fringe': 'hanging rice roots, trailing grass, thin pale tree roots and short teeth of wet clay of different lengths, with small water drops on the tips',
        'extra': f'{GREEN}, ',
    },
    # a deck on posts is no solid ground: its block is a closed bay of the under-house and its frame
    # is the open bay, whose top beam and two posts are the deck with the flood showing under it
    'village': {
        'light': L_VILLAGE,
        'pal': PAL_VILLAGE,
        'place': 'the timber under the decks of a Khmer stilt village',
        'rimmed': 'the beam',
        'block': 'one big solid square bay of an under-house store, as wide as it is tall, with a rim of one heavy squared weathered beam pegged at the joints all the way round it, the same on all four sides, its four corners worn round like a worn pebble, and its whole inside filled evenly with stout upright round posts of one size standing close before a plain weathered plank wall, with no big feature in the middle',
        'frame': 'beside it a square open bay of the same timber, the same size as the solid bay: the same heavy beam along its top and along its bottom and one stout round post down each side, each a quarter as thick as the bay is wide, round a square opening of flat magenta with nothing in it',
        'bar': 'a flat level plank walkway of the same timber three times as wide as it is tall, with the same beam all round it',
        'single': 'one small single block of a squared log, a third as wide as the big bay, its corners worn round',
        'one_size': 'the planks, the posts and the beams',
        'lip': 'a deck floor seen edge-on, thick worn wet planks laid crosswise with their rounded ends in one level row hanging a few pixels down the front, with small puddles and a few fallen palm-thatch straws on them',
        'fringe': 'the ends of round floor joists, and hanging from them on short cords dried gourds, a bunch of dried fish, a coil of rope, two wooden paddles slung level and a small lidded clay pot, with small water drops on the tips',
        'extra': 'no bright emerald green, ',
    },
    'foot': {
        'light': L_FOOT,
        'pal': PAL_FOOT,
        'place': 'an old laterite quarry cut on a hillside',
        'ground': 'wet cut laterite',
        'rim': 'a thick chunky bumpy rim of worn rounded laterite lumps, a shade brighter orange-ochre than the inside',
        'fill': 'small square cut laterite blocks of one size in level courses with tight joints, pitted all over with small worm holes, with old chisel grooves',
        'one_size': 'the cut blocks and the worm holes',
        'lip': 'wet orange laterite gravel on a worn rounded laterite edge, with shallow rust-coloured puddles, short tufts of olive grass and a few fallen leaves',
        'fringe': 'broken laterite teeth of different lengths, thin tree roots, a hanging fern and beards of olive moss, wet with small water drops on the tips',
        'extra': f'{RUST}, {GREEN}, ',
    },
    'cave': {
        'light': L_CAVE,
        'pal': PAL_CAVE,
        'place': 'a natural cave inside a small rocky hill',
        'ground': 'water-worn cave rock',
        'rim': 'a thick smooth bumpy rim of pale cream flowstone, rounded like melted wax',
        'fill': 'grey-brown rock in small rounded level layers of one size with thin cream mineral veins, a few rust-orange stains and fine umber cracks that are not black',
        'one_size': 'the rock layers',
        'lip': 'a smooth pale flowstone floor with a rounded dripping front, with shallow clear puddles, pebbles and a few pale cave pearls on it',
        'fringe': 'short blunt stalactites of different lengths, thin pale roots and ribbons of cream flowstone, wet with small water drops on the tips',
        'extra': 'no bright emerald green, ',
        'mat': 'water-worn grey-brown cave rock in rounded level layers with pale cream flowstone streaks, rust-orange mineral stains and fine umber cracks that are not black',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
    },
    'terrace': {
        'light': L_TERRACE,
        'pal': PAL_TERRACE,
        'place': 'an ancient Khmer temple terrace',
        'ground': 'old temple wall',
        'rim': 'a thick chunky rim of big worn dark rust-brown laterite blocks with rounded edges, pale grey lichen on them and olive moss in their joints',
        'fill': 'thin old burnt orange-brown bricks of one size in level courses laid tight without mortar, a few of them paler and a few darker and wet',
        'one_size': 'the bricks and the laterite blocks',
        'lip': 'big worn grey-buff sandstone paving slabs with grass in the joints over a plain rounded moulded front, with shallow puddles and a few wet fallen cream-yellow frangipani flowers on them',
        'fringe': 'broken brick teeth of different lengths in stepped corbel courses, thin tree roots, a trailing creeper and beards of olive moss, wet with small water drops on the tips',
        'extra': f'{RED}, no carving, {GREEN}, ',
        'grid': 'every brick course level and every laterite block the same size on one regular pixel grid',
    },
    # the word block brings a grid of loose laterite blocks on every seed, so the summit's pieces are
    # named as slabs of one stone with no blocks in them
    'summit': {
        'light': L_SUMMIT,
        'pal': PAL_SUMMIT,
        'place': 'the causeway of an ancient Khmer temple platform',
        'rimmed': 'the grey-buff border',
        'block': 'one single large rounded slab of pitted dark rust-brown laterite stone, as wide as it is tall, one solid piece of stone with no gaps and no grooves, only a few faint thin joint lines on its face, round the whole slab one continuous smooth pale grey-buff rounded border, the same on all four sides, with a little olive moss along it, its four corners worn round like a worn pebble, the face of the slab rust-brown and not grey and not blue, evenly pitted all over with small worm holes, with no big feature in the middle',
        'frame': 'beside it a square ring of the same rust-brown laterite stone as the slab, the same size as the slab, one solid unbroken ring with no gaps, its wall one third as thick as the ring is wide round a square hole of flat magenta, with the same smooth pale grey-buff rounded border round its outside and round the hole',
        'bar': 'a flat level bar of the same rust-brown stone, one solid piece three times as wide as it is tall, with the same border all round it',
        'single': 'one small square of the same rust-brown stone, a third as wide as the big slab, one solid piece with the same border all round it',
        'one_size': 'the worm holes',
        'lip': 'a rounded grey-buff sandstone kerb moulding carved with a plain row of lotus petals, every petal the same size, wet and shining, with a few wet leaves and fallen cream-yellow frangipani flowers on it',
        'extra': f'{RUST}, {LEAF}, {GREEN}, ',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def far_layer(scene, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {scene}, flat soft shapes with '
        f'little detail, the uneven top line sits in the upper third of the image, {light}, {extra}no bright emerald '
        f'green, no pink, no purple, no people, no flags, no signs, no fog, no mist, no rain, no text, flat solid '
        f'magenta sky above the skyline, cut off flat along the bottom edge'
    )


# "cut off flat along the bottom edge" gets a dark ground band painted under the skyline, so a far
# layer of the flood says that its water reaches the bottom edge
def flooded_far(scene, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, flat solid magenta sky above the skyline, straight '
        f'side view, {scene}, flat soft shapes with little detail, the uneven top line sits in the upper third of '
        f'the image, everything in level horizontal bands, {light}, {extra}no bright emerald green, no pink, no '
        f'purple, no people, no flags, no signs, no fog, no mist, no rain, no text, the pale flood water reaches '
        f'the bottom edge of the picture, no bank, no ground, no dark band, nothing dark at the bottom'
    )


def mid_layer(where, pieces, look, light):
    return (
        f'pixel art side-scrolling game middle background layer, straight side view, a row of five big things '
        f'{where} standing apart with wide gaps of flat magenta between them, every one whole and complete inside '
        f'the picture and {DRY}: {pieces}, {look} lit by {light}, rich colours, {GREEN}, no pink, no purple, no '
        f'black areas, no people, no flags, no signs, no fog, no mist, no rain, no text, nothing touching the top or '
        f'the sides of the picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
    )


def near_layer(pieces, look, light):
    return (
        f'pixel art side-scrolling game near background layer, straight side view, six separate pieces standing '
        f'apart on one ground line with clear gaps of flat magenta between them, each {DRY}: {pieces}, {look} lit by '
        f'{light}, rich colours, {GREEN}, no pink, no purple, no black areas, no people, no animals, no flags, no '
        f'signs, no fog, no mist, no rain, no glow, no text, flat solid magenta background, the feet cut off flat on '
        f'one line at the bottom'
    )


def front_layer(pieces, shade, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
        f'close to the camera rising from the bottom edge with very wide gaps of flat magenta between them: '
        f'{pieces}, {shade} shapes with {rim} on their left edges, {light}, simple inner detail, solid shapes with '
        f'no holes, no bright emerald green, no pink, no purple, no text, no fog, no mist, no rain, no water, nothing '
        f'in the upper two thirds of the image'
    )


# one painting, so the cells share one palette, one light and one stone size (see "Tile kits" in
# prompts.md); no grid, numbers or labels are asked for, as a picture model would draw them
def block_pieces(words):
    pieces = [
        words.get('block') or (
            f'one big solid square block of {words["ground"]}, as wide as it is tall, with the same rim all the way '
            f'round it on all four sides, {words["rim"]}, its four corners rounded like a worn pebble, and its '
            f'whole inside filled evenly with {words["fill"]}, quiet and low in contrast, with no big feature in the middle'
        ),
        words.get('frame') or (
            'beside it a square frame of the same ground, the same size as the block, a ring whose wall is one '
            'third as thick as the frame is wide round a square hole of flat magenta, with the same rim round '
            'its outside and round the hole'
        ),
        words.get('bar') or (
            'a flat level bar of the same ground three times as wide as it is tall, with the same rim all round it'
        ),
        words.get('single') or (
            'one small single square block of the same ground, a third as wide as the big block, with the same '
            'rim all round it'
        ),
        f'alone on the magenta, one long straight level strip of what lies on top of this ground, '
        f'{words["lip"]}, with a rounded end at each side',
    ]

    if words.get('fringe'):
        pieces.append(
            f'alone on the magenta, one long straight level strip of what hangs under this ground, cut straight '
            f'and flat along its top: {words["fringe"]}'
        )

    return pieces


def tile_blocks(zone):
    words = ZONES[zone]
    pieces = block_pieces(words)
    rimmed = words.get('rimmed', 'the rim')
    strips = 'long strips one above the other' if words.get('fringe') else 'long strip'

    return (
        f'{BS}, the ground of {words["place"]} as {len(pieces)} separate pieces set well apart with wide gaps of '
        f'flat magenta between them, the square and the flat pieces in the upper part of the picture and the '
        f'{strips} along the lower part, every piece in the same colours, the same light '
        f'and the same style: {"; ".join(pieces)}; {rimmed} is the same thickness and has the same rounding on '
        f'every piece, {words["one_size"]} are the same size on every piece, the inside is evenly patterned so that '
        f'it repeats, the sides are straight and the tops are level between the rounded corners, all of it in '
        f'one palette of {words["pal"]}, lit by {words["light"]}, {words["extra"]}nothing standing on any piece, '
        f'no water painted, nothing touching the edges of the picture, {NOS_END}'
    )


BLOCKS_SIZE = 'block 48 × 48 w, frame 64 × 64 w, bar 48 × 16 w, single block 16 × 16 w, strips 16 w tall: one 128 × 128 w atlas'
BLOCKS_CUT = 'see "Tile kits: one block painting, cut 3 × 3": `purekey`, one palette of 24 colours for the whole sheet, each piece cut on a 16 w grid'
BLOCKS_RISK = 'high (every piece must come in one material and one size of stone; a model may add a grid, labels or a scene)'


def blocks_job(zone, use, show, twin):
    return job(f'pd-tile-{zone}-blocks', R16, True, tile_blocks(zone), use, '1.0', BLOCKS_SIZE, BLOCKS_CUT, show, BLOCKS_RISK, twin)


# what a set piece or a dressing sheet says so that it sits on its zone's tiles in the same colours
def joins(zone, what='it joins'):
    return f'weathered into the colours of the ground {what}, {ZONES[zone]["pal"]}'


def dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by '
        f'{words["light"]}, made to sit on ground painted in {words["pal"]}, and in those same colours wherever '
        f'they are earth, stone, timber or leaf, {extra}{GREEN}, {NOS_END}'
    )


# a word of tiles, ground or a foot line under the items gets a patch of ground painted under each one
def loose_dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites, {what}, seen exactly from the side at eye level '
        f'with no top surfaces visible, loose items in two rows set well apart, each small and whole: {pieces}; '
        f'lit by {words["light"]}, in the colours {words["pal"]}, {extra}{GREEN}, each item stands alone on the '
        f'flat magenta, nothing under it, no floor, no ground, no tiles, no squares, no paving, no base, no ground '
        f'patch, no shadow, its bottom a straight cut, {NOS_END}'
    )
