"""What stands and hangs before the fight in the Fig Ruin: leaf masses along the top with the light of
the wood between them, roots that swing under them, and a few dark things along the bottom.
"""
import numpy as np
from PIL import Image

from sp_layers_east import Strip, cut, flipped, folded, hazed, store, sunlit, toned
from sp_layers_east_plants import drooping, strands
from sp_roots import DRY, LEAF, creepers
from sp_zone_fig_creeper import with_ends
from sp_zone_fig_near_root import near_root
from sp_zone_fig_stump import taro

SHADE = (36, 56, 48)
BARK_SHADE = (34, 42, 44)
GOLD = (232, 214, 96)
ROOTS = [(52, 62, 54), (112, 116, 90), (184, 180, 134)]


def bough(left, right, knots):
    # two sides of a crown brought together, the join under small crowns: no trunk comes down
    near_side, far_side = cut(*left), cut(*right)
    strip = Strip(near_side.width + far_side.width, max(near_side.height, far_side.height) + 24)
    strip.hang(near_side, 0, 0).hang(far_side, near_side.width, 0)
    for at, knot in enumerate(knots):
        x = near_side.width + (at - (len(knots) - 1) / 2) * 46 - knot.width / 2
        strip.hang(knot, x, near_side.height - knot.height + 6 + (at * 9) % 14)

    return strip.image


def frayed(picture):
    # its left end comes into view on the walk in from the ravine: sprays of leaves, not the picture's side
    values, chance = np.asarray(picture).copy(), np.random.default_rng(4)
    y = 0
    while y < values.shape[0]:
        tall, spray = int(chance.integers(4, 9)), int(chance.integers(0, 15))
        for row in range(y, min(y + tall, values.shape[0])):
            tip = abs(row - y - tall // 2) * 2
            values[row, :max(0, round(row * 0.55) + spray + tip + int(chance.integers(0, 2)) - 4)] = 0

        y += tall

    return Image.fromarray(values, 'RGBA')


def boughs():
    # leaf masses with bare gaps between them, where the light of the wood comes through
    small, round_one = cut('fig-mid-r2b', (1290, 160, 1567, 318)), cut('moat-mid', (340, 228, 535, 330))
    broad = bough(('fig-mid-r2b', (527, 30, 770, 290)), ('fig-mid-r2b', (1010, 60, 1290, 400)), [flipped(small), small])
    dark = bough(('fig-mid-r2', (455, 0, 760, 250)), ('fig-mid-r2', (985, 40, 1290, 400)), [small, round_one])
    strip = Strip(1760, 130)
    for x, piece, top, flip in (
        (-20, broad, -40, False), (128, dark, -46, True), (540, broad, -52, True), (930, dark, -36, False),
        (1090, broad, -58, False), (1400, dark, -44, True), (1560, broad, -48, False),
    ):
        strip.hang(flipped(piece) if flip else piece, x, top)

    for x, piece, top in ((160, round_one, -14), (1010, small, -26), (1450, round_one, -18)):
        strip.hang(piece, x, top)

    lit = sunlit(toned(drooping(strip.image, 6), 0.72, 0.85), GOLD, 0.4, 80)

    return store(frayed(folded(hazed(lit, SHADE, 0.12), 24)), 'fig-boughs', 24)


def hanging():
    # a few air roots and leafy creepers let down from the boughs, all ending well over the walk lines
    strip = Strip(1760, 150)
    for at, (x, wide, long, leafy) in enumerate((
        (70, 14, 112, None), (300, 8, 92, LEAF), (640, 16, 118, None), (980, 8, 100, DRY),
        (1190, 14, 108, None), (1500, 8, 84, LEAF), (1660, 16, 104, None),
    )):
        hung = creepers(f'fig-hang-{at}', long, leafy, width=20, strands=3) if leafy else strands(wide, long, 11 + at, ROOTS)
        strip.hang(hung, x, 0)

    return store(hazed(with_ends(strip.image), SHADE, 0.12), 'fig-hang', 12)


FRONT = {
    'fern': ('fig-front', (340, 397, 619, 672)),
    'bricks': ('fig-front', (583, 460, 1018, 672)), 'sprig': ('fig-front', (916, 362, 1154, 672)),
    'grass': ('forest-front', (294, 396, 516, 672)), 'bough': ('forest-front', (1074, 487, 1536, 672)),
}


def front():
    # what stands between us and the fight: low, dark, with wide bare gaps, no shape twice on neighbouring screens
    strip = Strip(1900, 48)
    for x, name, foot, flip in (
        (40, 'fern', 58, False), (300, 'grass', 58, False), (560, 'bricks', 54, True),
        (612, 'sprig', 58, False), (800, 'taro', 56, True), (1010, 'fern', 60, True), (1040, 'grass', 56, False),
        (1290, 'bough', 50, False), (1345, 'sprig', 60, True), (1560, 'bricks', 56, False), (1620, 'fern', 58, False),
        (1800, 'grass', 58, True),
    ):
        piece = taro() if name == 'taro' else cut(*FRONT[name])
        strip.lay(toned(piece, 0.7, 0.7), x, foot, flip)

    # the root keeps more of its own grey-brown than the leaves of theirs, or it reads as one of them
    strip.image = hazed(strip.image, SHADE, 0.42)
    strip.lay(hazed(near_root(), BARK_SHADE, 0.36), 3, 52)

    return store(strip.image, 'fig-front', 24)


FRONTS = {'boughs': boughs, 'hanging': hanging, 'front': front}
