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
# a block sheet is not called a tileset: a model that reads the word draws the grid, and the cutter finds it
BLOCK_VIEW = (
    'pixel art terrain pieces for a side-scrolling platform game, straight side view at eye level, '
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

# each zone's ground is one palette, said word for word in its block sheet and in every kept piece
# that sits on the tiles; neighbours differ: ochre and green, rust and red-brown, terracotta with
# grey and olive, terracotta with gold and cream
PAL_ROAD = 'red-ochre, warm tan, straw-gold, dew-wet olive green and bottle green, the deepest shade a deep umber-brown and not black'
PAL_WAY = 'rust-orange, dark red-brown, terracotta, apricot and dry sage green, the deepest shade a dark red-brown umber and not black'
PAL_COURT = 'fired terracotta, burnt orange, apricot, charcoal-grey and olive, the deepest shade a deep red-brown umber and not black'
PAL_ARENA = 'fired terracotta, burnt orange, bright apricot, pale gold and cream sand, the deepest shade a deep red-brown umber and not black'
OWN_TIMBER = ', beside the grey-brown, golden-tan and pale hemp of its own timber, bamboo and rope'
OWN_THINGS = ', beside the plain colours of their own timber, clay and iron'
NO_FIGURES = 'no figures, no faces and no animals in the carving, '

ZONES = {
    'road': {
        'light': L_ROAD,
        'pal': PAL_ROAD,
        'rim': 'a thick chunky rim of rounded earth clods and half-buried rounded stones bound with fine grass roots',
        'fill': 'packed red-ochre earth in rough level layers with bands of small rounded gravel and a few thin pale roots, warm tan in the light and umber in the cracks, the reds of it ' + RED,
        'units': 'clods and stones',
        'lip': 'what lies along the top of a cart road: a thick soft band of dew-wet grass and moss whose blades hang a few pixels down over its front, with wisps of rice straw, two small fallen palm fronds and a few small stones lying in it, no plant taller than the grass',
        'hang': 'what hangs under the earth: hanging grass roots, thin pale palm roots, a few small earth clods and one trailing creeper with small leaves, of different lengths',
        'end': GREEN + ', ',
    },
    'way': {
        'light': L_WAY,
        'pal': PAL_WAY,
        'rim': 'a thick rim of big rounded worn laterite kerb stones, each a bumpy rounded lump pitted with small holes',
        'fill': 'small ' + LATERITE + ', laid in level courses with dry grass in a few joints, the reds of it ' + RED,
        'units': 'laterite blocks',
        'lip': 'what lies along the top of an old causeway: one level row of long worn kerb stones of terracotta sandstone with softly rounded tops and a rounded lip that hangs a few pixels over the front, with dry leaves, small twigs and short tufts of dry grass in the joints, no plant taller than the grass',
        'hang': 'what hangs under the stone: beards of dry sage moss, hanging dry grass, thin tree roots and a few small broken laterite teeth, of different lengths',
        'end': GREEN + ', ',
    },
    'court': {
        'light': L_COURT,
        'pal': PAL_COURT,
        'rim': 'a thick rounded roll moulding of worn sandstone, a little uneven, with one row of small rounded lotus petals cut into it',
        'fill': 'small smooth close-fitted blocks of ' + STONE + ', laid in level courses with hairline joints',
        'units': 'stone blocks',
        'lip': 'what lies along the top of a temple court floor: one level course of big smooth sandstone flagstones with a softly rounded moulded lip that hangs a few pixels over the front, with dry leaves, a little pale sand and small tufts of grass in the joints, no plant taller than the grass',
        'hang': 'what hangs under an old stone lintel: beards of dry olive moss, thin roots and one short hanging creeper, of different lengths',
        'end': NO_FIGURES + GREEN + ', ',
    },
    'arena': {
        'light': L_ARENA,
        'pal': PAL_ARENA,
        'rim': 'a deep rounded moulding of smooth sandstone, two rolls of stone with one row of small rounded lotus petals between them',
        'fill': 'large square close-fitted slabs of ' + STONE + ', the lichen and the moss only thin traces on a floor swept clean, with pale cream sand in the hairline joints',
        'units': 'stone slabs',
        'lip': 'what lies along the top of a raised temple platform: one level course of big smooth sandstone flagstones with a deep rounded moulded lip that hangs a few pixels over the front, with a little pale cream sand and a few dry leaves on it, nothing growing on it',
        'end': NO_FIGURES + 'no bright emerald green, ',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def block_pieces(words):
    pieces = [
        f'one solid square block of this ground exactly as wide as it is tall, with a soft rounded rim with a bumpy '
        f'outline all the way round it, {words["rim"]}, the same rim along its top, its bottom, its left side and '
        f'its right side, its four corners rounded like a worn pebble, and its whole inside filled evenly with '
        f'{words["fill"]}, quiet and low in contrast, with no big feature in the middle',
        'one square frame of the same ground a little bigger than the block, a square ring whose wall is one third '
        'as thick as the frame is wide, with a square hole of flat magenta in its middle, the same rim round its '
        'outside and round the hole, its four outside corners and its four inside corners all rounded',
        'one flat level bar of the same ground three times as wide as it is tall, with the same rim all the way '
        'round it',
        'one small single square block of the same ground a third as wide as the first block, with the same rim '
        'all the way round it',
        f'one long straight level strip, drawn alone on the magenta, of {words["lip"]}, with a rounded end at its '
        f'left and a rounded end at its right',
    ]

    if 'hang' in words:
        pieces.append(
            f'one more long straight strip, drawn alone on the magenta, of {words["hang"]}, cut off straight and '
            f'flat along its top'
        )

    return pieces


# the whole ground of a zone as one painting: a rounded block that cuts 3 x 3, a frame for the inner
# corners, a bar for the ledges, a single block, the lip that lies along every top and, where the
# zone has overhangs, the fringe that hangs under them
def tile_blocks(zone):
    words = ZONES[zone]
    pieces = block_pieces(words)
    strips = 'strip' if len(pieces) == 5 else 'two strips one under the other'

    return (
        f'{BLOCK_VIEW}, the building pieces of one kind of ground as one single painting, {len(pieces)} separate pieces '
        f'set well apart with wide gaps of flat magenta between them, the block, the frame, the bar and the small '
        f'block side by side in the upper part of the picture and the {strips} across the lower part: '
        f'{"; ".join(pieces)}; every piece is painted together in the same colours, {words["pal"]}, and in the same '
        f'light, the rim is the same thickness and has the same rounding on every piece, the {words["units"]} are '
        f'the same size on every piece, the filling is evenly patterned so that it repeats, every side is straight '
        f'and every top is level between the rounded corners, lit by {words["light"]}, the left side of every piece '
        f'bright and the right side of every piece in shade, flat magenta between the pieces and in the hole of the '
        f'frame, nothing touching the edges of the picture, nothing standing on the pieces, {words["end"]}{NOS}'
    )


def blocks_job(zone, where, show, why):
    hang = ', F 16 w tall' if 'hang' in ZONES[zone] else ''
    count = 'six' if hang else 'five'

    return job(
        f'bs-tile-{zone}-blocks', R16, True, tile_blocks(zone),
        f'the whole ground of {where}, one painting: every cell of the kit `bs-{zone}` is cut from it (16:9, magenta)',
        '1.0', f'A 48 × 48 w, B 64 × 64 w, C 48 × 16 w, D 16 × 16 w, E 16 w tall{hang}; the kit atlas is 128 × 128 w',
        'as "Tile kits: one block painting, cut 3 × 3" says; of the two seeds keep the one whose pieces agree best',
        show,
        f'high ({count} pieces of one ground on one sheet: the rim and the stones must be the same on all of them)',
        why,
    )


# a kept piece names its zone's palette word for word, so it sits on the block tiles in their colours
def on_tiles(zone, own=''):
    return f'in the same colours as the ground tiles beside it, {ZONES[zone]["pal"]}{own}'


def tile_ledges(zone, pieces, own=''):
    what, top, under, grid = pieces

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line {top}, and {under}, {grid}, lit by {ZONES[zone]["light"]}, {on_tiles(zone, own)}, flat magenta all '
        f'around each piece, {GREEN}, {NOS}'
    )


def dress(zone, what, pieces, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by '
        f'{ZONES[zone]["light"]}, every piece {on_tiles(zone, OWN_THINGS)}, {extra}{GREEN}, {NOS}'
    )


def front(pieces, rim, light, where='nothing in the upper two thirds of the image'):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
        f'close to the camera with very wide gaps of flat magenta between them: {pieces}, dark umber and deep olive '
        f'shapes with a thin {rim} rim of light on their left edges, {light}, {FRONT_END}, {where}'
    )
