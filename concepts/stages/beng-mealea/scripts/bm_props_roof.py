"""The roof that gives way: the weak capping stones a dive or a thrown raider breaks, and the stretch
over the Passages that goes by itself when the roofs are won."""
import numpy as np

from bm_pieces import labelled
from bm_props_bits import beam
from bm_props_matter import blank, cleared_at, put
from bm_props_shapes import crack, stone

CAPS = (0, 17, 36, 54)
WEAK = (72, 24)


def caps(seed, moves=((0, 0),) * 4, foot=True):
    """Four capping stones of the ridge in a row, each moved (down, short) as it tilts."""
    out = blank(*WEAK)
    if foot:
        put(out, stone(70, 8, seed + 9, base=0.3, wear=0), 'stone', 1, 13)

    for i, (left, right) in enumerate(zip(CAPS, (*CAPS[1:], 71))):
        down, lean = moves[i]
        middle, wide = (left + right) / 2, right - left + 1
        if lean:
            slope = np.radians(lean)
            reach = np.array([np.cos(slope), np.sin(slope)]) * (wide / 2 - 0.5)
            beam(out, (middle, 7 + down) - reach, (middle, 7 + down) + reach, 14, 'stone', seed + i, base=0.56)
        else:
            put(out, stone(wide, 15, seed + i, base=0.56, corner=2), 'odd_stone' if i == 2 else 'stone', left, down)

    return out


def cracked(out, spots, seed):
    for i, (x, y, steps) in enumerate(spots):
        crack(out.light, (x, y), steps, seed + i)

    return out


def roof_weak():
    """Whole but for hair cracks; split; the stones that fall out; and the bitten ends that stay, which
    the engine draws behind the third while it drops."""
    cracks = ((12, 1, 9), (28, 1, 13), (30, 5, 6), (46, 1, 12), (61, 2, 8))
    first = cracked(caps(5), cracks, 3)
    second = cracked(caps(5, ((0, 0), (1, 0), (2, 0), (0, 0))), (*cracks, (24, 2, 12), (42, 3, 12), (50, 2, 11), (57, 1, 12)), 3)
    third = blank(*WEAK)
    for i, (middle, row, half, lean) in enumerate(((19, 8, 7, 16), (33, 11, 8, 30), (45, 12, 7, -24), (56, 8, 5, -12))):
        reach = np.array([np.cos(np.radians(lean)), np.sin(np.radians(lean))]) * half
        beam(third, (middle, row) - reach, (middle, row) + reach, 13, 'odd_stone' if i == 2 else 'stone', 7 + i, base=0.56)

    last = caps(5)
    x, y = np.meshgrid(np.arange(WEAK[0]), np.arange(WEAK[1]))
    bite = 9 + 3 * np.sin(y * 0.9) + y * 0.18
    cleared_at(last, (x > bite) & (x < WEAK[0] - 1 - bite - np.cos(y * 1.3) * 2))
    torn_edge(last)

    return [first, second, third, last]


def torn_edge(out):
    """Raw stone where it broke: its new edge dark, pale just inside, no crumb left in the air."""
    labels, count = labelled(~np.isnan(out.light))
    for label in range(1, count + 1):
        if (labels == label).sum() < 40:
            cleared_at(out, labels == label)

    solid = ~np.isnan(out.light)
    for hand in (1, -1):
        beside = np.roll(solid, hand, 1)
        edge = solid & ~beside
        out.light[edge] = 0.05
        inner = solid & np.roll(edge, hand, 1)
        out.light[inner] = np.clip(out.light[inner] + 0.18, 0.2, 1)

    return out


def corbels(seed):
    """The end of the roof: its capping stones over courses that step in toward the vault."""
    out = blank(80, 32)
    for i, (inset, top, tall) in enumerate(((14, 24, 8), (9, 17, 8), (4, 11, 7))):
        left = inset
        while left < 80 - inset - 4:
            wide = min(12 + (left * 7 + i * 5) % 9, 80 - inset - left)
            wide = wide if 80 - inset - left - wide > 5 else 80 - inset - left
            put(out, stone(wide, tall, seed + left + i, base=0.44 - 0.04 * i, wear=0), 'stone', left, top)
            left += wide - 1

    left = 0
    for i, wide in enumerate((17, 16, 18, 15, 18)):
        put(out, stone(wide, 13, seed + 40 + i, base=0.58, corner=2), 'odd_stone' if i == 3 else 'stone', left, 0)
        left += wide - 1

    return out


def roof_break():
    """The roof that lets the heroes into the Passages: cracked, sagging on a dark split, gone."""
    first = cracked(corbels(3), ((22, 1, 12), (40, 1, 28), (43, 9, 14), (57, 2, 14)), 6)
    second = corbels(3)
    x = np.arange(80)
    sag = np.clip(6 - np.abs(x - 40) / 4.2, 0, 6).round().astype(int)
    for column in x:
        for values, empty in ((second.light, np.nan), (second.ink, '')):
            down = sag[column]
            values[down:, column] = values[:32 - down, column].copy()
            values[:down, column] = empty

    cracked(second, ((18, 1, 14), (29, 4, 20), (52, 4, 20), (62, 1, 14)), 9)
    y, across = np.mgrid[0:32, 0:80]
    split = np.abs(across - 40 - np.sin(y * 0.8) * 1.4) < 1 + y * 0.05
    cleared_at(second, split)
    last = corbels(3)
    bite = 22 - y * 0.34 + 1.7 * np.sin(np.maximum(y, 4) * 0.55 + 1)
    cleared_at(last, (across > bite) & (across < 79 - bite - np.cos(np.maximum(y, 3) * 0.8) * 1.6))

    return [first, torn_edge(second), torn_edge(last)]
