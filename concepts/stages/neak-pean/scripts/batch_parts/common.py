# words every Neak Pean prompt shares, so the light, the colours and the bans are said the same way
# in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_EDGE = 'soft hazy pale-gold late-morning sunlight from high on the upper left with cool jade-green shadows on the right sides and undersides'
L_BARAY = 'bright hazy silver-gold late-morning sunlight from high on the upper left with cool blue-jade shadows on the right sides and undersides'
L_CAUSE = 'clear warm white-gold late-morning sunlight from high on the upper left with cool teal shadows on the right sides and undersides'
L_POOL = 'warm green-gold sunlight falling through tall trees from high on the upper left with soft olive-teal shadows on the right sides and undersides'
L_DRAIN = 'cool pale aqua daylight falling from openings at the upper left with deep jade-teal shadows on the right sides and undersides'
L_ISLE = 'hard bright white-gold noon sunlight from high on the upper left with short crisp teal-blue shadows on the right sides and undersides'
L_ALL = 'soft warm white-gold daylight from high on the upper left with cool teal shadows on the right sides and undersides'

GREEN = 'olive, sage and deep jade-green leaves and no bright emerald green'
# the end of every keyed sheet
NOS = (
    'the shade deep jade-teal and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no mist, no haze, no glow, no sparkles, no light rays, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = (
    'no mist, no fog, no light rays, no sparkles, no characters, no birds, no boats, no flags, no signs, '
    'no pink, no purple, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
BODY = (
    'no water, no splash, no spray, no mist, no glow, no sparkles, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
# a carved thing in this temple is a plant, a serpent or an animal, never a person
PLAIN = 'carved only with plain lotus petals and leaf scrolls, no human figures, no human faces'

ZONES = {
    'edge': {
        'light': L_EDGE,
        'mat': 'rust-red pitted laterite blocks in level courses with packed red-brown earth in the joints, pale dry grass roots and patches of grey-green lichen',
        'lip': 'a packed red earth path edge with a low lip of dry gold grass and short green reed shoots that hangs a few pixels over the front, with small pebbles, a few fallen leaves and tufts of sedge on it',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
        'hang': 'laterite teeth and broken block ends of different lengths, hanging pale grass roots, trailing creeper stems, a wasp-brown clay swallow nest and a few loose pebbles',
    },
    'cause': {
        'light': L_CAUSE,
        'mat': 'big weathered grey-buff sandstone causeway blocks with fine dark joints, pale grey-green lichen and one dark green water-stain line along the lowest course',
        'lip': 'a worn sandstone paving edge with a rounded moulded lip that hangs a few pixels over the front, with shallow bright puddles, small tufts of sedge, a few water snails and wet leaves on it',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths, hanging strands of water weed, thin pale roots and beards of dark green algae, wet with small water drops clinging to the tips',
    },
    'pool': {
        'light': L_POOL,
        'mat': 'honey-buff sandstone kerb blocks over level courses of rust-red laterite with pale lichen, dark water stains and small ferns in the joints',
        'lip': 'a broad sandstone pool kerb with a rounded lotus-petal moulded lip that hangs a few pixels over the front, with fallen yellow leaves, small puddles, moss cushions and a few fallen tree seeds on it',
        'grid': 'every block the same size in level courses on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, hanging fern fronds, thin tree roots, beards of moss and a few loose stones, damp with small water drops clinging to the tips',
    },
    'drain': {
        'light': L_DRAIN,
        'mat': 'wet dark rust-brown laterite blocks in level courses with green algae in the joints, pale lime streaks and beads of water',
        'lip': 'a drain floor edge of big worn laterite slabs with a rounded front lip that hangs a few pixels over the front, with a wet sheen, pale silt, small pebbles and a few sodden leaves on it',
        'grid': 'every laterite block the same size in level courses on one regular pixel grid',
        'hang': 'corbelled laterite blocks stepping down in two courses, short pale root threads, beards of green algae and a few pale lime drips, wet with small water drops clinging to the tips',
    },
    'isle': {
        'light': L_ISLE,
        'mat': 'pale honey-white sandstone blocks with one carved band of plain lotus petals, thin grey-green lichen and one dark water-stain line along the lowest course',
        'lip': 'a temple terrace paving edge of big pale sandstone slabs with a rounded lotus-petal moulded lip that hangs a few pixels over the front, with shallow bright puddles, a few fallen cream-white flower petals and small tufts of grass in the joints on it',
        'grid': 'every stone block and every moulding the same size on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths, hanging strands of water weed, thin pale roots and beards of dark green algae, wet with small water drops clinging to the tips',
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
        f'seamless edge, lit by {words["light"]}, {extra}nothing standing on it, no plants taller than the grass, no lake painted under it, '
        f'{GREEN}, {NOS}'
    )


def tile_caps(zone, edge):
    words = ZONES[zone]

    return (
        f'{TS}, 2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat magenta '
        f'between them: on the left a left end cap whose outer side is its left side, on the right a right end cap '
        f'whose outer side is its right side, each three blocks wide and four blocks tall with a straight level '
        f'walkable top line and on it {words["lip"]}, each made of {words["mat"]}, {words["grid"]}, the outer side of each is '
        f'{edge}, the inner side and the bottom of each are cut off perfectly straight and flat so it joins the next '
        f'tile, the left cap\'s outer face is bright and the right cap\'s outer face is in deep jade-teal shade, lit by '
        f'{words["light"]}, flat magenta open air beyond each outer side, no lake painted under it, {GREEN}, {NOS}'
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
        f'tooth, the underside itself in deep jade-teal shade, no falling water, no streams, {GREEN}, {NOS}'
    )


def tile_ledges(zone, what, under):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line and on it {words["lip"]}, and {under}, {words["grid"]}, lit by {words["light"]}, flat magenta all around each '
        f'piece, no lake painted under it, {GREEN}, {NOS}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, no lake painted under it, {NOS}'
    )


def tile_steps(zone, pieces, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, solid underneath down to one flat foot line, the two sides and the bottom of each '
        f'piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers look '
        f'left and are bright, {extra}no lake painted under it, {GREEN}, {NOS}'
    )


def fill(what, light, bans):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, equal square units, eight '
        f'across and eight rows, {light} on the top left edge of every block and cool jade-teal on the lower right '
        f'edges, mid-bright all over with no dark areas, flat and even all over so it tiles up and down and sideways '
        f'with seamless edges, {bans}, no figures, no faces, no sky, no water, no characters, no mist, no pink, '
        f'no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )


def far(what, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {what}, flat soft shapes with '
        f'little detail, the uneven top line sits in the upper third of the image, {light}, {extra}no bright emerald '
        f'green, no pink, no purple, no flags, no mist, no haze bands, no sparkles, no text, flat solid magenta sky '
        f'above the skyline, cut off flat along the bottom edge'
    )


def row(layer, count, where, pieces, look, light, extra=''):
    return (
        f'pixel art side-scrolling game {layer} background layer, straight side view, {count} {where} standing apart '
        f'with wide gaps of flat magenta between them, every one whole and complete inside the picture: {pieces}, '
        f'{look} lit by {light}, rich colours, {extra}{GREEN}, no pink, no purple, no black areas, no people, no flags, '
        f'no signs, no mist, no haze, no glow, no sparkles, no text, nothing touching the top or the sides of the '
        f'picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
    )


def front(pieces, tone, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close '
        f'to the camera rising from the bottom edge with very wide gaps of flat magenta between them: {pieces}, {tone} '
        f'shapes with a thin pale gold rim of light on their left edges, {light}, simple inner detail, solid shapes '
        f'with no holes, no bright emerald green, no pink, no purple, no text, no mist, no sparkles, nothing in the '
        f'upper two thirds of the image'
    )
