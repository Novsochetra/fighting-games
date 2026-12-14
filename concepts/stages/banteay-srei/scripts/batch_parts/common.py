# words every Banteay Srei prompt shares, so the light, the red stone and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

# the sun rises behind the hero, off the left edge of the screen, and climbs as he goes
L_ROAD = 'the first low peach-gold light of dawn from the left with long deep umber-brown shadows stretching to the right'
L_WAY = 'low golden sunrise light from the left with a bright apricot rim on the left edges and long deep umber-brown shadows stretching to the right'
L_MOAT = 'clear golden early morning sunlight from the left with warm olive-brown shadows on the right sides and undersides'
L_COURT = 'warm golden morning sunlight slanting from the upper left with soft umber-brown shadows on the right sides and undersides'
L_ARENA = 'bright warm morning sunlight from the upper left with a pale gold rim on the left edges and warm umber-brown shadows on the right sides and undersides'
L_ALL = 'warm golden morning sunlight from the left with umber-brown shadows on the right sides and undersides'

# the key reads a pixel as background when its red and its blue both stand over its green, so the
# temple's pink stone is asked for as an orange red, whose blue never passes its green
RED = 'an orange red like fired clay and rust and never a pink, a crimson or a wine red'
STONE = (
    'fine red sandstone the colour of fired terracotta, burnt orange in the light, apricot on the lit edges and '
    'deep red-brown umber in the shade, with charcoal-grey lichen streaks and olive moss in the joints, ' + RED
)
LATERITE = (
    'rough pitted laterite blocks full of small holes like a sponge, rust-orange in the light and dark red-brown '
    'umber in the pits'
)
CARVED = 'carved with fine leaf scrolls, flame-shaped leaves and rows of lotus petals and with no figures, no faces and no animals in the carving'
TIMBER = 'weathered grey-brown timber, golden-tan bamboo and pale hemp rope'

GREEN = 'deep olive, bottle green and sage leaves with a few straw-gold dry ones and no bright emerald green'
# the end of every keyed sheet
NOS = (
    'the shade deep umber-brown and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no mist, no smoke, no glow, no light rays, no pink, no magenta, no crimson, no purple, '
    'no black areas, clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = 'no mist, no fog, no light rays, no characters, no birds, no flags, no signs, no purple, no violet, no black areas, no text'
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
MIST_LIGHT = 'pale peach-white where the light from the left touches it and cool blue-grey in its hollows'
BODY = (
    'no mist, no dust, no glow, no light rays, no motion lines, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no magenta, no crimson, no purple, no black areas, '
    'no ground, no shadow'
)
FRONT_END = (
    'simple inner detail, solid shapes with no holes, no bright emerald green, no pink, no magenta, no purple, '
    'no text, no mist, no smoke'
)

ZONES = {
    'road': {
        'light': L_ROAD,
        'mat': 'packed red-ochre earth with bands of laterite gravel, small stones and thin pale roots, rust-orange in the light and umber in the cracks',
        'lip': 'a cart road edge of packed red earth with two shallow wheel ruts and a thick lip of dew-wet grass that hangs a few pixels over the front, with fallen palm fronds, small stones and wisps of rice straw on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'earth clods and gravel teeth of different lengths, hanging grass roots, thin palm roots and one trailing creeper with small leaves',
    },
    'way': {
        'light': L_WAY,
        'mat': 'big ' + LATERITE + ', laid in level courses with dry grass in a few joints',
        'lip': 'a causeway edge of big worn laterite paving blocks with a rounded kerb of orange-red sandstone that hangs a few pixels over the front, with dry leaves, small twigs and short tufts of grass in the joints on it',
        'grid': 'every block the same size, square blocks on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, hanging dry grass, thin tree roots and beards of dry olive moss',
    },
    'court': {
        'light': L_COURT,
        'mat': 'smooth close-fitted blocks of ' + STONE + ', laid in level courses with hairline joints',
        'lip': 'a temple court floor edge of big smooth orange-red sandstone flagstones over a moulded plinth lip carved with one row of lotus petals that hangs a few pixels over the front, with dry leaves, a little pale sand and small tufts of grass in the joints on it',
        'grid': 'every block and every moulding the same size on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths with carved leaf-scroll edges, one hanging creeper, thin roots and beards of dry olive moss',
    },
    'arena': {
        'light': L_ARENA,
        'mat': 'smooth close-fitted blocks of ' + STONE + ', laid in level courses with hairline joints',
        'lip': 'the floor edge of a raised temple platform, big smooth orange-red sandstone flagstones over a deep moulded base with two rows of carved lotus petals and one band of leaf scrolls that hangs a few pixels over the front, with a little pale sand and a few dry leaves on it',
        'grid': 'every block and every moulding the same size on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths with carved leaf-scroll edges, thin roots and beards of dry olive moss',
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
        f'tile, the left cap outer face is bright and the right cap outer face is in deep umber shade, lit by '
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
        f'sideways with a seamless edge, lit by {words["light"]}, the warm light catching the left side of every hanging '
        f'tooth, the underside itself in deep umber shade, no falling water, {GREEN}, {NOS}'
    )


def tile_steps(zone, pieces, made):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, {made} underneath down to one flat foot line, the two sides and the bottom of '
        f'each piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers '
        f'look left and are bright, no handrail, {GREEN}, {NOS}'
    )


def tile_ledges(light, what, top, under, grid):
    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line {top}, and {under}, {grid}, lit by {light}, flat magenta all around each piece, {GREEN}, {NOS}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, {NOS}'
    )


def fill(what, units, light):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, {units}, {light}, '
        f'mid-bright all over with no dark areas, flat and even all over so it tiles up and down and sideways with '
        f'seamless edges, {RED}, no carvings, no figures, no faces, no sky, no water, no characters, no mist, '
        f'no pink, no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )


def front(pieces, rim, light, where='nothing in the upper two thirds of the image'):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
        f'close to the camera with very wide gaps of flat magenta between them: {pieces}, dark umber and deep olive '
        f'shapes with a thin {rim} rim of light on their left edges, {light}, {FRONT_END}, {where}'
    )
