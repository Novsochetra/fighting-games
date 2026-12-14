# words every Sambor Prei Kuk prompt shares, so the light, the colours and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

SHADE = 'on the right sides and undersides'
L_FOREST = f'low warm gold morning sunlight from the upper left with long cool blue-teal shadows {SHADE}'
L_MOAT = f'clear bright morning sunlight from the upper left with cool teal shadows {SHADE}'
L_RAVINE = f'hard hot late-morning sunlight from the upper left with deep cool blue-teal shadows {SHADE}'
L_FIG = f'soft green-gold leaf-filtered sunlight from the upper left with cool olive-teal shadows {SHADE}'
L_DIG = f'soft warm daylight falling from the upper left with cool teal-brown shadows {SHADE}'
L_TERRACE = f'bright white-gold noon sunlight from high in the upper left with short crisp blue-teal shadows {SHADE}'
L_ALL = f'clear warm sunlight from the upper left with cool blue-teal shadows {SHADE}'

LEAF = 'olive, sage and dry yellow-brown leaves and no bright emerald green'
# what a carving may show: the real temple's reliefs hold figures, ours never do
CARVE = 'carved only with leaf scrolls, lotus petals and tiny tiered palace shapes, no figures, no faces, no inscriptions'
BRICK = 'old weathered orange-red temple brick in level courses with very thin joints'
LATERITE = 'dark rust-red laterite blocks pitted with small holes'
SANDSTONE = 'worn grey-buff sandstone'
# the end of every keyed sheet
NOS = (
    'the shade deep blue-teal and not black, no ladders, no flags, no signs, no symbols, no inscriptions, '
    'no people, no text, no dust clouds, no smoke, no mist, no light rays, no glow, no pink, no purple, '
    'no black areas, clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = (
    'no dust clouds, no smoke, no mist, no light rays, no characters, no birds, no flags, no signs, no pink, '
    'no purple, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
DUST_LIGHT = 'warm pale gold where the sunlight from the upper left touches it and dull red-brown in its hollows'
BODY = (
    'no dust, no smoke, no glow, no light rays, no symbols, no letters, no text, nothing touching the edges '
    'of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
HIDE = (
    'each one a big solid obstacle as tall as a standing man\'s chest and wider than it is tall, a thing a man '
    'can crouch behind and not be seen, solid with no holes to see through'
)
UNITS = 'built from equal square units on one regular pixel grid so pieces fit together'

ZONES = {
    'forest': {
        'light': L_FOREST,
        'mat': 'packed rust-red forest earth with laterite gravel and small pale stones, bound by thick grey-brown tree roots that run level through it',
        'lip': 'a forest floor edge of packed red earth under a litter of dry orange-brown and yellow leaves that hangs a few pixels over the front, with tufts of dry gold grass, small twigs and a few laterite pebbles on it',
        'grid': UNITS,
        'hang': 'tree roots of different lengths hanging down, clods of red earth, dry grass roots, a few loose laterite pebbles and one strand of dry vine',
    },
    'moat': {
        'light': L_MOAT,
        'mat': f'{LATERITE} in level courses with fine dark joints, patches of pale grey lichen and a green-brown water stain along the lowest course',
        'lip': f'a causeway edge of {SANDSTONE} kerb slabs with a rounded front lip that hangs a few pixels over the front, with dry grass in the joints, a few fallen leaves and two small loose bricks on it',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
        'hang': 'broken laterite teeth of different lengths, hanging grass roots, a trailing creeper with small leaves, thin tree roots and beards of dry moss',
    },
    'ravine': {
        'light': L_RAVINE,
        'mat': 'natural rust-orange laterite rock in rough rounded layers with bands of packed red earth and pale sandy seams, pitted with small holes, with tufts of dry grass in the cracks',
        'lip': 'a ravine rim edge of bare pitted laterite rock with a ragged lip of dry gold grass that hangs a few pixels over the front, with loose pebbles, a dry twig and a few fallen leaves on it',
        'grid': UNITS,
        'hang': 'rock teeth of different lengths, long tree roots hanging in thick strands, clods of red earth, dry grass and a few loose stones',
    },
    'fig': {
        'light': L_FIG,
        'mat': f'{BRICK}, split by thick pale grey strangler fig roots that run across and down it, with dark lichen stains and dry moss',
        'lip': 'a floor edge of old orange-red brick paving with a few bricks lifted at their corners, the front course hanging a few pixels over the front, with pale grey fig roots lying flat across it, dry fig leaves, brick crumbs and small dry ferns on it',
        'grid': 'every brick the same size in level courses on one regular pixel grid',
        'hang': 'broken brick teeth of different lengths, thick pale fig roots and thin aerial roots hanging down, dry leaves caught in them and a few loose bricks',
    },
    'dig': {
        'light': L_DIG,
        'mat': 'packed dark red-brown earth held back by rough timber shoring planks between upright posts, with courses of old orange-red brick footing showing in places and thin pale roots',
        'lip': 'a tunnel floor edge of trodden red-brown earth with a walkway of rough thick planks laid along it, the plank ends hanging a few pixels over the front, with spilled earth, two loose bricks and small stones on it',
        'grid': 'every plank and every brick course level and the same size on one regular pixel grid',
        'hang': 'broken timber ends, pale fig roots and fine root hairs hanging down, clods of earth, a few loose bricks and one frayed rope end',
    },
    'terrace': {
        'light': L_TERRACE,
        'mat': f'{BRICK}, with one band of carved lotus-petal moulding, pale lichen and sun-bleached patches',
        'lip': f'a terrace floor edge of big {SANDSTONE} flagstones with a rounded moulded front lip that hangs a few pixels over the front, with dry leaves, tufts of dry grass in the joints and a few brick crumbs on it',
        'grid': 'every brick course level and every moulding the same size on one regular pixel grid',
        'hang': 'broken brick teeth of different lengths, a snapped sandstone slab end, dry grass roots, one pale fig root and a trailing dry creeper',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


# `lip` names a second walk surface of the same zone (the ravine's bed under its rim)
def tile_top(zone, extra='', lip=None):
    words = {**ZONES[zone], **({'lip': lip} if lip else {})}

    return (
        f'{TS}, one long top-edge terrain strip that runs perfectly level across the full width from the left edge '
        f'to the right edge of the picture, as a band across the middle of the picture with flat magenta above it '
        f'and below it: the walkable top line is one straight level line, on it {words["lip"]}, and under the lip two '
        f'courses of {words["mat"]}, {words["grid"]}, the band is cut off straight and flat along its bottom so more tiles '
        f'can go under it, the same all along so its left end matches its right end and it tiles sideways with a '
        f'seamless edge, lit by {words["light"]}, {extra}nothing standing on it, no plants taller than the grass, {LEAF}, {NOS}'
    )


def tile_caps(zone, edge):
    words = ZONES[zone]

    return (
        f'{TS}, 2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat magenta '
        f'between them: on the left a left end cap whose outer side is its left side, on the right a right end cap '
        f'whose outer side is its right side, each three blocks wide and four blocks tall with a straight level '
        f'walkable top line and on it {words["lip"]}, each made of {words["mat"]}, {words["grid"]}, the outer side of each is '
        f'{edge}, the inner side and the bottom of each are cut off perfectly straight and flat so it joins the next '
        f'tile, the left cap\'s outer face is sunlit and the right cap\'s outer face is in deep blue-teal shade, lit by '
        f'{words["light"]}, flat magenta open air beyond each outer side, {LEAF}, {NOS}'
    )


def tile_under(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long underside strip of an overhanging terrain mass that runs level across the full width from '
        f'the left edge to the right edge of the picture, as a band across the upper half of the picture with flat '
        f'magenta below it: its top is cut off perfectly straight and flat so it joins the next tile because it '
        f'hangs under other tiles, one course of {words["mat"]}, {words["grid"]}, and below that a ragged broken underside '
        f'hanging down: {words["hang"]}, {extra}the same all along so its left end matches its right end and it tiles '
        f'sideways with a seamless edge, lit by {words["light"]}, the sunlight catching the left side of every hanging '
        f'tooth and root, the underside itself in deep blue-teal shade, no falling water, {LEAF}, {NOS}'
    )


def tile_steps(zone, pieces, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, solid underneath down to one flat foot line, the two sides and the bottom of '
        f'each piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers '
        f'look left and are sunlit, {extra}{LEAF}, {NOS}'
    )


def tile_ledges(zone, what, under):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line and on it {words["lip"]}, and {under}, the two ends of each piece broken and rounded, {words["grid"]}, lit by '
        f'{words["light"]}, flat magenta all around each piece, {LEAF}, {NOS}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, {NOS}'
    )


def tile_fill(what, light_words, bans):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, {light_words}, mid-bright '
        f'all over with no dark areas, flat and even all over so it tiles up and down and sideways with seamless '
        f'edges, {bans}, no figures, no faces, no sky, no water, no characters, no dust clouds, no pink, no purple, '
        f'no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{LEAF}, {NOS}'
    )


def far(what, light):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {what}, the uneven top line sits '
        f'in the upper third of the image, soft flat shapes with little detail, {light}, no bright emerald green, '
        f'no pink, no purple, no flags, no dust clouds, no smoke, no mist, no text, flat solid magenta sky above the '
        f'skyline, cut off flat along the bottom edge'
    )


def mid(where, pieces, materials, light):
    return (
        f'pixel art side-scrolling game middle background layer, straight side view, a row of five big things '
        f'{where} standing apart with wide gaps of flat magenta between them, every one whole and complete inside '
        f'the picture: {pieces}, {materials} lit by {light}, rich colours, {LEAF}, no pink, no purple, no black '
        f'areas, no people, no figures, no faces, no flags, no signs, no dust clouds, no smoke, no mist, no text, '
        f'nothing touching the top or the sides of the picture, flat solid magenta background, the feet cut off '
        f'flat on one line at the bottom'
    )


def near(pieces, materials, light):
    return (
        f'pixel art side-scrolling game near background layer, straight side view, six separate pieces standing '
        f'apart on one ground line with clear gaps of flat magenta between them: {pieces}, {materials} lit by '
        f'{light}, rich colours, {LEAF}, no pink, no purple, no black areas, no people, no figures, no faces, '
        f'no animals, no flags, no signs, no dust clouds, no smoke, no mist, no glow, no text, flat solid magenta '
        f'background, the feet cut off flat on one line at the bottom'
    )


def front(pieces, dark, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
        f'close to the camera rising from the bottom edge with very wide gaps of flat magenta between them: '
        f'{pieces}, {dark} shapes with a thin {rim} rim of light on their left edges, {light}, simple inner detail, '
        f'solid shapes with no holes, no bright emerald green, no pink, no purple, no black areas, no text, '
        f'no dust clouds, no mist, nothing in the upper two thirds of the image'
    )


def obstacles(count, where, pieces, materials, light, extra=''):
    return (
        f'pixel art sheet of {count} separate large game obstacle sprites {where}, straight side view, in one row '
        f'standing apart, each on its own flat foot line, {HIDE}: {pieces}; {materials} lit by {light}, '
        f'{extra}{LEAF}, {NOS}'
    )


def states(what, steps, materials, light, extra=''):
    return (
        f'pixel art sheet of separate game sprites, straight side view at eye level, {what} from left to right: '
        f'{steps}; {materials} lit by {light}, {extra}{NOS}'
    )
