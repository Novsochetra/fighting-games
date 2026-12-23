"""What of the vault broke off over the squeeze and never came down: a few long roof stones, each at its own angle, jammed
between the course that still holds and the heap (bm_scene_pass_vault.py), dark gaps and a root or two between them. They
lie over the line the vault ends on and over the heap's own top, so neither is seen to stop.
"""
from dataclasses import dataclass

import numpy as np

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank, lay
from bm_scene_pass_road import SLID, SLID_OVER


@dataclass
class Stone:
    middle: tuple
    size: tuple
    lean: float
    ink: str
    base: float
    # how far down its face its mason's groove runs, none at 0
    groove: float = 0


# the farthest back first, on the heap's own columns and rows
STONES = (
    Stone((66, 0), (30, 13), 9, 'warm', 0.3), Stone((128, -2), (34, 14), -7, 'damp', 0.29), Stone((29, -5), (38, 13), -11, 'slate', 0.31, 0.2),
    Stone((154, 6), (27, 17), 13, 'slate', 0.33), Stone((49, 5), (35, 15), 17, 'slate', 0.4, -0.15), Stone((84, 1), (41, 17), -19, 'slate', 0.42, 0.1),
    Stone((114, 5), (39, 16), 12, 'slate', 0.38, -0.1), Stone((139, 9), (24, 12), -24, 'damp', 0.42),
)
# the roots that hang out of the gaps: their points, how thick
ROOTS = (
    (((67, 2), (69, 12), (66, 21), (68, 31)), (2.6, 1)), (((70, 6), (74, 15), (73, 24)), (1.6, 1)),
    (((98, 8), (96, 17), (99, 25), (97, 36)), (2.4, 1)), (((129, 9), (131, 18), (128, 28)), (2, 1)),
)
LINE = 0.04


def faced(stone, shape, seed):
    """One stone: its light over the whole picture, nothing where it is not. Lit along what looks up and at its left end,
    dark where it turns down, its corners broken and no edge of it ruled."""
    tall, wide = shape
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    turn = np.radians(stone.lean)
    across, down = x - stone.middle[0], y - stone.middle[1] - SLID_OVER
    along, over = across * np.cos(turn) + down * np.sin(turn), down * np.cos(turn) - across * np.sin(turn)
    half, deep = stone.size[0] / 2, stone.size[1] / 2
    rough = noise((wide, tall), (6, 5), seed) * 1.3 + noise((wide, tall), (13, 11), seed + 1) * 1.4
    inside = (np.abs(along) + rough < half) & (np.abs(over) + rough * 0.7 < deep)
    # the two corners it broke off by
    inside &= (half - along) + (deep - over) * 0.9 > 5 + 2 * rough
    inside &= (half + along) + (deep + over) * 0.8 > 4 - rough

    light = stone.base + 0.05 * noise((wide, tall), (9, 4), seed + 2) + 0.04 * noise((wide, tall), (3, 2), seed + 3) - 0.1 * over / deep - 0.06 * along / half
    if stone.groove:
        row = np.round(over - stone.groove * deep)
        light += np.select([row == 0, row == 1, row == 4], [-0.17, 0.12, -0.1], 0)

    up, left = inside & ~np.roll(inside, 1, 0), inside & ~np.roll(inside, 1, 1)
    second = inside & ~up & np.roll(up, 1, 0)
    light = np.where(second, light + 0.13, np.where(left & (over < 0), light + 0.16, light))
    light = np.where(up, np.where(noise((wide, tall), (7, 5), seed + 4) > -0.5, light + 0.32, light + 0.12), light)
    under = inside & ~(np.roll(inside, -1, 0) & np.roll(inside, -1, 1))
    light = np.where(under, LINE, np.where(inside & np.roll(under, -1, 0), light - 0.12, light))

    return np.where(inside, np.clip(light, LINE, 0.86), np.nan), inside


def jammed(heap):
    """The heap's own drawing with them on it, `SLID_OVER` rows taller."""
    wide, tall = SLID[0], SLID[1] + SLID_OVER
    out, tops = lay(blank(wide, tall), heap, 0, SLID_OVER), np.zeros((tall, wide), bool)
    for i, stone in enumerate(STONES):
        light, inside = faced(stone, (tall, wide), 71 + 9 * i)
        # the dark it is wedged in: a line round it, deeper under it
        round_it = np.zeros(inside.shape, bool)
        for down, across in ((1, 0), (2, 0), (3, 1), (0, 1), (0, -1), (-1, 0), (1, 2)):
            round_it |= np.roll(inside, (down, across), (0, 1))

        round_it &= ~inside
        round_it[:, [0, 1, 2, -3, -2, -1]] = False
        out.light[round_it], out.ink[round_it] = LINE, 'slate'
        out.light[inside], out.ink[inside] = light[inside], stone.ink
        tops = (tops & ~inside) | (inside & ~np.roll(inside, 1, 0))
        if i == 3:
            hung(out)

    return mossed(out, tops)


def hung(out):
    """The roots come out behind the nearest of them."""
    for i, (points, thick) in enumerate(ROOTS):
        grow(out, [(x, y + SLID_OVER) for x, y in points], thick, 5 + i, base=0.46)


def mossed(out, tops, seed=33):
    """Moss on some of what looks up, a row deep at its ends and two in its middle."""
    grows = noise((out.width, out.height), (15, 9), seed)
    for down, least, light in ((0, 0.25, 0.7), (1, 0.5, 0.46)):
        mine = np.roll(tops & (grows > least), down, 0) & (out.light > LINE) & (out.ink != 'root')
        out.ink[mine], out.light[mine] = 'moss', light

    return out
