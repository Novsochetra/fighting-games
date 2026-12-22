"""The Dry Forest's scenery: the glowing wood behind everything, the old moat with its eight-sided tower
standing across it, two rows of pale trunks over leaf litter, and the leaves overhead.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_forest.py [name ...]
"""
import sys

from sp_layers_west_kit import (
    HEIGHT, crumbled, finished, hazed, lead, piece, quilted, repeated, sheet, stacked, strip, toned,
)
from sp_layers_west_mock import NEAR_FLOORS, canopy, far_bushes, floors, glow_gaps, shrunk_by_area, tree
from sp_layers_west_plants import silhouette, strewn
from sp_layers_west_water import water
from sp_zone_forest_eaves import broken
from sp_zone_forest_thicket import AIR, GLOW, behind_the_last_trunk
import sp_zone_forest_shrines as shrines
import sp_zone_forest_tower as far_tower

# what stands near lies in the wood's shade, cool against the light behind it
SHADE = (206, 220, 218)
DARK, RIM = (26, 40, 40), (232, 190, 110)
UNDER_TREES = {'grass': 5, 'cycad': 3, 'fern': 3, 'litter': 1, 'seedling': 1, 'stone': 1}


def laid(parts, width, scale, overlap=10, seed=1):
    long = quilted(parts, round(width / scale) + 4, overlap, seed)

    return shrunk_by_area(long, scale).crop((0, 0, width, round(long.height * scale)))


def litter(width, seed, share, light=0.92, depth=50):
    # leaf-strewn floor, coarser the nearer it lies
    upper = laid(floors(), width, 0.38, 14, seed)
    lower = laid(floors(NEAR_FLOORS), width, 0.5, 14, seed + 1)
    whole = stacked(stacked(upper, lower, 6), stacked(toned(lower, 0.85), toned(lower, 0.7), 6), 6)

    return hazed(toned(whole.crop((0, 0, width, depth)), light, 0.62), AIR, share)


def leaves(width, scale, share, shift=0, light=1.0):
    return hazed(toned(repeated(shrunk_by_area(canopy(), scale), width, shift), light, 0.8), AIR, share)


def undergrowth(width, foot, *, seed, share, tall, every=8):
    return hazed(toned(strewn(width, foot, UNDER_TREES, every=every, seed=seed, tall=tall), 0.85, 0.55), AIR, share)


def trunk(name, scale, share, light=1.0):
    return hazed(toned(shrunk_by_area(tree(name), scale), light, 0.9), AIR, share, 0.12)


def forest_far():
    # the far bank over the water: seen once the wood thins out
    start, shore = lead(0.12), 155
    width = 520 + start
    trees = shrines.in_the_air(hazed(repeated(sheet('moat-far').crop((0, 28, 312, 72)), width, 40), GLOW, 0.42))
    tower, west, east = far_tower.on_its_bank(), shrines.west_group(), shrines.east_group()
    lotus = [(x, 14 + x * 7 % 30, 7 + x % 3 * 2) for x in range(12, width, 58)]
    given_back = [(trees, 0, 0.35), (tower, 342 + start, 0.34), (west, 268 + start, 0.3), (east, 420 + start, 0.3)]
    moat = water(width, HEIGHT - shore, 3, lotus=lotus, reflections=given_back)

    return strip(520, [
        (moat, None, 215), (trees, None, shore), (west, 268, shore + 1), (east, 420, shore + 1), (tower, 342, shore + 4),
    ], start=start)


def forest_mid():
    # a wood of light and pale trunks, open past its last tree to the moat's bank
    start, foot = lead(0.25), 170
    width, end = 664 + start, 420 + start
    wood = broken(strip(end, [
        (litter(end, 4, 0.34), 0, 215),
        (laid(glow_gaps(), end, 0.42, 8, 2), 0, foot),
        (hazed(laid(far_bushes(), end, 0.42, 10, 3), GLOW, 0.25), 0, foot + 2),
        (leaves(end, 0.6, 0.3, 300, 1.5), 0, 44), (leaves(end, 0.6, 0.3, 90, 1.4), 0, 38),
    ]))
    shore = litter(width - end + 30, 9, 0.3, depth=30)
    tufts = undergrowth(width, 188, seed=6, share=0.34, tall=(7, 15))
    tufts.paste((0, 0, 0, 0), (0, 0, end - 20, HEIGHT))

    return strip(width, [
        (tufts, 0, 215),
        (shore, end - 30, 215),
        (wood, 0, 215),
        (leaves(width, 0.5, 0.42, 90), 0, 48),
        (behind_the_last_trunk(), end - 40, 186),
        (trunk('ten', 0.46, 0.18), end - 36, 189),
        (trunk('two', 0.46, 0.22), end + 146, 190),
        (leaves(width, 0.36, 0.3), 0, 34),
    ])


def forest_near():
    # the trunks he passes: close, in shade, their roots in ferns and litter; none before the far tower
    start = lead(0.45)
    width = 900 + start
    rows = [('ten', 0.58, -226), ('seven', 0.6, -132), ('eight', 0.54, -66), ('six', 0.56, 26), ('five', 0.6, 132), ('eight', 0.56, 190), ('ten', 0.54, 306), ('seven', 0.6, 404),
            ('two', 0.56, 446), ('eight', 0.52, 532), ('six', 0.54, 790)]
    trunks = [(toned(trunk(name, scale, 0.04, 0.9), 1, 1.1, SHADE), x, 196 + i % 3 * 3)
              for i, (name, scale, x) in enumerate(rows)]
    mound = toned(hazed(toned(piece('forest-near', (917, 349, 1082, 536)), 0.95, 0.7), AIR, 0.2), 1, 1, SHADE)
    bamboo = toned(hazed(toned(piece('forest-mid', (617, 1, 974, 672)), 0.95, 0.75), AIR, 0.2), 1, 1, SHADE)
    log = toned(hazed(toned(piece('forest-near', (1085, 375, 1568, 536)), 1.0, 0.7), AIR, 0.2), 1, 1, SHADE)

    return strip(900, [
        (undergrowth(width, 194, seed=11, share=0.24, tall=(9, 22), every=6), None, 215),
        (bamboo, 706, 200), *trunks, (mound, 252, 200), (log, 560, 203),
        (undergrowth(width, 205, seed=12, share=0.12, tall=(8, 18)), None, 215),
        (litter(width, 21, 0.2, 0.85, 14), None, 215),
        (leaves(width, 0.56, 0.16, 300, 0.8), None, 42),
    ], start=start)


def forest_canopy():
    # overhead, in front: dark leaves with the sun on their edges, thinning out where the wood ends
    width, scale = 1716 + 384, 0.62
    near = toned(repeated(shrunk_by_area(canopy(), scale), width, 200), 0.62, 0.7, (236, 240, 220))

    return crumbled(strip(width, [(near, 0, near.height - 17)], near.height - 16), 150)


def forest_front():
    # the near ground's edge, low and apart, so the fight is never hidden
    kinds = [('forest-front', (294, 396, 516, 672)), ('forest-front', (522, 396, 943, 672)),
             ('forest-front', (1074, 487, 1536, 672)), ('forest-near', (1085, 375, 1568, 536))]
    items = []
    places = zip((1, 0, 0, 1, 3, 0, 2, 1, 0, 1), (-330, -190, -14, 210, 520, 700, 985, 1130, 1400, 1660))
    for kind, x in places:
        cut = piece(*kinds[kind])
        items.append((silhouette(cut, DARK, 0.6, RIM), x, 222 + cut.height // 6))

    return strip(1827, items, start=384)


LAYERS = {
    'forest-far': forest_far, 'forest-mid': forest_mid, 'forest-near': forest_near,
    'forest-canopy': forest_canopy, 'forest-front': forest_front,
}

# rows of clear sky left out of a low picture, and the landmark that keeps colours of its own
TOPS = {'forest-front': 160}
KEPT = {'forest-far': far_tower.on_its_bank}

if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        done = finished(LAYERS[name](), name, keep=KEPT[name]() if name in KEPT else None, top=TOPS.get(name, 0))
        print(name, done.size)
