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

# a zone's ground is one painting, and these are its colours: the same words stand in its block
# sheet and in every stone job that joins its tiles, so nothing sits on the ground in other colours
PALETTE = {
    'road': 'rust-red laterite, red-brown earth, ochre dust, straw-gold dry grass and deep dusty teal-blue shade, not black',
    'bed': 'pale grey-tan dry mud, chalk-white cracked crust, clay-brown bands, bleached straw and deep dusty teal shade, not black',
    'wall': 'rust-red laterite, grey-buff sandstone, ochre sand, hot orange-gold highlights and deep dusty teal shade, not black',
    'gallery': 'grey-buff sandstone, ochre stains, charcoal-grey lichen, warm amber highlights and cool dusty teal-green shade, not black',
    'court': 'ochre wind-blown sand, grey-buff sandstone, rust-red laterite kerbs, copper-orange highlights and deep umber-teal shade, not black',
}
BAR = 'a flat level bar of the same ground three times as wide as it is tall'
# the block sheets say "border" for the rounded rim of a piece: two of the light sentences already
# say "rim" for a line of light. Colours are left to the palette, so a piece is named by its stuff
ZONES = {
    'road': {
        'light': L_ROAD,
        'border': 'chunky worn laterite cobbles',
        'fill': 'packed earth with small laterite gravel, pebbles and a few thin dry roots',
        'bar': BAR,
        'lip': 'packed earth and laterite gravel with short tufts of dry grass, big fallen dry leaves and small stones',
        'hang': 'dry tree roots of different lengths, small broken laterite teeth and wisps of dead grass',
        'same': 'the cobbles and the gravel',
    },
    'bed': {
        'light': L_BARAY,
        'border': 'thick curled plates of cracked mud crust',
        'fill': 'dried lake mud in thin level layers with clay bands, fine upright cracks and a few small pale shells',
        'bar': BAR,
        'lip': 'dry mud cracked into curled plates with teal-brown cracks between them, dead reed stubs and small tufts of bleached grass',
        'same': 'the mud plates and the mud layers',
    },
    'wall': {
        'light': L_WALL,
        'border': 'worn laterite edge stones',
        'fill': 'square pitted laterite blocks with small worm holes in level courses with thin ochre joints',
        'bar': BAR,
        'lip': 'a rounded sandstone coping with a plain moulded lip, with drifts of sand and short tufts of dry grass',
        'hang': 'stepped corbel stones and broken laterite teeth of different lengths, dry roots and a dead creeper',
        'same': 'the laterite blocks',
    },
    'gallery': {
        'light': L_GALLERY,
        'border': 'worn sandstone edge stones',
        'fill': 'small sandstone blocks in level courses with thin dry moss in the joints',
        'bar': f'{BAR}, a fallen length of stone roof with a front of rounded tile ends,',
        'lip': 'worn paving slabs over a moulded band of plain lotus petals, with drifts of sand and dry leaves',
        'hang': 'a level row of stepped corbel stones, some broken short, and one dry fig root',
        'same': 'the sandstone blocks',
    },
    'court': {
        'light': L_COURT,
        'border': 'worn laterite kerb stones',
        'fill': 'big sandstone paving blocks in level courses with sand packed in every joint',
        'bar': BAR,
        'lip': 'low wind-blown ridges of sand lying over worn paving slabs, with a few dry leaves and stone chips',
        'same': 'the kerb stones and the paving blocks',
    },
}
# the start and the end of every block sheet: `TS` and `NOS` said shorter, as a block sheet has six
# pieces to describe and its palette already names the shade
BLOCK_START = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view, flat with no perspective, '
    'front faces only and no top surfaces'
)
BLOCK_END = (
    'no ladders, no people, no symbols, no text, no dust, no haze, no glow, no bright emerald green, '
    'no pink, no purple, no black areas, clear readable details, dark outlines'
)


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


# the words a stone job says so that it comes in the colours of the ground it joins or stands on
def ground(zone):
    return f'in the same colours as the ground tiles of its zone, {PALETTE[zone]}'


# one painting, so the cells share one palette, one light and one stone size (see "Tile kits" in
# prompts.md)
def tile_blocks(zone):
    words = ZONES[zone]
    hang = words.get('hang')

    count = 'six' if hang else 'five'
    fringe = (
        f'and a long straight strip, drawn alone, of what hangs under it, {hang}, hanging from one level line; '
    ) if hang else ''

    return (
        f'{BLOCK_START}, one single painting of {count} separate pieces of the same ground, set well apart on flat magenta '
        f'and not touching the edges of the picture: a big solid square block as wide as it is tall, with a soft '
        f'rounded border of {words["border"]} on all four sides, bumpy along its outline, its corners rounded like '
        f'a worn pebble, its inside filled evenly with {words["fill"]}, quiet and low in contrast, all of one size with no big feature in the '
        f'middle; a square ring of the same ground a little bigger than the block, its wall one third of its width '
        f'thick, round a square hole of flat magenta, with the same border round its outside and round the hole; '
        f'{words["bar"]} with the same border all round; one small square block one third as wide as the big '
        f'block; a long straight level strip, drawn alone, of what lies on top of this ground, {words["lip"]}, '
        f'rounded at both ends; {fringe}every piece in the same colours, {PALETTE[zone]}, and in the same light, '
        f'{words["light"]}, the same border thickness and rounding on every piece, {words["same"]} the same size on '
        f'every piece, the fill evenly patterned so it repeats, straight sides and level tops between the rounded '
        f'corners, nothing standing on the pieces, {BLOCK_END}'
    )


def blocks_job(zone, kit, where, show):
    pieces = 'block 48 × 48 w, ring 64 × 64 w, bar 48 × 16 w, small block 16 × 16 w, strips 16 w tall'

    return job(
        f'pk-tile-{zone}-blocks', R16, True, tile_blocks(zone),
        f'the whole ground of {where}: every cell of the `{kit}` kit is cut from this one painting (16:9, magenta)',
        '1.0', f'{pieces}; together the 128 × 128 w atlas',
        'see "Tile kits: one block painting, cut 3 × 3"', show,
        'high (every tile of the zone comes from it: the pieces must agree and the fill must repeat)',
        'the whole ground of the zone in one picture; a block can come in perspective, with a feature in its middle or with pieces that do not match',
    )


def dress(zone, what, pieces, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; '
        f'{ground(zone)}, lit by {ZONES[zone]["light"]}, {extra}{GREEN}, {NOS}'
    )


# naming the tiles or the floor the things sit on gets that floor painted under every thing, so this
# sheet names only the place and its palette, and says at the end that nothing lies under them. A
# zone light that speaks of long shadows gets them cast on the magenta, so a sheet can name its own
def dress_alone(zone, where, pieces, extra='', light=''):
    lit = light or ZONES[zone]['light']

    return (
        f'pixel art sheet of separate small set dressing sprites for {where}, each item drawn alone on flat solid '
        f'magenta, straight side view, two rows with wide gaps of magenta between the items, each small and whole: '
        f'{pieces}; in the colours {PALETTE[zone]}, lit by {lit}, {extra}{GREEN}, {NOS}, each item '
        f'stands alone on the flat magenta, nothing under it, no floor, no ground, no tiles, no shadow'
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
