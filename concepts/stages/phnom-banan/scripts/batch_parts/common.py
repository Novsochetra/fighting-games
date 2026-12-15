# words every Phnom Banan prompt shares, so the light, the colours and the bans are said the same way
# in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_RIVER = 'warm clear afternoon sunlight from the upper left with soft olive-green shadows on the right sides and undersides'
L_STAIR = 'low rich late-afternoon gold sunlight from the left with a warm gold edge on the left sides and long cool blue-green shadows on the right sides and undersides'
L_SHRINE = 'cool pale blue-green daylight falling in from the upper left with deep teal-grey shadows on the right sides and undersides, mid-bright and not dark'
L_DEEP = 'faint cool slate-blue light from the upper left with warm umber-brown shadows on the right sides and undersides, mid-bright and not dark'
L_SUMMIT = 'the last low amber light of evening from the left under a deep blue-teal sky, a thin bright amber rim on the left edges and deep blue-teal shadows on the right sides and undersides, mid-bright and not dark'
# on a keyed sheet "daylight falling in" paints the cave round the pieces and "under a deep blue-teal sky"
# paints the sky, and "the left edges" is read as the picture's own edge: these say only how each piece is lit
L_SHRINE_SHEET = 'cool pale blue-green light from the upper left on each piece with deep teal-grey shadows on its right side and underside, mid-bright and not dark'
L_SUMMIT_SHEET = 'the last low warm amber light of evening from the left on each shape, a thin bright amber rim on the left side of each shape and cool shadows on its right side and underside, mid-bright and not dark'
L_ALL = 'soft warm neutral daylight from the upper left with grey-green shadows on the right sides and undersides'

GREEN = 'olive, dry gold-green and deep grey-green leaves and no bright emerald green'
# laterite drifts to pink on a magenta ground, and pink is keyed away with it
RED = 'the laterite dark rust-brown and deep orange-ochre, never pink and never rose'
STONE = 'weathered grey-buff sandstone with pale grey lichen and charcoal rain streaks'
LIME = 'pale cream-grey limestone with ochre and rust-orange mineral stains'
# two waters, each one colour all through the mission
RIVER = 'slow opaque green-brown river water with pale gold glints'
POOL = 'still clear pale teal cave water'
# everything keyed stands dry: the river and the pools are their own layers
DRY = 'standing dry with no water painted round its foot'
# a bat's ears and wing skin drift to pink, and pink is keyed away
BAT = 'dark slate-brown fur and warm umber wing skin, not pure black and never pink'
# the end of every keyed sheet
NOS = (
    'the deepest shade a deep blue-green and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no fog, no mist, no smoke, no glow, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = 'no fog, no mist, no light rays, no smoke, no characters, no birds, no bats, no flags, no signs, no pink, no purple, no black areas, no text'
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
    'no water, no smoke, no dust, no mist, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
LEAF = 'plain with no figures and no faces, any carving only leaf scrolls and lotus petals'

# the end of a sheet that names its zone's palette, which says the deepest shade itself
NOS_END = NOS.split(', ', 1)[1]

# one palette a zone: the block sheet and every other job that joins the zone's ground name it word
# for word, so what is cut from different paintings still sits together; neighbours differ clearly
PAL_BANK = 'ochre-brown clay, tan, pale sand, grey river cobble and dry gold-green grass, the deepest shade a deep olive-green and not black'
PAL_BRIDGE = 'golden-tan bamboo, weathered silver-grey bamboo, pale straw-gold and dark tan rope, the deepest shade a deep olive-brown and not black'
PAL_STAIR = 'dark rust-brown laterite, deep orange-ochre, grey-buff sandstone, pale grey lichen and dry olive moss, the deepest shade a deep blue-green and not black'
PAL_SHRINE = 'pale cream-grey limestone, cream flowstone, ochre and rust-orange stain and pale teal, the deepest shade a deep teal-grey and not black'
PAL_DEEP = 'dark grey-brown rock, pale ochre guano, pale mineral grey and warm umber, the deepest shade a deep umber-brown and not black'
PAL_SUMMIT = 'grey-buff sandstone, dark rust-brown laterite, bright amber on the left edges and slate-blue, the deepest shade a deep blue-teal and not black'

# `mat` and `grid` stay because the zone's landmark pieces still use those words for its stone
ZONES = {
    'bank': {
        'light': L_RIVER,
        'pal': PAL_BANK,
        'place': 'a river bank in the dry season',
        'ground': 'packed river-bank clay',
        'rim': 'a thick soft bumpy rim of rounded clay clods and smooth grey river cobbles bound with pale grass roots',
        'fill': 'ochre-brown river clay in soft level bands with thin bands of pale sand, and small rounded grey cobbles and small white mussel shells of one size pressed into it',
        'one_size': 'the cobbles, the clods and the clay bands',
        'lip': 'a low thick mat of dry gold-green grass on a thin crust of trodden pale sand, hanging a few pixels down its front, with river pebbles, a few mussel shells and small driftwood sticks in it',
        'fringe': 'ragged teeth of dry clay of different lengths, hanging grass roots, thin pale tree roots and a trailing creeper',
        'extra': f'{GREEN}, ',
    },
    # a deck on trestles is no solid ground: its block is a closed bay of a pier and its frame is
    # the open bay, whose top bundle and two pole pairs are the bridge with the river showing under it
    'bridge': {
        'light': L_RIVER,
        'pal': PAL_BRIDGE,
        'subject': 'the bamboo frame of a Khmer river bridge',
        'rimmed': 'the bundle of lashed poles',
        'block': 'one big solid square bay of a bamboo bridge pier, as wide as it is tall, with a rim of one heavy bundle of three thick bamboo poles lashed with dark rope all the way round it, the same on all four sides, its four corners rounded where the bundles are bound together, and its whole inside filled evenly with thick upright bamboo poles of one size standing close side by side with no gaps between them, their joints in level rows, with no big feature in the middle',
        'frame': 'beside it a square open bay of the same bamboo, the same size as the solid bay: the same heavy bundle of three lashed poles along its top and along its bottom and a pair of thick upright poles bound together down each side, each pair a quarter as thick as the bay is wide, round a square opening of flat magenta with nothing in it',
        'bar': 'a flat level bridge span of the same bamboo three times as wide as it is tall, with the same bundle of lashed poles all round it',
        'single': 'one small single square block of bamboo pole ends bound in one bundle, a third as wide as the big bay, its corners rounded',
        'one_size': 'the poles, their joints and the rope lashings',
        'lip': 'a bridge deck seen edge-on, split-bamboo slats laid crosswise with their rounded ends in one level row hanging a few pixels down the front, pale straw-gold and worn grey in the middle, with a coil of rope and a scatter of rice husks on them',
        'fringe': 'the cut ends of round floor poles, and hanging from them on short cords a solid lidded fish basket, two dried gourds, a bunch of dried fish, a coil of rope, a small clay pot and an unlit tin lantern',
        'extra': 'thick poles with no fine lattice, no braces, no rungs, no see-through weaving, no bright emerald green, ',
    },
    'stair': {
        'light': L_STAIR,
        'pal': PAL_STAIR,
        'place': 'an ancient Khmer hill stairway',
        'ground': 'old laterite masonry',
        'rim': 'a thick chunky bumpy rim of big worn rounded laterite blocks, a shade brighter orange-ochre than the inside, with pale grey lichen on them and dry olive moss in their joints',
        'fill': 'small square dark rust-brown laterite blocks of one size in level courses with tight joints, pitted all over with small worm holes',
        'one_size': 'the laterite blocks and their worm holes',
        'lip': 'worn laterite paving over a plain rounded grey-buff sandstone kerb that hangs a few pixels down its front, with dry fallen leaves, fallen cream-yellow frangipani flowers, a little rust-brown dust and small tufts of dry grass in the joints',
        'fringe': 'broken laterite teeth of different lengths, thin tree roots, a hanging fern, a trailing creeper and a few loose stones',
        'extra': f'{RED}, {GREEN}, ',
        'mat': 'the side wall of an ancient Khmer hill stairway: big dark rust-brown laterite blocks pitted with small worm holes in level courses, with pale grey lichen, dry olive moss in the joints and a few thin roots',
        'grid': 'every laterite block the same size on one regular pixel grid',
    },
    'shrine': {
        'light': L_SHRINE_SHEET,
        'pal': PAL_SHRINE,
        'place': 'a pale limestone cave inside a hill',
        'ground': 'water-worn cave limestone',
        'rim': 'a thick smooth rounded rim of pale cream flowstone, clearly paler and smoother than the layered inside, rounded like the lip of a rimstone bowl',
        'fill': 'pale cream-grey limestone in fine thin level strata like the layers of a cliff, with no separate stones, no cobbles and no paving, with thin ochre and rust-orange mineral stains and fine teal-grey cracks that are not black',
        'one_size': 'the rock layers',
        'lip': 'a smooth wet flowstone floor with a rounded pale cream front that hangs a few pixels down, with shallow clear pale teal puddles, low rimstone ridges, pebbles and a few pale cave pearls on it',
        'fringe': 'a row of separate pointed stalactites hanging point down, of very different lengths, with thin straw stalactites, ribbons of cream flowstone and thin pale roots between them, wet with small water drops on the tips',
        'extra': 'no bright emerald green, ',
        'mat': 'pale cream-grey cave limestone in smooth rounded level layers with cream flowstone streaks, ochre and rust-orange mineral stains and fine teal-grey cracks that are not black',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
    },
    'deep': {
        'light': L_DEEP,
        'pal': PAL_DEEP,
        'place': 'a great low cave deep under a limestone hill',
        'ground': 'rough grey-brown cave rock',
        'rim': 'a thick chunky bumpy rim of worn rounded rock lumps, a shade paler than the inside and streaked with pale ochre bat guano',
        'fill': 'mid-bright warm grey-brown rock, only a shade darker than the rim and never black, in small rough level layers of one size that show clearly, with thin pale mineral veins, a few ochre streaks and fine umber cracks that are not black',
        'one_size': 'the rock layers and the lumps of the rim',
        'lip': 'a thick smooth crust of pale ochre bat guano, much paler than the rock, with a rounded front that hangs a few pixels down, with small stones and two fallen stalactite tips lying on it',
        'fringe': 'a row of separate grey-brown stalactites hanging point down, of very different lengths, with thin pale roots and ribbons of ochre flowstone between them, wet with small water drops on the tips',
        'extra': 'no bats, no bright emerald green, ',
    },
    'summit': {
        'light': L_SUMMIT_SHEET,
        'pal': PAL_SUMMIT,
        'place': 'the platform of an ancient Khmer hill-top temple',
        'ground': 'old temple platform masonry',
        'rim': 'a thick smooth rounded rim of worn warm grey-buff sandstone moulding, clearly buff and never slate, with dry grass in its joints',
        'fill': 'big square laterite blocks of one size, clearly dark rust-brown and deep orange-ochre and never slate or teal, in level courses with tight joints, pitted all over with small worm holes, with a little pale grey lichen',
        'one_size': 'the laterite blocks and the stones of the moulding',
        'lip': 'a rounded grey-buff sandstone plinth edge carved with one plain row of big rounded lotus petals, every petal the same size, hanging a few pixels down its front, under a thin line of worn paving with dry grass in the joints, with dry leaves and a few fallen cream-yellow frangipani flowers on it',
        'extra': f'{RED}, slate-blue and blue-teal only in the deepest shadows, {LEAF}, {GREEN}, ',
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
        f'green, no pink, no purple, no people, no flags, no signs, no fog, no mist, no smoke, no text, flat solid '
        f'magenta sky above the skyline, cut off flat along the bottom edge'
    )


# a place named for the row ("on a river bank") and "the feet cut off flat on one line" each get a ground
# strip painted under all five, so the row stands on nothing
def mid_layer(pieces, look, light):
    return (
        f'pixel art side-scrolling game middle background layer, straight side view, five big separate things in a '
        f'row on a flat solid magenta background, standing far apart with wide gaps of flat magenta between them and '
        f'a wide margin of flat magenta at the left and right edges, every one whole and complete inside the picture '
        f'and {DRY}: {pieces}, {look} lit by {light}, rich colours, {GREEN}, the foot of each thing cut off flat with '
        f'nothing under it and nothing between them, no ground strip, no grass strip, no hillside, no bank, no pink, '
        f'no purple, no black areas, no people, no flags, no signs, no fog, no mist, no smoke, no text, nothing '
        f'touching the top or the sides of the picture'
    )


def near_layer(pieces, look, light):
    return (
        f'pixel art side-scrolling game near background layer, straight side view, six separate pieces standing '
        f'apart on one ground line with clear gaps of flat magenta between them, each {DRY}: {pieces}, {look} lit by '
        f'{light}, rich colours, {GREEN}, no pink, no purple, no black areas, no people, no animals, no flags, no '
        f'signs, no fog, no mist, no smoke, no glow, no text, flat solid magenta background, the feet cut off flat on '
        f'one line at the bottom'
    )


def front_layer(pieces, shade, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
        f'close to the camera rising from the bottom edge with very wide gaps of flat magenta between them: '
        f'{pieces}, {shade} shapes with {rim} on their left edges, {light}, simple inner detail, solid shapes with '
        f'no holes, no bright emerald green, no pink, no purple, no text, no fog, no mist, no smoke, no water, nothing '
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
    strips = 'two long strips one above the other' if words.get('fringe') else 'one long strip'
    subject = words.get('subject') or f'the ground of {words["place"]}'

    return (
        f'{BS}, {subject} as {len(pieces)} separate pieces set well apart with wide gaps of '
        f'flat magenta between them, the square and the flat pieces in the upper part of the picture and the '
        f'{strips} along the lower part, every piece in the same colours, the same light and the same style: '
        f'{"; ".join(pieces)}; {rimmed} is the same thickness and has the same rounding on every piece, '
        f'{words["one_size"]} are the same size on every piece, the inside is evenly patterned so that it repeats, '
        f'the sides are straight and the tops are level between the rounded corners, all of it in one palette of '
        f'{words["pal"]}, lit by {words["light"]}, {words["extra"]}nothing standing on any piece, no water painted '
        f'round any piece, nothing touching the edges of the picture, {NOS_END}'
    )


BLOCKS_SIZE = 'block 48 × 48 w, frame 64 × 64 w, bar 48 × 16 w, single block 16 × 16 w, strips 16 w tall: one 128 × 128 w atlas'
BLOCKS_CUT = 'see "Tile kits: one block painting, cut 3 × 3": `purekey`, one palette of 24 colours for the whole sheet, each piece cut on a 16 w grid'
BLOCKS_RISK = 'high (one material, one rim and one stone size on every piece; a model may paint a scene, a grid or labels)'


def blocks_job(zone, use, show, twin):
    return job(f'pb-tile-{zone}-blocks', R16, True, tile_blocks(zone), use, '1.0', BLOCKS_SIZE, BLOCKS_CUT, show, BLOCKS_RISK, twin)


# what a landmark or a set piece says so that it sits on its zone's tiles in the same colours
def joins(zone, what='it joins'):
    return f'weathered into the colours of the ground {what}, {ZONES[zone]["pal"]}'


# what a thing of another stuff says (a sandstone rail on laterite, a timber walk beside rock): it
# takes the ground's colours only where it shares them, and is not turned into the ground's stone
def stands(zone, where='wherever it is the same stone'):
    return f'made to stand on ground painted in {ZONES[zone]["pal"]}, and in those same colours {where}'


# "made to stand on ground painted in …" gets that ground painted under the thing: name the colours alone
def tinted(zone, where='wherever it is the same stone'):
    return f'{where} in the colours {ZONES[zone]["pal"]}'


def dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by '
        f'{words["light"]}, made to sit on ground painted in {words["pal"]}, and in those same colours wherever '
        f'they are earth, stone, timber, bamboo or leaf, {extra}{GREEN}, {NOS_END}'
    )


# "sprites that sit on the terrain tiles of …" and "made to sit on ground painted in …" get a floor painted
# under every item, so the items are named alone
def loose_dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites, {what}, straight side view, loose items in two '
        f'rows set well apart on a flat solid magenta background, each small and whole: {pieces}; lit by '
        f'{words["light"]}, in the colours {words["pal"]}, {extra}{GREEN}, each item stands alone on the flat '
        f'magenta, nothing under it, no floor, no ground, no tiles, no base, no ground patch, no shadow, {NOS_END}'
    )
