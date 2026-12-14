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
# the Four Pools' light for a sheet on magenta: the trees of L_POOL get a forest painted behind it
L_POOL_SHEET = 'warm green-gold sunlight from high on the upper left with soft olive-teal shadows on the right sides and undersides'
L_DRAIN = 'cool pale aqua daylight falling from openings at the upper left with deep jade-teal shadows on the right sides and undersides'
L_ISLE = 'hard bright white-gold noon sunlight from high on the upper left with short crisp teal-blue shadows on the right sides and undersides'
L_ALL = 'soft warm white-gold daylight from high on the upper left with cool teal shadows on the right sides and undersides'


# a light that names the sides in shadow got cast shadows painted on the magenta, which a "no shadow"
# at the end did not undo, so a sheet on magenta reworded after review says where its shading lies
def shaded(colour, thing='item'):
    return f'{colour} shading only on the {thing} itself, no cast shadow on the background'


K_EDGE = f'soft hazy pale-gold late-morning sunlight from high on the upper left, {shaded("cool jade-green")}'
K_BARAY = f'bright hazy silver-gold late-morning sunlight from high on the upper left, {shaded("cool blue-jade")}'
K_CAUSE = f'clear warm white-gold late-morning sunlight from high on the upper left, {shaded("cool teal")}'
K_POOL = f'warm green-gold sunlight from high on the upper left, {shaded("soft olive-teal")}'
K_DRAIN = f'cool pale aqua daylight from the upper left, {shaded("deep jade-teal")}'
K_ISLE = f'hard bright white-gold noon sunlight from high on the upper left, {shaded("crisp teal-blue")}'
K_ALL = f'soft warm white-gold daylight from high on the upper left, {shaded("cool teal")}'

GREEN = 'olive, sage and deep jade-green leaves and no bright emerald green'
# the end of every keyed sheet; a sheet that names its zone's ground palette ends with BANS alone,
# as the palette says what its own deepest shade is
SHADE = 'the shade deep jade-teal and not black'
BANS = (
    'no ladders, no flags, no signs, no symbols, no people, '
    'no text, no mist, no haze, no glow, no sparkles, no light rays, no pink, no purple, no black areas, '
    'clear readable details, dark outlines'
)
NOS = f'{SHADE}, {BANS}'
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

# a zone's ground is one palette and one stone size: `palette` is said word for word by the zone's
# block sheet and by every other sheet that sits on its tiles; `rim` is what the rounded outside of
# every block is made of and `mat` what fills it; `lip` lies along every walkable top, `lip2` is a
# second ground of the same zone, `hang` hangs under every overhang; `loose_light` is the zone's light
# for its dressing sheet, where it differs
ZONES = {
    'edge': {
        'light': L_EDGE,
        'palette': 'rust-red, warm red-brown, pale straw-gold, soft sage-green and deep jade-green in the deepest shade, not black',
        'ground': 'the laterite and red earth of an old reservoir dyke',
        'rim': 'worn rust-red laterite stones bedded in packed red-brown earth',
        'mat': 'rust-red pitted laterite blocks in level courses with packed red-brown earth in the joints, pale dry grass roots and patches of grey-green lichen',
        'units': 'the laterite blocks',
        'lip': 'a packed red earth path with a low lip of dry gold grass and short green reed shoots, small pebbles and a few fallen leaves',
        'hang': 'short laterite teeth, hanging pale grass roots, trailing creeper stems and a few loose pebbles',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
    },
    'cause': {
        'light': L_CAUSE,
        'palette': 'cool grey-buff, pale stone-grey, bone-white, wet moss-green and deep teal in the deepest shade, not black',
        'ground': 'the sandstone of an old causeway that stands in a lake',
        'rim': 'big worn grey-buff sandstone edge stones',
        'mat': 'weathered grey-buff sandstone causeway blocks in level courses with fine joints and thin pale grey-green lichen',
        'units': 'the sandstone blocks',
        'lip': 'worn sandstone paving with a rounded moulded front lip, shallow bright puddles, small tufts of sedge and a few wet leaves',
        'lip2': 'the same paving as it lies just under the water of a lake, slick with a skin of wet moss-green algae, with flat strands of water weed, a few small snails and pale silt in the joints',
        'hang': 'short broken sandstone teeth, hanging strands of water weed, thin pale roots and beards of moss-green algae with small water drops on the tips',
    },
    'pool': {
        'light': L_POOL,
        'loose_light': L_POOL_SHEET,
        'palette': 'honey-buff, warm ochre, rust-red, pale silt-grey, olive-green and deep olive-teal in the deepest shade, not black',
        'ground': 'the sandstone kerb and laterite wall of an old temple pool',
        'rim': 'smooth honey-buff sandstone kerb stones',
        'mat': 'rust-red laterite blocks in level courses with pale lichen and small ferns in the joints',
        'units': 'the laterite blocks',
        'lip': 'a broad sandstone pool kerb with a rounded lotus-petal moulded front lip, fallen yellow leaves, small puddles and moss cushions',
        'lip2': 'the floor of a drained pool, pale grey drying silt cracked into small plates, with shallow puddles, small white shells and a few dry brown lotus stalks cut short',
        'hang': 'short broken laterite teeth, hanging fern fronds, thin tree roots and beards of moss with small water drops on the tips',
    },
    'drain': {
        'light': L_DRAIN,
        'palette': 'wet rust-brown, warm umber, pale lime-white, cool aqua-grey, algae-green and deep jade-teal in the deepest shade, not black',
        'ground': 'the wet laterite of an old stone drain under a temple',
        'rim': 'big worn wet rust-brown laterite slabs',
        'mat': 'wet rust-brown pitted laterite blocks in level courses with green algae in the joints, pale lime streaks and beads of water',
        'units': 'the laterite blocks',
        'lip': 'a drain floor of big worn laterite slabs with a rounded front lip, a wet sheen, pale silt, small pebbles and a few sodden leaves',
        'hang': 'corbelled laterite blocks stepping down in two courses, short pale root threads, beards of green algae and pale lime drips with small water drops on the tips',
        'grid': 'every laterite block the same size in level courses on one regular pixel grid',
    },
    'isle': {
        'light': L_ISLE,
        'palette': 'pale honey-white, warm cream, soft gold-buff, light grey-green and deep teal-blue in the deepest shade, not black',
        'ground': 'the pale sandstone of a small island temple\'s terrace',
        'rim': 'smooth pale honey-white sandstone moulding',
        'mat': 'pale honey-white sandstone blocks in level courses with fine joints and thin grey-green lichen',
        'units': 'the sandstone blocks',
        'lip': 'temple terrace paving of big pale sandstone slabs with a rounded lotus-petal moulded front lip, shallow bright puddles, a few fallen cream-white flower petals and small tufts of grass in the joints',
    },
}


# `twin_text` is the `-b` job's own text, for a twin where review passed one seed and not the other: the
# one that failed is reworded and the one that passed keeps the words it was painted from
def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin='', twin_text=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
        'twin_text': twin_text or text,
    }


# what a sheet that sits on a zone's tiles says, so it comes in the colours of the block sheet
def ground_colours(zone):
    return f'in the same colours as the ground tiles, {ZONES[zone]["palette"]}'


def block_strips(words):
    strips = [f'one long thin straight level strip of {words["lip"]}, with a rounded end at each side']

    if 'lip2' in words:
        strips.append(f'a second strip like it, {words["lip2"]}')

    if 'hang' in words:
        strips.append(f'one long thin straight strip that hangs down from a straight flat top edge: {words["hang"]}')

    return strips


# one painting, so the cells share one palette, one light and one stone size (see "Tile kits" in
# prompts.md)
def tile_blocks(zone):
    words = ZONES[zone]

    strips = block_strips(words)
    count = ['five', 'six', 'seven'][len(strips) - 1]
    alone = '; '.join(f'alone on the magenta, {strip}' for strip in strips)
    under = 'the long strip under them' if len(strips) == 1 else 'the long strips under them one above another'

    return (
        f'{TS}, one single painting of {count} separate pieces of the same ground, {words["ground"]}, set well '
        f'apart with wide gaps of flat magenta between them: one solid square block as wide as it is tall, with a '
        f'soft rounded rim of {words["rim"]} on all four sides, its corners rounded like a worn pebble and its '
        f'outline bumpy and chunky, filled evenly inside with {words["mat"]}, quiet and low in contrast, small and repeating with no big '
        f'feature in the middle; one square ring of the same ground a little bigger than the block, its wall one '
        f'third of its width thick, with a square hole of flat magenta in the middle and the same rounded rim round '
        f'the outside and round the hole; one flat level bar of the same ground three times as wide as it is tall, '
        f'rimmed all round; one small square block a third the size of the first, rimmed all round; {alone}; the '
        f'blocks in the upper part of the picture and {under}, every piece in the same colours and the same light, '
        f'{words["palette"]}, the rim the same thickness and the same rounding on every piece, {words["units"]} the '
        f'same size on every piece, the fill evenly patterned so it repeats, straight sides and level tops between '
        f'the rounded corners, lit by {words["light"]}, nothing standing on the pieces, nothing touching the edges '
        f'of the picture, no lake painted under it, {GREEN}, {BANS}'
    )


# "sprites that sit on the terrain tiles" and a foot line for each got a tile or a floor painted under
# every item, so the items are named alone and the sheet ends by saying there is nothing under them
def dress(zone, what, pieces, extra='', light=''):
    words = ZONES[zone]
    light = light or words.get('loose_light', words['light'])

    return (
        f'pixel art sheet of separate small set dressing sprites, loose things from {what}, each item drawn '
        f'alone on flat solid magenta, straight side view, two rows with wide gaps of magenta between the items, each '
        f'small and whole: {pieces}; the stone, the earth and the plants among them in the colours {words["palette"]}, '
        f'lit by {light}, {extra}{GREEN}, {BANS}, each item stands alone on the flat magenta, nothing under it, no '
        f'floor, no ground, no tiles, no base, no shadow'
    )


# a far strip got a lake painted under it and a pale band of hills or haze behind it, so it names no
# water and says the magenta lies above and below it
def far(what, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, one long low band of far '
        f'scenery across the middle of the picture with flat solid magenta above it and below it: {what}, in one '
        f'depth only with nothing behind it, flat soft shapes with little detail, its bottom edge straight and '
        f'level, {light}, {extra}no water, no lake, no reflections, no hills, no mountains, no clouds, no haze '
        f'bands, no glow, no ground strip, no bright emerald green, no pink, no purple, no flags, no mist, no '
        f'sparkles, no text, the whole background one flat even magenta from the top edge to the bottom edge'
    )


def row(layer, count, where, pieces, look, light, extra=''):
    return (
        f'pixel art side-scrolling game {layer} background layer, straight side view, {count} {where} standing apart '
        f'with wide gaps of flat magenta between them, every one whole and complete inside the picture: {pieces}, '
        f'{look} lit by {light}, rich colours, {extra}{GREEN}, no pink, no purple, no black areas, no people, no flags, '
        f'no signs, no mist, no haze, no glow, no sparkles, no text, nothing touching the top or the sides of the '
        f'picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
    )


# a row "with the feet cut off flat on one line" got a ground or water strip painted under it and its
# big trees grew past the top edge, so a row reworded after review is small in the frame and says
# nothing lies under it
def row_apart(layer, count, where, pieces, look, light, extra=''):
    return (
        f'pixel art side-scrolling game {layer} background layer, straight side view, small in the frame, {count} '
        f'{where}, standing far apart with wide gaps of flat magenta between them, no piece touching another, a '
        f'wide margin of flat magenta on all four sides, every one whole and complete inside the picture: '
        f'{pieces}, {look} lit by {light}, rich colours, {extra}{GREEN}, no pink, no purple, no black areas, no '
        f'people, no flags, no signs, no mist, no haze, no glow, no sparkles, no text, nothing under them, no '
        f'ground strip, no water, no ripples, no reflections, no backdrop, flat solid magenta background'
    )


def front(pieces, tone, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close '
        f'to the camera rising from the bottom edge with very wide gaps of flat magenta between them: {pieces}, {tone} '
        f'shapes with a thin pale gold rim of light on their left edges, {light}, simple inner detail, solid shapes '
        f'with no holes, no bright emerald green, no pink, no purple, no text, no mist, no sparkles, nothing in the '
        f'upper two thirds of the image'
    )
