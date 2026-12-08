# words every Bokor prompt shares, so the light, the colours and the bans are said the same way
# in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_ROAD = 'soft silver-white overcast daylight from the upper left with cool blue-green shadows on the right sides and undersides'
L_HEATH = 'pale grey-silver daylight from the upper left through thin cloud with cool teal-grey shadows on the right sides and undersides'
L_HOTEL = 'cool blue-grey rain-washed daylight from the upper left with deep teal shadows on the right sides and undersides'
L_CELLAR = 'cool pale blue-green daylight falling from the upper left with slate-teal shadows on the right sides and undersides'
L_ROOF = 'clear cold moonlit blue-grey light from the upper left with a pale silver rim on the left edges and blue-teal shadows on the right sides and undersides, mid-bright and not dark'
L_ALL = 'soft cool silver daylight from the upper left with blue-green shadows on the right sides and undersides'

GREEN = 'deep teal-green, grey-green and olive leaves and no bright emerald green'
# the end of every keyed sheet
NOS = (
    'the shade deep teal and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no fog, no mist, no rain, no glow, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = 'no fog, no mist, no light rays, no rain, no characters, no birds, no flags, no signs, no pink, no purple, no black areas, no text'
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
FOG_LIGHT = 'pale silver-white where the light from the upper left touches it and cool blue-grey in its hollows'
BODY = (
    'no fog, no mist trails, no rain, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)

ZONES = {
    'road': {
        'light': L_ROAD,
        'mat': 'old mortared grey stone retaining-wall blocks and wet dark grey-blue mountain rock with fine teal joints, rust-orange lichen patches and thin grey-green moss',
        'lip': 'an old cracked stone-paved road edge with a low mossy kerb lip that hangs a few pixels over the front, with small puddles, wet fallen leaves, short tufts of grey-green grass and tiny ferns on it',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
        'hang': 'rock teeth and short broken stone drips of different lengths, hanging fern fronds, thin tree roots, beards of grey-green moss and a few loose stones, wet and glistening with small water drops clinging to the tips',
    },
    'heath': {
        'light': L_HEATH,
        'mat': 'wet weathered grey-blue hill bedrock in rounded layered slabs with teal cracks, rust-orange and pale grey lichen and cushions of dark moss',
        'lip': 'a thick lip of wet tussock grass, low heath scrub and moss that hangs a few pixels over the front, with small puddles, pebbles and wet leaves on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'rock teeth of different lengths, hanging roots, trailing grass, beards of grey-green moss and two small pitcher plants hanging on thin stems, wet with small water drops clinging to the tips',
    },
    'terrace': {
        'light': L_HOTEL,
        'mat': 'weathered pale grey-green plaster over small red-brown bricks of an old grand hotel, the plaster fallen away in patches to show level brick courses, with dark rain streaks, rust-orange lichen blooms and dark teal moss',
        'lip': 'a terrace floor edge of small square slate-teal and pale grey chequer tiles, a few missing, over a moulded pale stone cornice lip that hangs a few pixels over the front, with shallow puddles, wet leaves and small weeds on it',
        'grid': 'every brick course level and every moulding the same size on one regular pixel grid',
        'hang': 'broken plaster and brick teeth of different lengths, two rusted iron beam ends, a bent iron balcony bracket, a trailing creeper and beards of moss, wet with small water drops clinging to the tips',
    },
    'cellar': {
        'light': L_CELLAR,
        'mat': 'old red-brown and grey cellar brick in level courses with pale grey mortar, damp stains and dark teal moss in the joints',
        'lip': 'a floor edge of big worn grey flagstones with a rounded front lip that hangs a few pixels over the front, with shallow puddles, a thin trickle of water and crumbs of fallen plaster on it',
        'grid': 'every brick the same size in level courses on one regular pixel grid',
        'hang': 'broken brick teeth of different lengths, two rusty pipe ends, thin pale roots, a strand of old cable and beards of moss, wet with small water drops clinging to the tips',
    },
    'roof': {
        'light': L_ROOF,
        'mat': 'weathered pale grey-green plaster over small red-brown bricks of an old grand hotel, the plaster fallen away in patches to show level brick courses, with dark rain streaks, rust-orange lichen blooms and dark teal moss',
        'lip': 'a roof terrace floor edge of square red-brown and slate-grey roof tiles, a few cracked, over a deep moulded pale stone cornice that hangs a few pixels over the front, with shallow puddles, moss cushions and a few fallen slates on it',
        'grid': 'every brick course level and every moulding the same size on one regular pixel grid',
        'hang': 'broken plaster and brick teeth of different lengths, a rusted gutter end, a trailing creeper and beards of moss, wet with small water drops clinging to the tips',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def tile_top(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long top-edge terrain strip that runs perfectly level across the full width from the left edge '
        f'to the right edge of the picture, as a band across the middle of the picture with flat magenta above it '
        f'and below it: the walkable top line is one straight level line, on it {words["lip"]}, and under the lip two '
        f'courses of {words["mat"]}, {words["grid"]}, the band is cut off straight and flat along its bottom so more tiles '
        f'can go under it, the same all along so its left end matches its right end and it tiles sideways with a '
        f'seamless edge, lit by {words["light"]}, {extra}nothing standing on it, no plants taller than the grass, {GREEN}, {NOS}'
    )


def tile_caps(zone, edge):
    words = ZONES[zone]

    return (
        f'{TS}, 2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat magenta '
        f'between them: on the left a left end cap whose outer side is its left side, on the right a right end cap '
        f'whose outer side is its right side, each three blocks wide and four blocks tall with a straight level '
        f'walkable top line and on it {words["lip"]}, each made of {words["mat"]}, {words["grid"]}, the outer side of each is '
        f'{edge}, the inner side and the bottom of each are cut off perfectly straight and flat so it joins the next '
        f'tile, the left cap\'s outer face is bright and the right cap\'s outer face is in deep teal shade, lit by '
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
        f'sideways with a seamless edge, lit by {words["light"]}, the pale light catching the left side of every hanging '
        f'tooth, the underside itself in deep teal shade, no falling water, no streams, {GREEN}, {NOS}'
    )


def tile_ledges(zone, what, under):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line and on it {words["lip"]}, and {under}, the two ends of each piece broken and rounded, {words["grid"]}, lit by '
        f'{words["light"]}, flat magenta all around each piece, {GREEN}, {NOS}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, {NOS}'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )
