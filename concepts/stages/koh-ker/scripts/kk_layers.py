"""The Koh Ker sky plates and each zone's far, middle and front layers, at game size (1 px = 1 w).

A 21:9 painting scaled 0.3214 is 504 x 216 w. Every layer is a picture as tall as the screen with
its pieces standing on their own row, hazed toward its zone's air more toward its foot, so the
fighters never stand against a dark mass (build spec 0.4), and folded to the ramps.
"""
from pathlib import Path

import numpy as np
from PIL import Image

import kk_key
from kk_cut import despeckled, fold, hazed, resized, standing_pieces, trimmed
from ramps import rgb, toward_ramps

WIDE = 504 / 1568
HEIGHT = 216
LEAN = 0.15


def plate(name, floor=None):
    image = kk_key.painting(name).resize((504, HEIGHT), Image.Resampling.LANCZOS).convert('RGBA')
    values = np.asarray(image).astype(float)
    if floor:
        # a storm pulls toward black: nothing darker than the storm's own slate
        low = np.array(rgb(floor), dtype=float)
        dark = values[..., :3].sum(axis=2) < low.sum()
        values[dark, :3] = low
    image = Image.fromarray(values.astype(np.uint8), 'RGBA')

    return toward_ramps(fold(image, 64), 0.0).convert('RGB')


def lowered(image, rows):
    # the plate's picture let down `rows`, so what it paints
    # high up (the pyramid's tip over the trees) shows under the roof of leaves
    values = np.asarray(image)
    # the gap over it is its own top rows mirrored, so crowns cut by the painting's edge run on
    top = values[:rows][::-1]

    return Image.fromarray(np.concatenate([top, values[:HEIGHT - rows]]), image.mode)


def turned(image, shift):
    # the plate turned on itself so the pyramid's tip stands in the gap between the bamboo and the
    # tower of the middle layer as the road starts
    return Image.fromarray(np.roll(np.asarray(image), shift, axis=1), image.mode)


def pale_foot(image, rows=60, colour=(232, 228, 192), share=0.15):
    # the storm's lowest rows lifted toward the pale band, so the fighters stand against light
    values = np.asarray(image).astype(float)
    values[-rows:] += (np.array(colour) - values[-rows:]) * share

    return Image.fromarray(values.astype(np.uint8), image.mode)


def back_textures(kits=Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'):
    # the torn tier's red laterite core, and the looters' tunnel dug into it, darker toward shade
    from ramps import rgb

    # the Moat kit's own pitted laterite courses, laid as a wall a cell at a time
    atlas = Image.open(kits / 'kit-kk-moat.png').convert('RGBA')
    core = Image.new('RGBA', (128, 128))
    for row in range(8):
        for column in range(8):
            cell = (column * 3 + row * 5) % 8
            core.paste(atlas.crop((cell * 16, 16, cell * 16 + 16, 32)), (column * 16, row * 16))
    core_values = np.asarray(core).astype(float)
    core_values[..., :3] *= 0.85
    tunnel = core_values.copy()
    tunnel[..., :3] = tunnel[..., :3] * 0.55 + np.array(rgb('#2a4c58')) * 0.25

    return {
        'back-core': finished(Image.fromarray(core_values.astype(np.uint8), 'RGBA'), 32, 0.2),
        'back-tunnel': finished(Image.fromarray(tunnel.astype(np.uint8), 'RGBA'), 32, 0.2),
    }


def skies():
    return {
        'back-road': turned(lowered(plate('kk-sky-road'), 30), -78),
        'back-moat': plate('kk-sky-moat'),
        'back-tiers': plate('kk-sky-tiers'),
        'back-storm': pale_foot(plate('kk-sky-storm-b', '#1c2c3c')),
    }


def canvas(width):
    return Image.new('RGBA', (width, HEIGHT))


def stood(pieces, width, base, gaps):
    # pieces left to right on one row, `gaps` between them (the first is the left margin)
    out = canvas(width)
    x = 0
    for piece, gap in zip(pieces, gaps):
        x += gap
        out.alpha_composite(piece, (x, base - piece.height))
        x += piece.width

    return out


def aired(image, colour, amount, ground=0.0, from_row=100, to_row=190):
    return hazed(image, amount, colour, ground=ground, from_row=from_row, to_row=to_row)


def finished(image, colours=48, lean=LEAN):
    return toward_ramps(fold(image, colours), lean)


def scaled_height(piece, height):
    return despeckled(trimmed(resized(piece, height / piece.height)), 10)


def understorey(image, haze=(223, 230, 184), amount=0.5, soft_rows=6):
    # a far band of crowns as understorey in the mist: half its saturation, hazed toward the mist,
    # its top rows dissolving into the air
    values = np.asarray(image).astype(float)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = grey + (values[..., :3] - grey) * 0.5
    values[..., :3] += (np.array(haze) - values[..., :3]) * amount
    solid = values[..., 3] > 0
    tops = np.where(solid.any(axis=0), solid.argmax(axis=0), values.shape[0])
    rng = np.random.default_rng(5)
    for x, top in enumerate(tops):
        for row in range(soft_rows):
            if top + row < values.shape[0] and rng.random() < 1 - (row + 1) / (soft_rows + 1):
                values[top + row, x, 3] = 0

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def road_far():
    # low, so the pyramid's tip on the sky plate stands over its crowns, and wide enough to run the
    # whole road at its drift, every second copy mirrored so the copies join
    keyed = trimmed(kk_key.keyed('kk-road-far'))
    keyed = trimmed(resized(keyed, 78 / keyed.height))
    keyed = understorey(keyed)
    out = canvas(keyed.width * 4)
    for copy in range(4):
        piece = keyed.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if copy % 2 else keyed
        out.alpha_composite(piece, (copy * keyed.width, 184 - keyed.height))

    return finished(aired(out, (230, 226, 168), 0.35, ground=0.15, from_row=60, to_row=172))


# the painting's giant tree and the brick tower in a strangler's roots touch crowns: they are
# parted on this column of the painting's piece
GIANT_CUT = 236


def mid_pieces():
    joined, mound, bamboo, dead = standing_pieces('kk-road-mid', source=kk_key.keyed('kk-road-mid'))[:4]
    giant = trimmed(joined.crop((0, 0, GIANT_CUT, joined.height)))
    tower = trimmed(joined.crop((GIANT_CUT, 0, joined.width, joined.height)))

    return {'giant': giant, 'tower': tower, 'mound': mound, 'bamboo': bamboo, 'dead': dead}


def placed(pieces, width, base):
    # pieces centred on their own columns of the layer, their feet on one row
    out = canvas(width)
    for piece, x in pieces:
        out.alpha_composite(piece, (round(x - piece.width / 2), base - piece.height))

    return out


def road_mid():
    # the dead tree, the bamboo, the tower in its strangler's roots (behind the ruin's platform
    # when the hero is there) and the termite cathedral; the giant stands on the bank itself
    found = mid_pieces()
    pieces = [(scaled_height(found['dead'], 150), 60), (scaled_height(found['bamboo'], 160), 200),
              (scaled_height(found['tower'], 160), 380), (scaled_height(found['mound'], 70), 560)]
    out = placed(pieces, 840, 180)

    return finished(aired(out, (226, 230, 186), 0.25, ground=0.25, from_row=110, to_row=180))


def giant_tree():
    # the buttressed giant on the Jungle Road's bank, full size, behind the fighters: its root
    # ledge is the deck over the bank
    return finished(despeckled(trimmed(resized(mid_pieces()['giant'], 190 / mid_pieces()['giant'].height)), 10), 48, 0.12)


# the roof of leaves over the Jungle Road thins out from this column of its layer and is gone by
# the next ones: at parallax 1.2 that is over the road's offset 820, where the sky opens toward
# the moat (the layer starts at the zone's scene span, half a screen before the road)
CANOPY_THINS = (1640, 1820)
CANOPY_WIDTH = 2200


def road_canopy():
    keyed = trimmed(resized(kk_key.keyed('kk-road-canopy'), 0.16))
    unit = keyed.crop((0, 0, keyed.width, 72))
    out = Image.new('RGBA', (CANOPY_WIDTH, 72))
    for x in range(0, CANOPY_THINS[1], unit.width):
        out.alpha_composite(unit if (x // unit.width) % 2 == 0 else unit.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (x, 0))
    values = np.asarray(out).copy()
    values[62:, :, 3] = 0
    rng = np.random.default_rng(3)
    for x in range(CANOPY_THINS[0], CANOPY_WIDTH):
        share = (x - CANOPY_THINS[0]) / (CANOPY_THINS[1] - CANOPY_THINS[0])
        depth = int(72 * min(1, share) + rng.integers(0, 8))
        values[max(0, 72 - depth):, x, 3] = 0

    return finished(Image.fromarray(values, 'RGBA'), 40, 0.2)


def front_strip(name, places, width, tallest):
    pieces = standing_pieces(name, source=kk_key.keyed(name))
    scale = tallest / max(piece.height for piece in pieces)
    out = canvas(width)
    for index, x in places:
        piece = despeckled(trimmed(resized(pieces[index], scale)), 10)
        out.alpha_composite(piece, (x, HEIGHT - piece.height + 6))

    return finished(out, 32, 0.25)


# where each front piece of the Jungle Road passes the middle of the screen, as offsets from the
# zone's left wall, and the highest row it may reach: low on the first screen, where the road lies
# at the screen's foot, higher once the bank lifts the road
ROAD_FRONTS = [
    ('fern', 360, 150, 1.3), ('ginger', 610, 150, 1.0), ('log', 700, 150, 1.6), ('fern', 800, 150, 1.0),
    ('ginger', 900, 150, 1.6),
]
# where the road lies at the screen's foot (the lead-in and offsets 0-272) the front pieces are
# small, no pixel of them above row 190
ROAD_LOW_FRONTS = [('fern', -150), ('log', 70), ('fern', 250)]
LOW_TOP = 190
FRONT_SHIFT = -300


def zone_front(name, places, kinds, width, tallest):
    # a front layer drawn at parallax 1.3 from the zone's left wall (`anchor: 'zone'`,
    # `shiftX` FRONT_SHIFT): a piece passes the screen's middle as the camera does its offset,
    # stood on the screen's foot and cut by it, its top no higher than its row; a place may scale
    # its piece, and every second piece is mirrored, so no two read as copies
    pieces = standing_pieces(name, source=kk_key.keyed(name))
    scale = tallest / max(piece.height for piece in pieces)
    out = canvas(width)
    for index, (kind, offset, top, *size) in enumerate(places):
        piece = despeckled(trimmed(resized(pieces[kinds[kind]], scale * (size[0] if size else 1))), 10)
        piece = piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if index % 2 else piece
        x = round(1.3 * offset - 57.6 - FRONT_SHIFT - piece.width / 2)
        out.alpha_composite(piece, (x, max(top, HEIGHT - piece.height)))

    return finished(out, 32, 0.25)


def road_front():
    kinds = {'fern': 0, 'fin': 1, 'log': 2, 'ginger': 3}
    out = zone_front('kk-road-front', ROAD_FRONTS, kinds, 1900, 58)
    pieces = standing_pieces('kk-road-front', source=kk_key.keyed('kk-road-front'))
    for kind, offset in ROAD_LOW_FRONTS:
        piece = despeckled(trimmed(resized(pieces[kinds[kind]], (HEIGHT - LOW_TOP) / pieces[kinds[kind]].height)), 4)
        x = round(1.3 * offset - 57.6 - FRONT_SHIFT - piece.width / 2)
        out.alpha_composite(finished(piece, 24, 0.25), (x, HEIGHT - piece.height))

    return out


def layers():
    return {
        'road-far': road_far(),
        'road-mid': road_mid(),
        'road-canopy': road_canopy(),
        'road-front': road_front(),
        **moat_layers(),
    }


def without_dark_foot(image, level=48):
    # the black band Krea laid under a far picture's trees goes, from the bottom up
    values = np.asarray(image).copy()
    light = values[..., :3].astype(float).mean(axis=2)
    bottom = values.shape[0]
    while bottom > 0 and np.mean(light[bottom - 1][values[bottom - 1, :, 3] > 0] if (values[bottom - 1, :, 3] > 0).any() else [0]) < level:
        bottom -= 1

    return trimmed(Image.fromarray(values[:bottom], 'RGBA'))


def canopy_band(height):
    band = trimmed(kk_key.keyed('kk-canopy-sea'))
    return trimmed(resized(band, height / band.height))


def moat_pyramid():
    pyramid = without_dark_foot(trimmed(kk_key.keyed('kk-pyramid')))
    pyramid = trimmed(resized(pyramid, 0.25))
    band = canopy_band(40)
    out = canvas(900)
    for x in range(0, 900, band.width):
        out.alpha_composite(band, (x, 154 - band.height))
    out.alpha_composite(pyramid, (450 - pyramid.width // 2, 152 - pyramid.height))

    return finished(aired(out, (241, 233, 196), 0.2, ground=0.25, from_row=20, to_row=152))


def moat_mid_bank():
    strip = trimmed(resized(kk_key.keyed('kk-moat-mid'), 0.21))
    out = canvas((strip.width + 120) * 2)
    for copy in range(2):
        piece = strip.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if copy else strip
        out.alpha_composite(piece, (copy * (strip.width + 120), 150 - strip.height))

    return finished(aired(out, (241, 233, 196), 0.25, ground=0.1, from_row=60, to_row=150))


def moat_water():
    image = kk_key.painting('kk-moat-water').convert('RGBA').resize((504, 216), Image.Resampling.LANCZOS)
    values = np.asarray(image)
    light = values[..., :3].astype(float).mean(axis=2).mean(axis=1)
    horizon = int(np.argmax(light < light[:20].mean() * 0.8))
    water = image.crop((0, horizon, 504, 216))
    band = water.resize((504, 216 - 150), Image.Resampling.NEAREST)
    out = canvas(504 * 3)
    for copy in range(3):
        out.alpha_composite(band.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if copy % 2 else band, (copy * 504, 150))

    return finished(out, 40, 0.1)


def moat_front():
    # reeds at 40, lotus at 420, the mooring post at 700, the sunk carved block at 980 and the
    # arrowhead leaves at 1260, on the screen's foot, below row 150
    places = [('reeds', 40, 150), ('lotus', 420, 150), ('post', 700, 150), ('block', 980, 150), ('arum', 1260, 150)]
    kinds = {'reeds': 0, 'lotus': 1, 'post': 2, 'block': 3, 'arum': 4}

    return zone_front('kk-moat-front', places, kinds, 2400, 80)


def glass(image, waterline=150, share=0.35, alpha=0.22):
    # what stands on the far water mirrored under its waterline, squashed and faint: a layer of its
    # own, drawn over the water (`order`)
    above = image.crop((0, 0, image.width, waterline))
    flipped = above.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    flipped = flipped.resize((flipped.width, max(1, round(flipped.height * share))), Image.Resampling.NEAREST)
    values = np.asarray(flipped).astype(float)
    values[..., 3] *= alpha
    out = canvas(image.width)
    out.alpha_composite(Image.fromarray(values.astype(np.uint8), 'RGBA'), (0, waterline))

    return out


def moat_layers():
    pyramid, mid = moat_pyramid(), moat_mid_bank()
    return {
        'moat-pyramid': pyramid,
        'moat-pyramid-glass': glass(pyramid),
        'moat-mid': mid,
        'moat-mid-glass': glass(mid, share=0.4, alpha=0.3),
        'moat-water': moat_water(),
        'moat-front': moat_front(),
    }


DRESS = Path(__file__).resolve().parent.parent / 'out/dress'


def placed_front(width, pieces):
    # what stands in front of the fighters at one place in a zone (a gate's jambs the hero walks
    # between), cut by the designer as the same canvas as the piece behind: a layer as wide as the
    # zone, drawn at parallax 1 from the zone's left wall (`anchor: 'zone'`), each piece centred
    # on its offset as dressing is, its foot on the walk line at its rise
    out = canvas(width)
    for name, offset, rise in pieces:
        piece = Image.open(DRESS / f'{name}.png').convert('RGBA')
        out.alpha_composite(piece, (round(offset - piece.width / 2), 184 - rise - piece.height))

    return out


def fronts():
    return {
        'moat-gate-front': placed_front(1344, [('red-gate-jambs', 1000, 48)]),
        'summit-crane-front': placed_front(560, [('summit-crane-guys', 186, 16)]),
    }


def mirrored_run(piece, copies, width=None):
    # copies of a band side by side, every second one mirrored so their ends join
    out = Image.new('RGBA', (width or piece.width * copies, piece.height))
    for copy in range(copies):
        out.alpha_composite(piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if copy % 2 else piece, (copy * piece.width, 0))

    return out


def canopy_sea(scale, top, haze, amount, copies=3):
    band = trimmed(resized(kk_key.keyed('kk-canopy-sea'), scale))
    run = mirrored_run(band, copies)
    out = canvas(run.width)
    out.alpha_composite(run, (0, top))

    return finished(aired(out, haze, amount, ground=amount * 0.4, from_row=top, to_row=HEIGHT))


def tiers_above(bottom, tint=None):
    wall = trimmed(resized(kk_key.keyed('kk-tiers-above'), 0.268))
    wall = to_colours_band(wall, tint) if tint else wall
    run = mirrored_run(wall, 5)
    out = canvas(run.width)
    out.alpha_composite(run, (0, bottom - run.height))

    return finished(out, 48, 0.15)


def to_colours_band(image, colours):
    from ramps import to_colours

    return to_colours(image, colours, 0.8)


def tiers_front():
    # the last bough of the forest over the top left corner, then a bush, the white-flowered shrub,
    # the bamboo tripod and the broken cornice on the screen's foot, below row 150
    places = [('bush', 300, 150), ('shrub', 700, 150, 1.2), ('tripod', 960, 150), ('cornice', 1100, 150, 1.3)]
    kinds = {'bough': 0, 'bush': 1, 'shrub': 2, 'tripod': 3, 'cornice': 4}
    out = zone_front('kk-tiers-front', places, kinds, 2000, 60)
    bough = trimmed(standing_pieces('kk-tiers-front', source=kk_key.keyed('kk-tiers-front'))[0])
    bough = finished(trimmed(resized(bough, 70 / bough.height)), 32, 0.25)
    out.alpha_composite(bough, (0, 0))

    return out


def top_front(places, width):
    kinds = {'cornice': 0, 'grass': 1, 'bollard': 2, 'block': 3, 'pole': 4}

    return zone_front('kk-top-front', places, kinds, width, 64)


def high_layers():
    bleached = ['#56605e', '#8a9088', '#b8b8a4', '#dcd8c0', '#f4f0dc']

    return {
        'tiers-canopy': canopy_sea(WIDE, 138, (223, 232, 200), 0.25),
        'tiers-above': tiers_above(104),
        'tiers-front': tiers_front(),
        'upper-canopy': canopy_sea(0.6 * WIDE, 176, (201, 214, 192), 0.45),
        'upper-wall': tiers_above(70, bleached),
        'upper-front': top_front([('cornice', 40, 150), ('grass', 280, 150), ('bollard', 520, 150), ('block', 900, 150), ('pole', 1090, 150)], 2000),
        'summit-canopy': canopy_sea(0.5 * WIDE, 196, (210, 220, 214), 0.5),
        'summit-front': top_front([('grass', 20, 150), ('block', 520, 150)], 1100),
    }


# the three tiers of kk-tiers-above, its painting's rows: the top tier, the middle and the lowest
TIER_ROWS = {'top': (88, 248), 'middle': (248, 432), 'lowest': (432, 672)}
# the flat middle of a tier, painting columns, that tiles sideways with no rounded end
FLAT = (520, 1080)


def tier_strip(tier, height, width, start):
    # one tier of the pyramid as a wall running on: the picture's own left corner at `start`, then
    # its flat middle tiled to the layer's end, every second copy mirrored so they join unseen
    top, bottom = TIER_ROWS[tier]
    band = kk_key.keyed('kk-tiers-above').crop((0, top, 1568, bottom))
    scale = height / (bottom - top)
    corner = trimmed(resized(band.crop((0, 0, FLAT[0], band.height)), scale))
    middle = resized(band.crop((FLAT[0], 0, FLAT[1], band.height)), scale)
    out = Image.new('RGBA', (width, corner.height))
    out.alpha_composite(corner, (start, 0))
    for copy, x in enumerate(range(start + corner.width, width, middle.width)):
        piece = middle.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if copy % 2 else middle
        out.alpha_composite(piece, (x, corner.height - middle.height))

    return out


def calm(image, contrast):
    values = np.asarray(image).astype(float)
    solid = values[..., 3] > 0
    mean = values[solid][:, :3].mean(axis=0)
    values[..., :3] = mean + (values[..., :3] - mean) * contrast

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def strip_layer(strip, top, width):
    out = canvas(width)
    out.alpha_composite(strip, (0, top))

    return out


# the wall's last courses carried on down under the terrace's lip, so no sky shows between the
# wall and a tile's ragged top
def footed(layer, bottom, to_row):
    out = layer.copy()
    courses = layer.crop((0, bottom - 8, layer.width, bottom))
    for y in range(bottom, to_row, 8):
        out.alpha_composite(courses, (0, y))

    return out


def tier_layers():
    wall = tier_strip('lowest', 44, 1500, 90)
    far = calm(tier_strip('middle', 32, 1400, 150), 0.7)
    upper = to_colours_band(tier_strip('top', 24, 900, 0), ['#56605e', '#8a9088', '#b8b8a4', '#dcd8c0', '#f4f0dc'])

    wall_layer = strip_layer(wall, 76, 1500)
    # two ferns on the wall's cornice
    fern = Image.open(DRESS / 'tr-fern.png').convert('RGBA')
    for x in (330, 760):
        wall_layer.alpha_composite(fern, (x, 80 - fern.height))

    return {
        'tiers-wall': finished(aired(footed(wall_layer, 120, 144), (228, 230, 212), 0.15, from_row=0, to_row=216)),
        'tiers-far': finished(aired(strip_layer(far, 44, 1400), (207, 220, 216), 0.38, from_row=0, to_row=216)),
        'upper-far': finished(aired(strip_layer(upper, 96, 900), (185, 200, 204), 0.3, from_row=0, to_row=216)),
    }
