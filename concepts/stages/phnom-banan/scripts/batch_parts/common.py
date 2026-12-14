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
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
BODY = (
    'no water, no smoke, no dust, no mist, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
LEAF = 'plain with no figures and no faces, any carving only leaf scrolls and lotus petals'

ZONES = {
    'bank': {
        'light': L_RIVER,
        'mat': 'the face of a river bank: packed ochre-brown river clay in soft level bands with one band of pale sand, rounded grey river cobbles and small mussel shells pressed into it and a row of short driftwood stakes holding its foot',
        'lip': 'a bank top of trodden pale sand and dry ochre clay with a thick lip of dry gold-green grass that hangs a few pixels over the front, with river pebbles, a few mussel shells, small driftwood sticks and bare footprints on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'ragged teeth of dry clay of different lengths, hanging grass roots, thin pale tree roots, a trailing creeper and two small round swallow nest holes',
    },
    'bridge': {
        'light': L_RIVER,
        'mat': 'the frame of a Khmer bamboo river bridge: one heavy bundle of three thick golden-tan bamboo poles lashed with dark rope as the floor beam and under it the tops of thick upright bamboo poles standing in pairs at even spaces with flat magenta between the pairs',
        'lip': 'a bridge deck of split bamboo slats laid crosswise, pale straw-gold and worn grey in the middle, the rounded ends of the slats hanging a few pixels over the front beam, with two loose slats, a coil of rope and a scatter of rice husks on it',
        'grid': 'every slat the same width and every pair of poles the same width and the same distance apart on one regular pixel grid',
        'hang': 'the cut ends of round floor poles, and hanging from them on short cords a solid lidded fish basket, two dried gourds, a bunch of dried fish, a coil of rope, a small clay pot and an unlit tin lantern',
    },
    'stair': {
        'light': L_STAIR,
        'mat': 'the side wall of an ancient Khmer hill stairway: big dark rust-brown laterite blocks pitted with small worm holes in level courses, with pale grey lichen, dry olive moss in the joints and a few thin roots',
        'lip': 'a stair landing floor edge of big worn laterite paving blocks over a plain rounded grey-buff sandstone kerb that hangs a few pixels over the front, with dry fallen leaves, fallen cream-yellow frangipani flowers, a little red dust and small tufts of dry grass in the joints',
        'grid': 'every laterite block the same size on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, thin tree roots, a hanging fern, a trailing creeper and a few loose stones',
    },
    'shrine': {
        'light': L_SHRINE,
        'mat': 'pale cream-grey cave limestone in smooth rounded level layers with cream flowstone streaks, ochre and rust-orange mineral stains and fine teal-grey cracks that are not black',
        'lip': 'a smooth wet flowstone floor edge with a rounded pale cream lip that hangs a few pixels over the front, with shallow clear teal puddles, low rimstone ridges, pebbles and a few pale cave pearls on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'short blunt stalactites of different lengths, thin straw stalactites, ribbons of cream flowstone and thin pale roots, wet with small water drops clinging to the tips',
    },
    'deep': {
        'light': L_DEEP,
        'mat': 'dark grey-brown cave rock in rough level layers with ochre streaks of bat guano, pale mineral veins and fine umber cracks that are not black',
        'lip': 'a rough rock floor edge with a crust of pale ochre-grey bat guano and trodden dust that hangs a few pixels over the front, with small stones, two fallen stalactite tips and boot prints on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'blunt dark stalactites of different lengths, thin pale roots, ribbons of ochre flowstone and three small bats hanging asleep with folded wings, wet with small water drops clinging to the tips',
    },
    'summit': {
        'light': L_SUMMIT,
        'mat': 'the wall of an ancient Khmer temple platform: big dark rust-brown laterite blocks pitted with small worm holes in level courses, with a thin amber light on their left edges, pale grey lichen and dry moss in the joints',
        'lip': 'a platform floor edge of big worn grey-buff sandstone paving slabs with dry grass in the joints over a moulded sandstone plinth edge carved with one plain row of lotus petals that hangs a few pixels over the front, with dry leaves and a few fallen cream-yellow frangipani flowers on it',
        'grid': 'every laterite block the same size and every petal of the moulding the same size on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, thin tree roots, a trailing creeper and beards of dry moss',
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


def mid_layer(where, pieces, look, light):
    return (
        f'pixel art side-scrolling game middle background layer, straight side view, a row of five big things '
        f'{where} standing apart with wide gaps of flat magenta between them, every one whole and complete inside '
        f'the picture and {DRY}: {pieces}, {look} lit by {light}, rich colours, {GREEN}, no pink, no purple, no '
        f'black areas, no people, no flags, no signs, no fog, no mist, no smoke, no text, nothing touching the top or '
        f'the sides of the picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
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


def tile_top(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long top-edge terrain strip that runs perfectly level across the full width from the left edge '
        f'to the right edge of the picture, as a band across the middle of the picture with flat magenta above it '
        f'and below it: the walkable top line is one straight level line, on it {words["lip"]}, and under the lip '
        f'{words["mat"]}, {words["grid"]}, the band is cut off straight and flat along its bottom so more tiles '
        f'can go under it, the same all along so its left end matches its right end and it tiles sideways with a '
        f'seamless edge, lit by {words["light"]}, {extra}nothing standing on it, no plants taller than the grass, '
        f'no standing water under it, {GREEN}, {NOS}'
    )


def tile_caps(zone, edge):
    words = ZONES[zone]

    return (
        f'{TS}, 2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat magenta '
        f'between them: on the left a left end cap whose outer side is its left side, on the right a right end cap '
        f'whose outer side is its right side, each three blocks wide and four blocks tall with a straight level '
        f'walkable top line and on it {words["lip"]}, each made of {words["mat"]}, {words["grid"]}, the outer side of each is '
        f'{edge}, the inner side and the bottom of each are cut off perfectly straight and flat so it joins the next '
        f'tile, the left cap\'s outer face is bright and the right cap\'s outer face is in deep shade, lit by '
        f'{words["light"]}, flat magenta open air beyond each outer side, {GREEN}, {NOS}'
    )


def tile_under(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long underside strip of an overhanging terrain mass that runs level across the full width from '
        f'the left edge to the right edge of the picture, as a band across the upper half of the picture with flat '
        f'magenta below it: its top is cut off perfectly straight and flat so it joins the next tile because it '
        f'hangs under other tiles, one course of {words["mat"]}, {words["grid"]}, and below that a ragged broken underside '
        f'hanging down: {words["hang"]}, {extra}the same all along so its left end matches its right end and it tiles '
        f'sideways with a seamless edge, lit by {words["light"]}, the light catching the left side of every hanging '
        f'piece, the underside itself in deep shade, no falling water, no streams, {GREEN}, {NOS}'
    )


def tile_ledges(zone, what, under):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line and on it {words["lip"]}, and {under}, {words["grid"]}, lit by {words["light"]}, flat magenta all '
        f'around each piece, {GREEN}, {NOS}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, {NOS}'
    )


def tile_steps(zone, pieces):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, solid underneath down to one flat foot line, the two sides and the bottom of '
        f'each piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the '
        f'risers look left and are bright, {GREEN}, {NOS}'
    )


def tile_fill(what, light_words, extra=''):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, equal square units, eight '
        f'across and eight rows, {light_words}, mid-bright all over with no dark areas, flat and even all over so it '
        f'tiles up and down and sideways with seamless edges, {extra}no figures, no faces, no sky, no water, no '
        f'characters, no fog, no pink, no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )
