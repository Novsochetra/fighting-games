"""The shafts the rides pass through, the hill cut open: their measures, and the zones' own matters
laid over them on the world's columns and rows.

A shaft is a picture with the deck's middle on its column `deck`; heights are counted up from the row
`foot`, where the zone under it ends, and it may run on `under` it, as a wall behind that zone. The masses either side stand in the hero's own plane, the wall behind him lies darker, and
every edge runs along whole stones.
"""
from types import SimpleNamespace

import numpy as np

from pd_kit_blocks import pitted
from pd_kit_masonry import courses
from pd_rides_fields import KITS
from pd_rides_matter import calmed, cells, noise, ramp, shaded, spread

LATERITE = ramp('#1c1210', '#331d18', '#4c2b21', '#683a2a', '#844b34', '#a16042', '#c07c55')
RUSTY = ramp('#1c1210', '#371b12', '#54281a', '#723822', '#904a2b', '#ae6038', '#cc7f50')
PALE = ramp('#211714', '#3d2b22', '#5a4131', '#785a43', '#967558', '#b49070', '#d0ae8c')
STONES = ramp('#1a100e', '#3a1c14', '#5b2b1b', '#7f4027', '#a35836', '#c2764a', '#dc9a68')
EARTH = ramp('#1a100e', '#301a14', '#48271c', '#623624', '#7d482e', '#995e3c', '#b67a50')
LINING = dict(base=3.3, joint=0.5, joint_tone=0.5, round=0.5, own=0.45, rough=0.55, broad=0.5, edge=0.8, faint=0.4)
RUBBLE = dict(base=3.4, joint=0.8, joint_tone=0.2, round=1.2, own=0.4, rough=0.5, broad=0.3, edge=0.8)
SOIL = dict(base=2.7, joint=0.5, joint_tone=1.2, round=0.9, own=0.5, rough=0.6, broad=0.4, edge=0.5, faint=0.15)

# the hoist's: 930 rows of shaft, over them the 64 the hole in the terrace shows once it is up, and
# under them its mouth in the cave's roof.
# `edges`: [height, how far out the shaft's edge stands from the deck's middle]
HOIST = SimpleNamespace(
    width=600, height=1066, foot=994, deck=276, over=64, lining=(248, 566), head=(758, 4), cave=(-999, 258),
    straight=((248, 560), (758, 1200)), ring=128, chimney=(-192, 46, 120), dark=(520, 0.35),
    left=[(-216, 88), (-60, 92), (0, 82), (40, 86), (92, 96), (112, 150), (196, 158), (214, 112), (240, 94), (250, 86), (564, 86),
          (572, 100), (640, 92), (700, 104), (752, 98), (764, 80), (800, 80), (806, 70), (1000, 70)],
    right=[(-216, 104), (0, 112), (60, 104), (130, 116), (180, 98), (236, 104), (250, 86), (564, 86), (570, 104), (650, 112),
           (720, 94), (752, 100), (764, 80), (800, 80), (806, 70), (1000, 70)],
)
# the fall's, from the quarry's yard down into the cave
FALL = SimpleNamespace(
    width=680, height=820, foot=748, deck=340, over=64, lining=(250, 470), head=(504, 20), cave=(-999, 262),
    straight=((250, 470),), ring=112, chimney=None, dark=(420, -0.45),
    left=[(-80, 84), (0, 92), (70, 118), (150, 96), (236, 112), (252, 72), (468, 72), (480, 92), (560, 78), (640, 58), (684, 46), (760, 44)],
    right=[(-80, 92), (0, 118), (60, 96), (150, 124), (236, 98), (252, 72), (468, 72), (480, 88), (560, 96), (640, 62), (684, 46), (760, 44)],
)


def reach(shaft, places, up, wander):
    ups, outs = zip(*places)
    smooth = np.interp(up, ups, outs)
    row = np.clip(shaft.foot - up, 0, shaft.height - 1).astype(int)
    masonry = np.any([(up > low) & (up < high) for low, high in shaft.straight], axis=0)

    return smooth + np.where(masonry, 0, wander[row] * 7)


def in_opening(shaft, place, wider=0, seed=4):
    """Whether each stone lies in the shaft's open middle, or within `wider` of it, by its own middle."""
    up, across = shaft.foot - place['y'], place['x'] - shaft.deck
    wander = [noise((shaft.height, 8), (lattice, 8), seed + i)[0] for i, lattice in enumerate((26, 22))]

    left, right = reach(shaft, shaft.left, up, wander[0]), reach(shaft, shaft.right, up, wander[1])
    middle = (across > -left - wider) & (across < right + wider)
    if shaft.chimney is None:
        return middle

    # a second way up in the rock beside it, closing as it climbs
    where, half, tall = shaft.chimney
    share = np.clip(1 - up / tall, 0, 1) ** 0.5

    return middle | (np.abs(across - where + np.sin(up / 13) * 4) < half * share + wider * (share > 0))


def picked(field, seed, share):
    """Which stones of a tile are cut from other matter than their neighbours."""
    return np.random.default_rng(seed).random(field['count'])[field['stone']] < share


def lining(width):
    """The well's laterite, its courses a hand and a half tall."""
    talls = (13, 12, 14, 13, 12, 14, 13, 14, 12, 13, 13, 14, 12, 13, 14, 12, 13, 13, 12, 14, 13, 12, 14, 13, 12, 14)
    blocks = courses((width, sum(talls)), talls, (19, 32), 31, worn=0.75)

    return blocks, pitted(calmed(shaded(blocks, LINING)), dict(count=1000), 7)


def of_kit(name, size, start):
    """A zone's own wall over the picture, and its odd stones apart."""
    field, tones, colours, (odd, odd_tones, odd_colours) = KITS[name]()
    some = np.where(odd[field['stone']], odd_tones, np.nan)

    return (spread(field, tones, size, start), colours), (spread(field, some, size, start), odd_colours)


def matters(shaft, foot_from, head_from, head):
    """Every matter over the whole picture, as tones and stones' middles, with its ramp; `odd_...`
    are the stones of a wall that are cut from other matter. `foot_from` and `head_from` are the
    world's column on the picture's first one, by the zone at its foot (whose screen begins under it)
    and the zone at its head (whose screen ends over it, and whose kit is `head`)."""
    size = (shaft.width, shaft.height)
    rubble = cells((296, 208), (21, 15), 43, sizes=0.5, warp=2.4, jitter=0.45)
    clods = cells((296, 208), (12, 9), 41, sizes=0.6, warp=2.0, jitter=0.45)
    blocks, laid = lining(shaft.width)
    course = (0, -(shaft.foot - shaft.lining[1]) % len(laid))
    some = lambda tones, seed, share: np.where(picked(blocks, seed, share), tones, np.nan)
    out = dict(
        lining=(spread(blocks, laid, size, course), LATERITE),
        odd_lining=(spread(blocks, some(laid, 3, 0.2), size, course), RUSTY),
        pale_lining=(spread(blocks, some(laid + 0.3, 9, 0.08), size, course), PALE),
        earth=(spread(clods, calmed(shaded(clods, SOIL)), size), EARTH),
        stones=(spread(rubble, calmed(shaded(rubble, RUBBLE)), size, (40, 9)), STONES),
    )
    out['cave'], out['odd_cave'] = of_kit('cave', size, (foot_from, -shaft.foot))
    out['head'], out['odd_head'] = of_kit(head, size, (head_from, 216 - shaft.over))

    return out


def band_of(shaft, place, low, high, seed, rough=9):
    """Stones between two heights, the border between two matters broken along whole stones."""
    up = shaft.foot - place['y']
    column = np.clip(place['x'], 0, shaft.width - 1).astype(int)
    wave = noise((shaft.width, 8), (34, 8), seed)[0][column] * rough

    return (up + wave * (low > 0) >= low) & (up + wave * (high < shaft.foot) < high)
