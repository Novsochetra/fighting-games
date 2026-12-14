# words every Preah Khan prompt shares, so the light, the colours and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_ROAD = 'hot white-gold dry-season afternoon sunlight from the upper right with dusty teal-blue shadows on the left sides and undersides'
L_BARAY = 'low amber-gold late afternoon sunlight from the right with long dusty teal shadows on the left sides and undersides'
L_WALL = 'low orange late afternoon sunlight from the right with a hot gold rim on the right edges and deep dusty teal shadows on the left sides and undersides'
L_GALLERY = 'warm amber sunlight slanting in low from the upper right with cool dusty teal-green shade on the left sides and undersides, mid-bright and not dark'
L_COURT = 'dull copper-orange dust-storm sunlight from the right with a thin hot orange rim on the right edges and deep umber-teal shadows on the left sides and undersides, mid-bright and not dark'
L_ALL = 'warm gold afternoon sunlight from the upper right with dusty teal shadows on the left sides and undersides'

GREEN = 'dusty olive, sage and straw-gold dry leaves and no bright emerald green'
# the end of every keyed sheet
NOS = (
    'the shade deep dusty teal and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no dust clouds, no haze, no smoke, no glow, no light rays, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = (
    'no dust clouds, no smoke, no light rays, no characters, no birds, no flags, no signs, no pink, no purple, '
    'no violet, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
DUST_LIGHT = 'hot pale gold where the low sun from the right shines through it and warm ochre-brown in its hollows'
DUST_END = 'only dust, no sky, no land, no water, no buildings, no trees, no pink, no purple, no outlines, no text'
BODY = (
    'no dust, no dust trails, no motion lines, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
# the temple's own carving, wherever a prompt has a carved stone that is not one of the Garudas
LEAF = 'carved only with leaf scrolls and lotus petals, no figures, no faces'
LATERITE = 'rust-red pitted laterite blocks with small worm holes, ochre dust in the joints and streaks of charcoal-grey lichen'
SANDSTONE = 'weathered grey-buff sandstone blocks with ochre and rust stains, charcoal-grey lichen and thin dry moss in the joints'

ZONES = {
    'road': {
        'light': L_ROAD,
        'mat': f'big {LATERITE} of an old raised road embankment, over packed red-brown earth',
        'lip': 'a road edge of packed rust-red earth and laterite gravel with a low worn laterite kerb lip that hangs a few pixels over the front, with two cart ruts, short tufts of straw-gold dry grass, big fallen dry brown leaves and small stones on it',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, hanging dry tree roots, wisps of straw-gold dead grass, one dead creeper and a few loose stones, dry and dusty',
    },
    'bed': {
        'light': L_BARAY,
        'mat': 'pale grey-tan dried lake mud in level layers with thin darker clay bands, a few small pale shells and dead root threads',
        'lip': 'a surface of dry mud cracked into big curled plates with dark teal-brown cracks between them that hangs a few pixels over the front, with dead reed stubs, two dry lotus seed heads on bent stalks and small tufts of bleached grass on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'dry mud teeth of different lengths, dead root threads and wisps of bleached grass, dry and dusty',
    },
    'wall': {
        'light': L_WALL,
        'mat': f'massive {LATERITE} of an ancient Khmer rampart, with tufts of dry grass in the cracks',
        'lip': 'a wall-walk edge of a rounded grey-buff sandstone coping with a plain moulded lip that hangs a few pixels over the front, with drifts of ochre sand, tufts of straw-gold dry grass, fallen dry leaves and small stones on it',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, two stepped corbel stones, hanging dry roots, a dead creeper and wisps of dead grass, dry and dusty',
    },
    'gallery': {
        'light': L_GALLERY,
        'mat': f'{SANDSTONE} of an old Khmer temple gallery',
        'lip': 'a gallery floor edge of worn sandstone paving slabs over a moulded plinth band of plain lotus petals that hangs a few pixels over the front, with drifts of sand, dry leaves, small fallen stone chips and one tuft of dry grass on it',
        'grid': 'every sandstone block the same size in level courses on one regular pixel grid',
        'hang': 'stepped corbel stones of a broken vault of different lengths, a hanging dry fig root, a dead creeper and two loose stones, dry and dusty',
    },
    'court': {
        'light': L_COURT,
        'mat': f'{SANDSTONE} of an old Khmer temple court',
        'lip': 'a court floor edge of big worn sandstone paving slabs with a rounded laterite kerb lip that hangs a few pixels over the front, with wind-blown ridges of ochre sand, dry leaves and small stone chips on it',
        'grid': 'every sandstone block the same size in level courses on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths, a hanging dry root and two loose stones, dry and dusty',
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
        f'tile, the right cap\'s outer face is bright in the sun and the left cap\'s outer face is in deep dusty teal '
        f'shade, lit by {words["light"]}, flat magenta open air beyond each outer side, {GREEN}, {NOS}'
    )


def tile_under(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long underside strip of an overhanging terrain mass that runs level across the full width from '
        f'the left edge to the right edge of the picture, as a band across the upper half of the picture with flat '
        f'magenta below it: its top is cut off perfectly straight and flat so it joins the next tile because it '
        f'hangs under other tiles, one course of {words["mat"]}, {words["grid"]}, and below that a ragged broken underside '
        f'hanging down: {words["hang"]}, {extra}the same all along so its left end matches its right end and it tiles '
        f'sideways with a seamless edge, lit by {words["light"]}, the warm light catching the right side of every hanging '
        f'tooth, the underside itself in deep dusty teal shade, no water, no drips, {GREEN}, {NOS}'
    )


def tile_steps(zone, pieces):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, solid underneath down to one flat foot line, the two sides and the bottom of each '
        f'piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers look '
        f'left and are in shade and the top edges catch the sun, {GREEN}, {NOS}'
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


def fill(what, light_words, bans):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, {light_words}, mid-bright all '
        f'over with no dark areas, flat and even all over so it tiles up and down and sideways with seamless edges, '
        f'{bans}, no sky, no water, no characters, no dust clouds, no pink, no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )


def layer(depth, what, light, feet=True):
    foot = ', the feet cut off flat on one line at the bottom' if feet else ''

    return (
        f'pixel art side-scrolling game {depth} background layer, straight side view, {what}, lit by {light}, rich '
        f'colours, {GREEN}, no pink, no purple, no black areas, no people, no animals, no flags, no signs, no dust '
        f'clouds, no haze, no smoke, no glow, no text, nothing touching the top or the sides of the picture, flat solid '
        f'magenta background{foot}'
    )


def front(pieces, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close '
        f'to the camera rising from the bottom edge with very wide gaps of flat magenta between them: {pieces}, dark '
        f'umber-teal and slate shapes with a thin {rim} rim of light on their right edges, {light}, simple inner '
        f'detail, solid shapes with no holes, no bright emerald green, no pink, no purple, no text, no dust clouds, '
        f'no haze, nothing in the upper two thirds of the image'
    )
