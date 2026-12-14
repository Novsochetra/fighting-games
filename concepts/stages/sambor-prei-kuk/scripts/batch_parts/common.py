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
BANS = (
    'no ladders, no flags, no signs, no symbols, no inscriptions, no people, no text, no dust clouds, no smoke, '
    'no mist, no light rays, no glow, no pink, no purple, no black areas, clear readable details, dark outlines'
)
NOS = f'the shade deep blue-teal and not black, {BANS}'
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
# a zone's ground colours, said word for word in its block sheet and in every other job that paints
# something of that ground (its dressing, its set pieces, its back wall); neighbours differ clearly
SHADE_PAL = 'with deep blue-teal as the deepest shade and not black'
PAL_FOREST = f'rust-red, warm ochre, grey-brown, dry gold and pale cream, {SHADE_PAL}'
PAL_MOAT = f'dark rust-red, deep red-brown, grey-buff, pale lichen grey and green-brown, {SHADE_PAL}'
PAL_RAVINE = f'bright rust-orange, brick red, tan, pale sand and dry gold, {SHADE_PAL}'
PAL_FIG = f'orange-red, terracotta, pale root grey, moss olive and dry sage, {SHADE_PAL}'
PAL_DIG = f'dark red-brown, umber, weathered grey-brown, dull orange-red and pale root cream, {SHADE_PAL}'
PAL_TERRACE = f'grey-buff, pale cream, sun-bleached orange, orange-red and lichen grey, {SHADE_PAL}'
# the causeway's masonry, for the pieces that stand in the moat beside its tiles
MOAT_MAT = (
    f'{LATERITE} in level courses with fine dark joints, patches of pale grey lichen and a green-brown water '
    'stain along the lowest course'
)
MOAT_BLOCKS = 'every laterite block the same size, square blocks on one regular pixel grid'

# what a zone's one block sheet is painted from: `rim` is the edge all round every piece, `fill` the
# inside, `unit` what must be one size, `lips` what lies along a walkable top (the Ravine has two
# walk surfaces, rim and bed) and `hang` what hangs under an overhang, where the zone has one
ZONES = {
    'forest': {
        'light': L_FOREST, 'pal': PAL_FOREST,
        'ground': 'the red earth of a dry forest floor',
        'rim': 'packed rust-red earth clods and rounded pebbles bound by thick grey-brown tree roots',
        'fill': 'packed rust-red earth with gravel, small pale stones and short level root ends',
        'unit': 'the clods, the stones and the root ends',
        'lips': ['forest floor litter, flat dry orange-brown and yellow leaves with tufts of dry gold grass and small twigs'],
        'hang': 'what hangs under an earth bank, tree roots of different lengths, clods of red earth and dry grass roots',
    },
    'moat': {
        'light': L_MOAT, 'pal': PAL_MOAT,
        'ground': 'the dark laterite masonry of an old causeway',
        'rim': 'worn dark rust-red laterite blocks pitted with small holes, their outer corners weathered round, with pale grey lichen',
        'fill': 'small square dark rust-red laterite blocks pitted with small holes, in level courses with fine joints',
        'unit': 'the laterite blocks',
        'lips': [f'a causeway kerb, {SANDSTONE} kerb slabs with a rounded front lip and dry grass in the joints'],
        'hang': 'what hangs under a broken causeway, laterite teeth of different lengths, grass roots, a creeper and dry moss',
    },
    'ravine': {
        'light': L_RAVINE, 'pal': PAL_RAVINE,
        'ground': 'the natural laterite rock of a dry ravine',
        'rim': 'rough rounded lumps of bright rust-orange laterite rock pitted with small holes',
        'fill': 'rust-orange rock in small rough rounded layers with thin seams of brick red earth and pale sand, with no bricks and no cut blocks',
        'unit': 'the rock lumps and the layers',
        'lips': [
            'a ravine rim, a ragged growth of dry gold grass with loose pebbles',
            'a dry stream bed, pale sand and small rounded tan pebbles with a few flat stones',
        ],
        'hang': 'what hangs under a rock overhang, rock teeth of different lengths, long thick tree roots and dry grass',
    },
    'fig': {
        'light': L_FIG, 'pal': PAL_FIG,
        'ground': 'the old brick platform of a ruined temple under fig trees',
        'rim': 'worn orange-red bricks with rounded outer corners, gripped by thick pale grey fig roots along the edge, with dry moss and no fine net of roots',
        'fill': 'small weathered orange-red and terracotta bricks in level courses with very thin joints',
        'unit': 'the bricks',
        'lips': ['an old brick floor, one course of orange-red paving bricks with thick pale grey fig roots lying flat across it and dry fig leaves'],
        'hang': 'what hangs under a broken brick floor, brick teeth of different lengths, thick pale fig roots and thin aerial roots',
    },
    'dig': {
        'light': L_DIG, 'pal': PAL_DIG,
        'ground': 'the shored earth of a raiders\' dig under an old temple',
        'rim': 'rounded clods of packed dark red-brown earth with the worn round ends of grey-brown shoring timbers among them',
        'fill': 'packed dark red-brown and umber earth with small stones, a few dull orange-red footing bricks and thin pale root hairs',
        'unit': 'the clods, the timber ends and the bricks',
        'lips': ['a raiders\' walkway, rough thick weathered grey-brown planks laid end to end with spilled earth on them'],
        'hang': 'a tunnel roof, the ends of level timber roof beams at even spacing, pale fig roots, root hairs and clods of earth',
    },
    'terrace': {
        'light': L_TERRACE, 'pal': PAL_TERRACE,
        'ground': 'the brick terrace of an old sanctuary',
        'rim': f'{SANDSTONE} edging blocks with rounded outer corners, plain with no carving, with pale lichen',
        'fill': 'small sun-bleached orange and orange-red temple bricks in level courses with very thin joints',
        'unit': 'the bricks and the edging blocks',
        'lips': [f'a terrace floor, big {SANDSTONE} flagstones with a rounded moulded front lip and tufts of dry grass in the joints'],
        'hang': None,
    },
}
BLOCK_RULES = (
    'the rim the same thickness and the same rounding on every piece, {unit} the same size on every piece, the '
    'fill evenly patterned so it repeats, straight sides and level tops between the rounded corners, nothing '
    'standing on the pieces, nothing touching the edges of the picture'
)


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def block_strips(words):
    strips = [f'a long straight level strip, drawn alone, of {lip}, rounded at both ends' for lip in words['lips']]

    if words['hang']:
        strips.append(f'a long straight strip, drawn alone, of {words["hang"]}, flat along its top and ragged below')

    return '; '.join(strips)


# one painting, so the cells share one palette, one light and one stone size (see "Tile kits" in
# prompts.md)
def tile_blocks(zone):
    words = ZONES[zone]

    return (
        f'{TS}, one single painting of the pieces of one ground, {words["ground"]}, set well apart with flat '
        f'magenta between them: a big solid square block, as wide as it is tall, with a soft rounded rim on all '
        f'four sides and its corners rounded like a worn pebble, the rim a bumpy chunky outline of {words["rim"]}, '
        f'the same rim all the way round, the inside filled evenly with {words["fill"]}, quiet and low in contrast, with no big feature in the '
        f'middle; a square ring of the same ground, a little bigger, its wall one third of its width thick round a '
        f'square hole of flat magenta, the same rim round its outside and round the hole; a flat level bar of the '
        f'same ground, three times as wide as it is tall, rimmed all round; one small square block, one third as '
        f'wide as the big block, rimmed all round; below them {block_strips(words)}; every piece in the same '
        f'colours, {words["pal"]}, and in the same light, {words["light"]}, '
        f'{BLOCK_RULES.format(unit=words["unit"])}, no bright emerald green, {BANS}'
    )


BLOCKS_SIZE = (
    'the kit\'s 128 × 128 w atlas: block 48 × 48 w, frame 80 × 80 w, bar 48 × 16 w, single block 16 × 16 w, '
    'each strip 128 w long'
)
BLOCKS_CUT = '`purekey`, `key`, then as "Tile kits: one block painting, cut 3 × 3" says'
BLOCKS_RISK = 'high (five to seven pieces that must agree in one picture, and the frame may come without its hole)'


def blocks_job(zone, use, show, twin):
    return job(f'sp-tile-{zone}-blocks', R16, True, tile_blocks(zone), use, '1.0', BLOCKS_SIZE, BLOCKS_CUT, show,
               BLOCKS_RISK, twin)


def dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by '
        f'{words["light"]}, their earth, stone, brick and wood in the same colours as the tiles they sit on, '
        f'{words["pal"]}, {extra}{LEAF}, {NOS}'
    )


# a word of tiles, floor or a foot line under the items gets a patch of floor painted under each one
def loose_dress(what, pieces, zone, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites, {what}, straight side view, loose items in two '
        f'rows set well apart, each small and whole: {pieces}; lit by {words["light"]}, in the colours '
        f'{words["pal"]}, {extra}{LEAF}, each item stands alone on the flat magenta, nothing under it, no floor, '
        f'no ground, no tiles, no base, no ground patch, no shadow, {NOS}'
    )


def far(what, light):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {what}, the uneven top line sits '
        f'in the upper third of the image, soft flat shapes with little detail, {light}, no bright emerald green, '
        f'no pink, no purple, no flags, no dust clouds, no smoke, no mist, no text, flat solid magenta sky above the '
        f'skyline, cut off flat along the bottom edge'
    )


def mid(where, pieces, materials, light, count='five'):
    return (
        f'pixel art side-scrolling game middle background layer, straight side view, a row of {count} big things '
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
