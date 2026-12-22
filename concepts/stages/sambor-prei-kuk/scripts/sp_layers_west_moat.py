"""The Moat and Causeway: the wooded far bank with its towers, the south group's palace wall and
eight-sided tower, and the still water they stand in. The raft's scenery is made of the same (`sp_layers_west_raft.py`).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_moat.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

from sp_layers_west_kit import (
    HEIGHT, broken, dusted, finished, folded, hazed, image, lead, piece, repeated, sheet, strip, toned,
)
from sp_layers_west_mock import gold_tree
from sp_layers_west_plants import MIDDLE, crowns, silhouette, strewn
from sp_layers_west_water import water
from sp_zone_moat_bank import far_bank
from sp_zone_moat_far import low_wall, ruin, watch_hut
from sp_zone_moat_lib import GAME as MOAT_FOLDER, crowned, despeckled, stored
from sp_zone_moat_lily import near_lotus
from sp_zone_moat_shard import broken_top
from sp_zone_moat_wall import KEPT as CREEPER, grown_over, rooted, thicket, two_bays

SKY = (204, 222, 214)
BANK = {'bank-grass': 5, 'reeds': 2, 'cycad': 2, 'straw': 3, 'stone': 1, 'seedling': 1}
DARK, RIM = (22, 50, 56), (240, 220, 150)


def hedge(width, seed, share, light=1.0, height=None, wall=True):
    return hazed(toned(crowns(width, seed, height, wall), light, 0.75), SKY, share)


def brick(cut, share, light=0.95, colour=0.72):
    return hazed(toned(cut, light, colour), SKY, share)


def eight_sided(height, share=0.14):
    return brick(piece('tower-octagon', (158, 31, 866, 985), height), share, 0.98, 0.8)


def undergrowth(width, foot, *, seed, share, tall, every=8):
    return hazed(toned(strewn(width, foot, BANK, every=every, seed=seed, tall=tall), 0.9, 0.65), SKY, share)


def shoreline(width, seed, share, foot, *, tall=(7, 15)):
    # hedge, tufts at its foot, and the water it stands over
    return [
        (crowned(hedge(width, seed, share)), None, foot),
        (undergrowth(width, foot - 28, seed=seed + 1, share=share, tall=tall), None, 215),
    ]


def moat_far():
    start = lead(0.12)
    width, shore = 520 + start, 150
    trees = hazed(repeated(sheet('moat-far').crop((0, 28, 312, 72)), width, 0), SKY, 0.3)
    nearer = hedge(width, 4, 0.46, height=34, wall=False)
    moat = water(width, HEIGHT - shore, 5, reflections=[(nearer, 0, 0.4)])

    return strip(520, [(moat, None, 215), (trees, None, 134), (nearer, None, shore + 2)], start=start)


def moat_mid():
    # the wood of the south group: towers and great trees over one long ruined wall. No palms: the landing has
    # its three and the causeway its leaning one, which wants clear sky at its back
    start, foot = lead(0.25), 162
    width = 664 + start
    towers = brick(piece('moat-mid', (0, 228, 535, 672), 104), 0.34)
    wall = brick(piece('moat-mid', (570, 496, 1028, 672)), 0.34)
    great = brick(piece(MIDDLE, (629, 126, 1100, 458)), 0.34)
    gold, side = brick(gold_tree('left'), 0.3), brick(gold_tree('right'), 0.3)

    return strip(664, [
        (great, 150, foot), (great, -146, foot), (gold, -22, foot - 4), (gold, 392, foot - 2), (side, 296, foot - 18),
        (towers, 26, foot), (great, 566, foot),
        (wall, 330, foot), (wall, 440, foot), (wall, 214, foot + 2), (wall, -120, foot),
        *shoreline(width, 2, 0.32, foot + 34),
        (water(width, HEIGHT - foot - 6, 8), None, 215),
    ], start=start)


def palace_wall(tall=74):
    # the wall of the flying palaces: the painting's second bay in the sun, then its last one, in shade and overgrown
    sunny, shaded = (brick(piece('wall-palace', (left, 108, left + 384, 563), tall), 0.2, 0.92) for left in (398, 1166))
    wall = broken(broken(two_bays(quieter_ground(sunny), shaded), 'left', 14), 'right', 20)

    return rooted(grown_over(wall, sunny.width), 4)


# where taller growth stands over the ends of the near walls, from the layer's own left edge
GROWN = [(384, 446), (596, 634), (676, 728)]
# the young growth before the palace wall's shaded bay: where, how wide each way, how tall
YOUNG = [(64, 9, 28), (82, 6, 18), (120, 10, 23)]


def quieter_ground(wall):
    """the bare brick behind each flying palace brought down to its shade, with its courses in it, so the
    carving is what is seen from far off and not the round of brick it stands on"""
    values = np.asarray(wall.convert('RGBA')).astype(float)
    red, green, blue = (values[..., i] for i in range(3))
    bare = (values[..., 3] > 0) & (red - green > 38) & (red > 120)
    bare[:22] = False
    course = np.arange(values.shape[0])[:, None] % 5 == 0
    values[bare, :3] = values[bare, :3] * 0.5 + np.array((122.0, 100.0, 80.0)) * 0.5
    values[bare & course, :3] *= 0.86

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')


def moat_near():
    # what the causeway leads through: kapok, broken shell, the palace wall; the eight-sided tower stands between
    # them in a layer of its own (sp_zone_moat_tower.py), and the north gate on the road itself
    start, foot = lead(0.45), 170
    width = 900 + start
    low = brick(piece('moat-near', (0, 430, 308, 621)), 0.22, 0.9)
    # a wall that starts or stops out in the open has come down there in steps, its stones at its foot
    fallen, ended = broken(low, 'left', 22, 5, seed=2), broken(low, 'right', 12, 5, seed=9)
    # past the marsh it runs on with other tufts on it than its neighbour's, and comes down before the ravine
    further = broken(repeated(low.crop((4, 0, low.width - 5, low.height)), low.width, 31), 'right', 26, 5, seed=14)
    kapok = brick(piece('moat-near', (823, 86, 1240, 621)), 0.16)
    shell, landing = (brick(one, 0.16, 1.0, 0.8) for one in (ruin(), low_wall()))
    grass = undergrowth(width, foot, seed=17, share=0.16, tall=(7, 17), every=6)

    near = strip(900, [
        (landing, 16, foot + 3), (shell, 602, foot), (kapok, 400, foot - 2),
        (fallen, 180, foot), (palace_wall(), 214, foot - 2), (thicket((140, 40), YOUNG, 5), 214, foot), (broken(ended, 'left', 30, 4, seed=3), 372, foot), (low, 560, foot),
        (low, 664, foot), (further, 736, foot), (landing, 798, foot + 5), (watch_hut(), 402, foot - 3),
    ], start=start)
    tall = undergrowth(width, foot + 1, seed=29, share=0.18, tall=(14, 27), every=7)
    for left, right in GROWN:
        near.alpha_composite(tall.crop((left, 0, right, tall.height)), (left, 216 - tall.height))

    bank = [(grass, 0, 215), (far_bank(width, 15), 0, foot + 9)]

    return strip(width, [(dusted(near, SKY, 0.26, (70, 168)), 0, 215), *bank])


def moat_water():
    start, shore = lead(0.6), 172
    width = 1060 + start
    lotus = [(x, 12 + x * 13 % 34, 11 + x % 4 * 2) for x in range(20, width, 74)]
    still = water(width, HEIGHT - shore, 13, lotus=lotus, lit=1.2)
    reeds = undergrowth(width, 176, seed=23, share=0.1, tall=(6, 13), every=9)

    return strip(1060, [(reeds, None, 215), (still, None, 215)], start=start)


FRONT = {'reeds': (14, 276, 224, 672), 'lotus': (224, 288, 577, 672), 'grass': (920, 432, 1194, 672), 'post': (584, 394, 936, 672)}


def water_edge(width, row, places, drawn=()):
    # reeds and lotus standing in the near water, dark, only their heads in the picture; what is `drawn` already
    # stands as it is, on the strip's last row
    items = []
    for name, x in places:
        if name in drawn:
            items.append((drawn[name], x, 215))
            continue

        cut = piece('moat-front', FRONT[name])
        items.append((silhouette(folded(cut, 16), DARK, 0.42, RIM), x, row + round(cut.height * 0.42)))

    return strip(width, items)


FRONT_AT = (-8, 26, 236, 470, 560, 760, 905, 1100, 1240, 1420, 1590, 1760)


def moat_front():
    # its last three pass over the dry road out: straw there, not lotus
    names = 'reeds grass lotus reeds post grass lotus reeds grass grass grass grass'.split()

    return water_edge(1827, 222, zip(names, FRONT_AT), {'lotus': near_lotus()})


def moat_front_b():
    # the nearer run, which is past before the road leaves the water
    names = 'reeds grass lotus reeds post grass lotus reeds grass lotus post reeds'.split()

    return water_edge(1827, 222, zip(names, FRONT_AT), {'lotus': near_lotus()})


LAYERS = {
    'moat-far': moat_far, 'moat-mid': moat_mid, 'moat-near': moat_near, 'moat-water': moat_water, 'moat-front': moat_front,
    'moat-front-b': moat_front_b,
}

# the lit hut's lamp and the creeper's sunlit leaves, that the greys of a wide strip would crowd out of its palette
LAMP = [(201, 140, 94), (243, 187, 97), (243, 233, 200)]
KEPT = {'moat-near': lambda: image(np.array([[(*tone, 255) for tone in LAMP + CREEPER]], float))}

# rows of clear sky left out of a low picture
TOPS = {'moat-water': 158, 'moat-front': 150, 'moat-front-b': 150}

if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        done = finished(LAYERS[name](), name, keep=KEPT.get(name, lambda: None)(), top=TOPS.get(name, 0))
        if name in ('moat-far', 'moat-mid', 'moat-near'):
            # the middle wood is seen past everything: one pass keeps its leaves
            path = MOAT_FOLDER / f'{name}.png'
            despeckled(path, 1 if name == 'moat-mid' else 2)
            stored(Image.open(path), path)
        if name == 'moat-mid':
            broken_top(path)
        print(name, done.size)
