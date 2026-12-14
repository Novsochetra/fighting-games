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
BANS = (
    'no ladders, no flags, no signs, no symbols, no people, '
    'no text, no fog, no mist, no rain, no glow, no light rays, '
    'no pink, no purple, no black areas, clear readable details, dark outlines'
)
NOS = f'the shade deep blue-green and not black, {BANS}'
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

# every ground is one palette, named once here: its colour words stand, word for word, in the ground's
# block sheet and in every other sheet that is laid on that ground, so the pieces agree when they meet
ZONES = {
    'bank': {
        'name': 'the earth bank',
        'light': L_MOAT,
        'palette': 'rust-red, red-brown, warm tan and grass-green, with deep umber-brown as its deepest shade, not black',
        'ground': 'the wet earth bank of a temple moat',
        'rim': 'rounded lumps of pitted laterite bedded in packed earth',
        'fill': 'packed earth with small lumps of pitted laterite, pebbles and thin pale roots',
        'units': 'the lumps and the pebbles',
        'lip': 'a low kerb of pitted laterite blocks under a thick lip of wet grass, with small rain puddles and fallen leaves on it',
        'hang': '',
        'extra': '',
    },
    'cause': {
        'name': 'the causeway',
        'light': L_MOAT,
        'palette': 'pale blue-grey, mid blue-grey, cream, sage and moss-green, with deep blue-green as its deepest shade, not black',
        'ground': 'an old Khmer temple causeway of sandstone after rain',
        'rim': 'big worn sandstone edge stones with moss in their joints',
        'fill': 'small squared sandstone blocks in level courses with fine joints and flecks of lichen',
        'units': 'the stones',
        'lip': 'worn sandstone paving slabs with a rounded moulded lip, small rain puddles, wet leaves and tufts of grass in the joints',
        'hang': 'broken slab ends and stone teeth of different lengths, thin roots, creepers and beards of moss',
        'extra': 'plain stones with no carving, no figures, no faces, ',
    },
    'deck': {
        'name': 'the boardwalk',
        'light': L_FIELD,
        'palette': 'honey-gold, pale straw, amber-brown, yellow-green and tan, with deep olive-brown as its deepest shade, not black',
    },
    'rubble': {
        'name': 'the rubble',
        'light': L_FIELD,
        'palette': 'grey-green, moss-green, olive, ochre and earth-brown, with deep moss-green as its deepest shade, not black',
        'ground': 'a field of fallen temple stones in a wet forest',
        'rim': 'tumbled sandstone blocks lying at small odd angles under cushions of moss',
        'fill': 'small tumbled sandstone blocks jammed tight together with earth, leaf litter and thin roots between them',
        'units': 'the stones',
        'lip': 'a ragged lip of moss, leaf litter and small ferns with rain puddles and a few ochre leaves',
        'hang': 'block corners and stone teeth of different lengths, hanging roots, fern fronds and beards of moss',
        'extra': 'plain stones with no carving, no figures, no faces, ',
    },
    'roof': {
        'name': 'the gallery roofs',
        'light': L_ROOFS,
        'palette': 'pale gold-grey, warm grey, cream, olive and umber, with deep blue-green as its deepest shade, not black',
        'ground': 'the stone roof of an old Khmer temple gallery in the low sun',
        'rim': 'big worn sandstone capping stones with cushions of moss in their joints',
        'fill': 'long sandstone roof stones carved with rows of rounded ridges like roof tiles, in level courses',
        'units': 'the roof stones',
        'lip': 'a roof ridge of worn capping stones with a rounded lip, a few low stumps of broken finials, cushions of moss, rain puddles and fallen leaves',
        'hang': 'stepped corbel stones of different lengths, hanging tree roots, creepers and beards of moss',
        'extra': 'roof stones of stone and not clay tiles, no other carving, no figures, no faces, ',
    },
    'pass': {
        'name': 'the Passages',
        'light': L_PASS,
        'palette': 'pale blue-white, blue-grey, slate-blue, grey-green and dull teal, with deep slate-blue as its deepest shade, not black',
        'ground': 'the floor and the vault of a gallery inside an old Khmer temple',
        'rim': 'big worn damp sandstone edge stones with moss in their joints',
        'fill': 'small squared sandstone wall blocks in level courses with fine joints and damp stains',
        'units': 'the stones',
        'lip': 'worn sandstone paving slabs with a rounded front lip, shallow rain puddles, drifted dry leaves and crumbs of fallen stone',
        'hang': 'stepped corbel stones of different lengths, hanging tree roots, a strand of old rope and beards of moss',
        'extra': 'plain stones with no carving, no figures, no faces, ',
    },
    'heap': {
        'name': 'the heap',
        'light': L_HEAP,
        'palette': 'pale silver-aqua, blue-jade, grey-teal, sea-green and straw, with deep blue-green as its deepest shade, not black',
        'ground': 'the heap of a fallen Khmer temple tower at the blue hour',
        'rim': 'great tumbled sandstone blocks lying at small odd angles',
        'fill': 'small tumbled sandstone blocks jammed tight together with dry leaves, thin roots and moss between them',
        'units': 'the stones',
        'lip': 'a ragged lip of moss and dry straw-coloured leaves, with small ferns and rain puddles in the hollows',
        'hang': '',
        'extra': 'plain stones with no carving, no figures, no faces, ',
    },
}
BLOCK_RULES = (
    'every piece in the same colours and the same light, the rim the same thickness and the same rounding on every '
    'piece, {units} the same size on every piece, the fill evenly patterned so it repeats, straight sides and level '
    'tops between the rounded corners, flat magenta between the pieces and nothing touching the edges of the '
    'picture, nothing standing on the pieces'
)
BLOCK_END = (
    'no bright emerald green, no people, no symbols, no text, no fog, no mist, no glow, no light rays, '
    'no pink, no purple, no black areas, clear readable details, dark outlines'
)
BLOCK_CUT = (
    'as "Tile kits: one block painting, cut 3 × 3" says: `purekey`, one palette of 24 colours for the whole sheet, '
    'the pieces found by their shape, sized to 48 × 48, 64 × 64, 48 × 16 and 16 × 16 w, cut on a 16 w grid'
)


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def on_tiles(zone):
    words = ZONES[zone]

    return f'in the colours of the tiles of {words["name"]}, {words["palette"]}'


def tile_blocks(zone):
    words = ZONES[zone]

    count = 'six' if words['hang'] else 'five'
    fringe = ''

    if words['hang']:
        fringe = (
            '; and under it a second long strip of what hangs under this ground, its top edge straight and level: '
            f'{words["hang"]}'
        )

    return (
        f'{TS}, one single painting of the {count} pieces that the ground of {words["ground"]} is cut from, set well '
        f'apart on flat magenta, in one palette of {words["palette"]}: at the upper left one solid square block, as '
        f'wide as it is tall, with a soft rounded rim on all four sides, a bumpy, chunky outline of {words["rim"]}, '
        f'its corners rounded like a worn pebble, its inside filled evenly with {words["fill"]}, quiet and low in contrast, all of one size, '
        f'no big feature in the middle; beside it a square frame of the same ground, one third wider, a ring whose '
        f'wall is a third as thick as the block is wide, with a square hole of flat magenta in its middle and the '
        f'same rim round its outside and round the hole; at the upper right a flat level bar of the same ground, '
        f'three times as wide as it is tall, and under it one small square block a third as wide as the solid '
        f'block, both rimmed all round; across the lower part, alone on the magenta, one long thin level strip of '
        f'what lies along the walkable top: {words["lip"]}, with a rounded end at each side{fringe}; '
        f'{BLOCK_RULES.format(units=words["units"])}, lit by {words["light"]}, {words["extra"]}{BLOCK_END}'
    )


def block_job(zone, text, use, show):
    name = ZONES[zone]['name']

    return job(
        f'bm-tile-{zone}-blocks', R16, True, text, f'{use} (16:9, magenta)', '1.0',
        f'`kit-bm-{zone}.png`: 128 × 128 w, 8 × 8 cells of 16 w', BLOCK_CUT, show,
        'high (every piece must come in one style, with one rim and an even fill)',
        f'all the ground of {name} is cut from this one picture',
    )


def in_palette(zone):
    return f'in the colours {ZONES[zone]["palette"]}'


# "sprites that sit on the terrain tiles" made the model paint a tile or a floor under every item, so
# the items are named alone and the sheet ends by saying there is nothing under them
def dress(zone, what, pieces, extra=''):
    words = ZONES[zone]

    return (
        f'pixel art sheet of separate small set dressing sprites, loose things found in {what}, each item drawn '
        f'alone on flat solid magenta, straight side view, two rows with wide gaps of magenta between the items, each '
        f'small and whole: {pieces}; lit by {words["light"]}, {in_palette(zone)}, {extra}{GREEN}, {BANS}, each item '
        f'stands alone on the flat magenta, nothing under it, no floor, no ground, no tiles, no base, no shadow'
    )


# a thing with a top surface drifts to a view from above and its states come out as copies of the
# first, so the side-on profile is said straight after the subject and each state is its own picture
def states(what, profile, steps, materials, light):
    return (
        f'pixel art sheet of 3 separate game sprites, {what}, seen exactly from the side at eye level, its top '
        f'surface not visible, drawn as a flat edge-on profile: {profile}; three clearly different states, each '
        f'small in its own third of the picture with wide gaps of flat magenta between them, {steps}; each the same '
        f'width with its two ends at the same height, {materials} lit by {light}, {NOS}'
    )
