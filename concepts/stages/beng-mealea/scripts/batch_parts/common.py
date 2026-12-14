# words every Beng Mealea prompt shares, so the light, the colours and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

L_MOAT = 'clear rain-washed green-gold morning sunlight from the upper left with cool jade-green shadows on the right sides and undersides'
L_FIELD = 'soft leaf-filtered green-gold forest daylight from the upper left with deep moss-green shadows on the right sides and undersides'
L_ROOFS = 'warm gold late-afternoon sunlight from the upper left with cool blue-green shadows on the right sides and undersides'
L_PASS = 'cool pale blue-white daylight falling from the upper left through gaps overhead with slate-blue shadows on the right sides and undersides, mid-bright and not dark'
L_HEAP = 'pale blue-jade blue-hour light from the upper left with a thin pale silver-aqua rim on the left edges and deep blue-green shadows on the right sides and undersides, mid-bright and not dark'
L_ALL = 'soft green-gold daylight from the upper left with cool jade-green shadows on the right sides and undersides'

GREEN = 'deep green, olive and yellow-green leaves and no bright emerald green'
# the temple is real, so its stones show what the real ones show and nothing that could be a god
CARVE = 'the only carving is leaf scrolls and lotus petals, no figures, no faces'
# the end of every keyed sheet
NOS = (
    'the shade deep blue-green and not black, no ladders, no flags, no signs, no symbols, no people, '
    'no text, no fog, no mist, no rain, no glow, no light rays, '
    'no pink, no purple, no black areas, clear readable details, dark outlines'
)
# the end of every plate that is not keyed
PLATE = (
    'no fog, no mist, no light rays, no rain, no characters, no birds, no flags, no signs, '
    'no pink, no purple, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
MIST_LIGHT = 'pale gold-white where the light from the upper left touches it and soft grey-green in its hollows'
BODY = (
    'no fog, no mist trails, no rain, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
# old timber gives way and new timber holds: the two are told apart by colour alone, so every
# prompt that shows timber says which of the two it is in these words
OLD_WOOD = 'old silver-grey weathered timber, cracked and furred with pale lichen and green moss'
NEW_WOOD = 'new honey-gold sawn timber and thick yellow-green bamboo poles lashed with tan rattan rope'
STONE = (
    'weathered blue-grey sandstone of an old Khmer temple with fine dark blue-green joints, pale cream and '
    'sage lichen patches and deep green moss'
)

ZONES = {
    'bank': {
        'light': L_MOAT,
        'mat': 'packed red-brown earth with lumps of pitted rust-red laterite, pebbles and thin pale roots',
        'lip': 'a bank edge of red-brown earth under a low kerb of pitted rust-red laterite blocks and a thick lip of wet grass that hangs a few pixels over the front, with small rain puddles, fallen leaves and tiny yellow flowers on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'thin roots, trailing grass and a few loose laterite lumps, wet with small water drops clinging to the tips',
    },
    'cause': {
        'light': L_MOAT,
        'mat': 'big squared blue-grey sandstone blocks of an old Khmer temple causeway with fine dark blue-green joints, pale cream and sage lichen patches and deep green moss in the joints',
        'lip': 'a causeway edge of big worn sandstone paving slabs with a rounded moulded stone lip that hangs a few pixels over the front, with small rain puddles, wet fallen leaves, short tufts of grass and tiny ferns in the joints',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
        'hang': 'broken slab ends and stone teeth of different lengths, thin roots, trailing creepers, beards of moss and a few loose stones, wet with small water drops clinging to the tips',
    },
    'deck': {
        'light': L_FIELD,
        'mat': 'new honey-gold sawn timber beams and thick yellow-green bamboo poles lashed with tan rattan rope',
        'lip': 'a boardwalk deck of thick honey-gold planks laid crosswise and seen end-on as a row of square plank ends that stand a few pixels proud of the long beam under them, with wet fallen leaves, a little sawdust and one coil of rope on it',
        'grid': 'every plank end the same size and every post the same width on one regular pixel grid',
        'hang': 'the round ends of joists, two hanging rope ends of different lengths, one lashed bamboo brace and one small unlit clay oil lamp hanging on a cord',
    },
    'rubble': {
        'light': L_FIELD,
        'mat': 'tumbled blue-grey sandstone blocks of a fallen Khmer temple lying at small odd angles and jammed tight together, with dark earth, leaf litter, thin roots and deep green moss packed between them',
        'lip': 'the level tops of fallen sandstone blocks with a ragged lip of moss, leaf litter and small ferns that hangs a few pixels over the front, with rain puddles in the hollows and a few fallen yellow leaves on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'block corners and stone teeth of different lengths, hanging roots, fern fronds, beards of moss and a few loose stones, wet with small water drops clinging to the tips',
    },
    'roof': {
        'light': L_ROOFS,
        'mat': 'the curved stone roof of an old Khmer temple gallery, long blue-grey sandstone roof stones carved with rows of rounded ridges like roof tiles, in level courses, with pale cream lichen, dark rain streaks and deep green moss in the grooves',
        'lip': 'a roof ridge of big worn capping stones with a rounded lip that hangs a few pixels over the front, the low stumps of a few broken ridge finials, cushions of moss, rain puddles, fallen leaves and small ferns on it',
        'grid': 'every roof stone the same size in level courses on one regular pixel grid',
        'hang': 'stepped corbel stones of different lengths, hanging tree roots, trailing creepers and beards of moss, wet with small water drops clinging to the tips',
    },
    'pass': {
        'light': L_PASS,
        'mat': 'blue-grey sandstone wall blocks of an old Khmer temple gallery in level courses with fine dark blue-green joints, damp stains, pale lichen and dark green moss in the joints',
        'lip': 'a gallery floor edge of big worn sandstone paving slabs with a rounded front lip that hangs a few pixels over the front, with shallow rain puddles, drifted dry leaves, crumbs of fallen stone and a thin trickle of water on it',
        'grid': 'every stone block the same size in level courses on one regular pixel grid',
        'hang': 'stepped corbel stones of different lengths, hanging tree roots, a strand of old rope and beards of moss, wet with small water drops clinging to the tips',
    },
    'heap': {
        'light': L_HEAP,
        'mat': 'great tumbled blue-grey sandstone blocks of a fallen Khmer temple tower lying at small odd angles and jammed tight together, with dry leaves, thin roots and deep green moss packed between them',
        'lip': 'the level tops of great fallen sandstone blocks with a ragged lip of moss and dry leaves that hangs a few pixels over the front, with small ferns, one fallen stone carved with lotus petals and rain puddles in the hollows',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'block corners and stone teeth of different lengths, hanging roots, beards of moss and a few loose stones, wet with small water drops clinging to the tips',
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
        f'tile, the outer face of the left cap is bright and the outer face of the right cap is in deep blue-green '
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
        f'sideways with a seamless edge, lit by {words["light"]}, the light catching the left side of every hanging '
        f'piece, the underside itself in deep blue-green shade, no falling water, no streams, {GREEN}, {NOS}'
    )


def tile_steps(zone, pieces, what):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of {words["mat"]}, '
        f'{words["grid"]}, solid {what} underneath down to one flat foot line, the two sides and the bottom of each piece '
        f'cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers look left '
        f'and are bright, {GREEN}, {NOS}'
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


def fill(what, body, light_words, bans):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what} seen straight on, close-up: '
        f'{body}, {light_words}, mid-bright all over with no dark areas, flat and even all over so it tiles up and '
        f'down and sideways with seamless edges, {bans}, no carvings, no figures, no faces, no sky, no water, '
        f'no characters, no fog, no pink, no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {NOS}'
    )


def states(what, steps, materials, light, extra=''):
    return (
        f'pixel art sheet of separate game sprites, straight side view, {what} in three states from left to right: '
        f'{steps}; the same width and the same level top line in all three, {materials} lit by {light}, {extra}{NOS}'
    )
