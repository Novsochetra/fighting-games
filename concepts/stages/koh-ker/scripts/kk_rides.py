"""The Koh Ker rides' art (build spec 3 and 5): the treadwheel hoist's plank deck and the looted
pedestal on the derrick's hook that carry the heroes, the pyramid's walls that scroll down past
them, the hoist tower's frames and the sea of treetops that sinks away under them.
"""
import numpy as np
from PIL import Image

import kk_key
from kk_cut import column_pieces, despeckled, fold, resized, sheet_pieces, trimmed
from ramps import toward_ramps


def keyed_piece(name, width_world, span_share):
    # the sheet's main piece scaled so the part a fighter stands on (`span_share` of the piece's
    # width) is `width_world` wide
    piece = max(sheet_pieces(name, source=kk_key.keyed(name)), key=lambda found: found[1].width * found[1].height)[1]
    scale = width_world / (piece.width * span_share)

    return toward_ramps(fold(despeckled(trimmed(resized(piece, scale)), 8), 40), 0.2)


def walk_row(image, share):
    alpha = np.asarray(image.getchannel('A')) > 0
    rows = np.nonzero(alpha.mean(axis=1) >= share)[0]

    return int(rows[0])


# the wall's left edge is the pyramid's corner: each course of blocks bites in a few pixels of its
# own, so the edge steps instead of running ruler-straight
def stepped(image, course=8, seed=17):
    values = np.asarray(image).copy()
    random = np.random.default_rng(seed)
    for top in range(0, values.shape[0], course):
        values[top:top + course, :int(random.integers(2, 7)), 3] = 0

    return Image.fromarray(values, 'RGBA')


# 0.3 of the painting, so its courses come out the kit's 16 px blocks and its grain the hero's
def wall(name):
    image = kk_key.painting(name).convert('RGBA').resize((230, 410), Image.Resampling.LANCZOS)

    return stepped(toward_ramps(fold(image, 64), 0.15))


# boughs of the road's canopy at the screen's two edges, closing in as the hoist leaves the forest
def boughs():
    keyed = trimmed(resized(kk_key.keyed('kk-road-canopy'), 0.24))
    left = keyed.crop((0, 0, 100, keyed.height))
    right = keyed.crop((keyed.width - 100, 0, keyed.width, keyed.height))
    out = Image.new('RGBA', (384, keyed.height))
    out.alpha_composite(ragged(left, seed=3), (0, 0))
    out.alpha_composite(ragged(right.transpose(Image.Transpose.FLIP_LEFT_RIGHT), seed=5).transpose(Image.Transpose.FLIP_LEFT_RIGHT), (284, 0))

    return toward_ramps(fold(topped(out), 40), 0.15)


# the canopy's dark top cut off in leaf-sized bites, so a bough passing mid-screen has no straight
# upper edge
def topped(image, seed=11, step=3):
    values = np.asarray(image).copy()
    random = np.random.default_rng(seed)
    for left in range(0, values.shape[1], step):
        values[:int(random.integers(10, 34)), left:left + step, 3] = 0

    return Image.fromarray(values, 'RGBA')


# a bough cut from the canopy ends in leaves of uneven length, not on a straight line
def ragged(image, seed, band=6, bite=22):
    values = np.asarray(image).copy()
    random = np.random.default_rng(seed)
    for top in range(0, values.shape[0], band):
        values[top:top + band, values.shape[1] - int(random.integers(4, bite)):, 3] = 0

    return Image.fromarray(values, 'RGBA')


# three parakeets crossing in a loose flock
def parakeets():
    bird = despeckled(trimmed(resized(kk_key.keyed('kk-life-birds', (30, 495, 180, 700)), 0.09)), 4)
    out = Image.new('RGBA', (bird.width * 3 + 8, bird.height + 12))
    for x, y in ((0, 6), (bird.width + 4, 0), (bird.width * 2 + 8, 10)):
        out.alpha_composite(bird, (x, y))

    return fold(out, 24)


def frames():
    pieces = [found for _, found in column_pieces('kk-tile-lift-frame', source=kk_key.keyed('kk-tile-lift-frame'), gap=8)]
    pieces = sorted(pieces, key=lambda found: -found.height)[:2]
    out = []
    for piece in pieces:
        scaled = despeckled(trimmed(resized(piece, 40 / piece.width)), 8)
        out.append(toward_ramps(fold(scaled, 32), 0.2))

    return out


def darkened(image, factor):
    values = np.asarray(image).astype(float)
    values[..., :3] *= factor

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def canopy():
    keyed = trimmed(resized(kk_key.keyed('kk-canopy-sea'), 504 / 1568))

    return toward_ramps(fold(keyed, 48), 0.15)


def rides():
    deck = keyed_piece('kk-lift-deck', 100, 1.0)
    pedestal = keyed_piece('kk-lift-pedestal-b', 88, 1.0)
    left, right = frames()
    out = {
        'hoist-deck': deck,
        'pedestal': pedestal,
        'shaft-low': wall('kk-shaft-low'),
        'shaft-high': wall('kk-shaft-high'),
        'shaft-tower-left': left,
        'shaft-tower-right': right,
        'shaft-posts-near': darkened(left, 0.4),
        'ride-canopy': canopy(),
        'ride-boughs': boughs(),
        'ride-parakeets': parakeets(),
    }
    print('hoist-deck walk row', walk_row(deck, 0.8), deck.size)
    print('pedestal walk row', walk_row(pedestal, 0.55), pedestal.size)

    return out
