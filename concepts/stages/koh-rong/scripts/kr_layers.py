"""Each Koh Rong zone's middle, near and front layers (prompts.md for sizes). Middle pieces stand
on row 182, near ones on 189 (the road is row 184), spread out with gaps; haze is laid on a
piece's own pixels only. A piece cut from a painted strip of sand keeps a mound of it, rounded at
both ends, never a flat-cut slab. Fronts are dark with a rim on their right edges: the light is
from the upper right.
"""
import numpy as np
from PIL import Image

from kr_cut import AIR, RIM, array, despeckled, fold, keyed, leaned, lit_right, no_pink, picture, resized, sheet_pieces, strip, trimmed
from kr_skies import own_haze
from pv_cut import standing_pieces

MID_BASE = 182
NEAR_BASE = 189
FRONT_BASE = 216


def tall(piece, height):
    return trimmed(resized(piece, height / piece.height))


def mounded(piece, rows):
    # the last `rows` rows are the strip's sand: kept inside a half ellipse, so it is a mound
    values = array(piece)
    height, width = values.shape[:2]
    ys, xs = np.mgrid[0:height, 0:width]
    depth = (ys - (height - rows)) / max(rows, 1)
    half = np.sqrt(np.clip(1 - depth, 0, 1)) * width / 2
    outside = (ys >= height - rows) & (np.abs(xs - width / 2) > half)
    values[outside] = 0

    return trimmed(picture(values))


def finished(piece):
    return no_pink(despeckled(trimmed(piece), 12))


def laid(width, pieces_at, base, zone, haze):
    layer = strip(width, [(piece, x, base) for piece, x in pieces_at])

    return fold(own_haze(layer, haze, AIR[zone], from_row=90, to_row=base), 48)


def boxed(name, box):
    return finished(keyed(name).crop(box))


def beach():
    stand = standing_pieces('kr-beach-mid', ground_rows=90)
    palms, young = (mounded(finished(stand[i]), 40) for i in (0, 3))
    # the boulders keep only a low lip of their sand: a deep mound cut a straight line across the
    # left boulder, the plate showing through under it (round 5, row 3)
    boulders = mounded(finished(stand[1]), 12)
    # the conifer: the same clean, sharpened tree as the join's casuarina (kr_props.casuarina)
    from kr_props import casuarina as clean_tree

    casuarina = finished(clean_tree())
    # the boulder group turned, if need be, so the low sun on the right lights its tops and right
    # sides, with the warm rim the kit boulders wear and its left faces a step into shade (rounds 3, 4)
    # its painted highlights sat on the boulders' upper left and still read lit from there (rounds
    # 7 to 10): the light now falls off hard toward the left, its upper left a step further down
    boulders = shaded_upper_left(sunward(boulders, turn=False, low=0.35))
    mid = [(tall(palms, 150), 10), (tall(boulders, 74), 230), (tall(casuarina, 128), 410), (tall(young, 118), 590)]

    near = [sunward(finished(piece)) for _, piece in sheet_pieces('kr-beach-near', join=4)]
    heights = (48, 30, 34, 18, 28, 70)
    near = [(tall(piece, h), x) for piece, h, x in zip(near, heights, (20, 170, 300, 430, 600, 760))]

    return {
        'beach-mid': laid(760, mid, MID_BASE, 'beach', 0.22),
        'beach-near': laid(900, near, NEAR_BASE, 'beach', 0.1),
    }


def shaded_upper_left(piece, share=0.78):
    values = array(piece)
    height, width = values.shape[:2]
    rows = np.clip(1 - np.arange(height) / (height * 0.7), 0, 1)[:, None]
    columns = np.clip(1 - np.arange(width) / (width * 0.6), 0, 1)[None, :]
    values[..., :3] *= (1 - (1 - share) * np.minimum(rows * 1.5, 1) * np.minimum(columns * 1.5, 1))[..., None]

    return picture(values)


def sunward(piece, turn=None, low=0.74):
    # a piece painted lit from the left is turned so the low sun on the right lights it, then takes
    # the sun's warm rim on its right edges and a step of shade on its left (round 4, row 1)
    values = array(piece)
    solid = values[..., 3] > 0
    lum = values[..., :3].mean(axis=2)
    half = values.shape[1] // 2
    left_lit = lum[:, :half][solid[:, :half]].mean() > lum[:, half:][solid[:, half:]].mean() + 4
    if left_lit if turn is None else turn:
        piece = piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    lit = array(piece)
    # the light falling off from right to left across the whole piece
    across = np.arange(lit.shape[1]) / max(1, lit.shape[1] - 1)
    cool = (lit[..., 2] >= lit[..., 0] - 6) & (lit[..., :3].mean(axis=2) > 110) & (across[None, :] < 0.6)
    lit[cool, :3] = lit[cool, :3] * 0.72 + np.array(RIM['beach']) * 0.06
    lit[..., :3] *= (low + (1.1 - low) * across)[None, :, None]
    lit = array(lit_right(picture(np.clip(lit, 0, 255)), RIM['beach'], 0.6))
    solid = lit[..., 3] > 0
    left_open = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    lit[left_open, :3] *= 0.75

    return picture(lit)


def village():
    houses = [finished(piece) for piece in standing_pieces('kr-village-mid', ground_rows=40)]
    heights = (124, 98, 116, 92)
    mid = [(tall(piece, h), x) for piece, h, x in zip(houses, heights, (30, 210, 420, 600))]

    return {'village-mid': laid(760, mid, MID_BASE + 6, 'village', 0.28)}


def pier():
    found = [finished(piece) for _, piece in sheet_pieces('kr-pier-near', join=2, source=keyed_above('kr-pier-near', DECK_ROW))]
    print('pier-near pieces', [piece.size for piece in found])

    return {'pier-near': laid(900, [(tall(found[i], h), x) for i, h, x in PIER_NEAR], NEAR_BASE, 'pier', 0.16)}


# the painted dock under the pieces starts on this row: they are cut off it, each on its own feet
DECK_ROW = 562


PIER_NEAR = [(0, 40, 30), (2, 34, 250), (3, 40, 420), (4, 76, 600), (5, 30, 790)]


def keyed_above(name, row):
    values = np.asarray(keyed(name)).copy()
    values[row:] = 0

    return Image.fromarray(values, 'RGBA')


def hill():
    trees = [finished(piece) for piece in standing_pieces('kr-hill-mid', ground_rows=40)]
    heights = (176, 88, 160, 96, 120)
    mid = [(tall(piece, h), x) for piece, h, x in zip(trees, heights, (0, 190, 320, 480, 610))]
    near = [finished(piece) for _, piece in sheet_pieces('kr-hill-near', join=4)]
    heights = (24, 34, 60, 110, 56, 30)
    near = [(tall(piece, h), x) for piece, h, x in zip(near, heights, (30, 160, 300, 450, 600, 760))]

    return {
        'hill-mid': laid(760, mid, MID_BASE, 'hill', 0.3),
        'hill-near': laid(900, near, NEAR_BASE, 'hill', 0.12),
    }


# the row of the cove stacks' sheet where their dark base band starts
WATERLINE = 640


def cove():
    # the dark band Krea laid along their feet goes: the sea and its glow ring are their waterline
    source = np.asarray(keyed('kr-cove-stacks')).copy()
    source[WATERLINE:] = 0
    stacks = [finished(piece) for _, piece in sheet_pieces('kr-cove-stacks', join=4, source=Image.fromarray(source, 'RGBA'))]
    # small and far, in the cove's haze, so the cliffs of the plate stay the bigger thing
    heights = (70, 38, 44, 48)
    mid = [(tall(piece, h), x) for piece, h, x in zip(stacks, heights, (60, 300, 470, 640))]

    # dark against the moonlit cove, each with the moon's rim on its right
    dark = [(lit_right(leaned(piece, (16, 34, 44), 0.5), RIM['cove'], 0.5), x) for piece, x in mid]

    return {'cove-stacks': laid(760, dark, MID_BASE + 4, 'cove', 0.12)}


def front(pieces_at, width, zone, top=()):
    # dark against the play, with the sun's or moon's rim on the right edges
    dark = [(lit_right(leaned(piece, (18, 30, 40), 0.4), RIM[zone], 0.6), x, FRONT_BASE) for piece, x in pieces_at]
    hung = [(lit_right(leaned(piece, (18, 30, 40), 0.4), RIM[zone], 0.6), x, piece.height) for piece, x in top]

    return fold(strip(width, dark + hung), 40)


def sand_finds():
    # the sand in front of the road on the beach's first screens was a bare band (round 9, row 6):
    # a driftwood log, a glass float in its net and a few pebbles lie in it, sunlit like the sand
    # and whole on the screen, their feet a few rows over its bottom edge (a dark tuft cut off by
    # the edge read wrong over the bright sand, round 3)
    finds = [piece for _, piece in sheet_pieces('kr-tile-beach-dress-a', join=6)]
    # the layer's left edge is at the screen's left near camera -950, so these pass on the beach's
    # first two screens (world 320-760)
    laid = [(finds[10], 36, 1050), (finds[9], 16, 1260), (finds[7], 22, 1470)]
    items = [(sunward(finished(to_w(piece, width))), x, FRONT_BASE - 5) for piece, width, x in laid]

    return fold(strip(1600, items), 40)


def to_w(piece, width):
    return trimmed(resized(piece, width / piece.width))


def columns(name, ranges, from_row=0):
    image = keyed(name)
    values = np.asarray(image).copy()
    values[:from_row] = 0
    image = Image.fromarray(values, 'RGBA')

    return [finished(image.crop((left, 0, right, image.height))) for left, right in ranges]


def fronts():
    from kr_bits import sea_rocks

    # seven or eight dark pieces a zone across 1600 w, low ones short so a fighter's feet still
    # show over them, the one or two tall ones far apart, and two things hanging from the top
    timber = standing_pieces('kr-timber-front', ground_rows=40, join=0)
    bollard, post, heap, floats = finished(timber[0]), finished(timber[2]), finished(timber[3]), finished(timber[1])
    leaf, fern, boulder, roots = columns('kr-hill-front', [(0, 400), (400, 800), (800, 1190), (1190, 1568)], from_row=240)

    return {
        # the open beach keeps its front clear: a dark tuft standing on the screen's bottom edge read
        # as cut off over the bright sand (round 3, row 1)
        'beach-front': sand_finds(),
        # the rope heap no longer passes on every screen: a bollard with a boat's stern, a knot of
        # sea rocks, and one taken out (rounds 8 and 9, row 7 and row 4)
        'timber-front': front([(tall(heap, 20), 120), (tall(bollard, 16), 560), (tall(sea_rocks(), 18), 1000)],
                              1600, 'village'),
        'hill-front': front([(tall(leaf, 58), 700), (tall(fern, 26), 330), (tall(boulder, 18), 560), (tall(roots, 52), 800),
                             (tall(fern, 20), 1240), (tall(leaf, 30), 1420)], 1600, 'hill',
                            # nothing hangs from the top: a clump there floated in the sky (round 4)
                            top=[]),
    }


def cove_arch(width=440):
    # the sea cave's mouth the ship lies in: the arch's crown and the tops of its legs, dark against
    # the moonlit bay, the moon's rim on their right
    arch = finished(keyed('kr-cove-arch'))
    arch = trimmed(resized(arch, width / arch.width))
    crown = arch.crop((0, 0, arch.width, min(arch.height, 216)))
    # the moon's rim on the right edges only, none along the crown's top (round 4, row 22)
    from kr_rim import right_rim

    dark = right_rim(leaned(crown, (14, 28, 36), 0.55), 0.55, RIM['cove'])
    # set 6 rows down, so nothing of it touches the Cove's first 4 rows: they run on as plain sky
    # under the grotto's lip as the Cove rises on the lamp lift (round 7)
    out = Image.new('RGBA', (width, 216))
    out.alpha_composite(dark, (0, ARCH_DROP))

    return {'cove-arch': fold(out, 48)}


ARCH_DROP = 6


def layers():
    return {**beach(), **village(), **pier(), **hill(), **cove(), **cove_arch(), **fronts()}
