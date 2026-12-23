"""The last of the shaft before the court: under the sill of the raiders' hole the wall goes on as rough as the rest
of it, stone on stone, darker the nearer it is to the deck, with roots come out from under the sill and the two canes
the deck was steered by, lashed to a baulk. It lies over the picture the court's own mouth ends in, as far as the
ride alone shows that.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_throat.py

`ride/hoist-throat`, on the shaft's rows from its first one down, its left edge under the mouth's.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import BAMBOO, NEW_TIMBER, ROOT, ROPE, STONE, in_light
from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank, lay
from bm_scene_hoist_parts import timber
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import painted as inked
from bm_scene_pass_vault import stones_in
from bm_scene_pass_worn import facing

WIDE, TALL = 122, 120
HEAP = dict(
    slate=STONE['heap'], root=in_light(ROOT, 'heap'), moss=STONE['heap'], damp=STONE['heap'],
    new_timber=in_light(NEW_TIMBER, 'heap') * 0.86, bamboo=in_light(BAMBOO, 'heap') * 0.9, rope=in_light(ROPE, 'heap') * 0.9,
)
# between the stones on either side of the mouth, and the row it is whole down to; its right side ends in the open, so
# there it is torn deeper, and the end of every stone is in the shade
SIDES, WHOLE = (9, 92), 92
# a packing of them that no side of the picture cuts
SEED = 80
TORN, ENDS = (3, 8), (0.42, 0.62, 0.8)
CANES, BAULK = (24, 71), 96
# how light it is from the sill down
DEPTH = ((0, 0.16), (14, 0.28), (40, 0.48), (76, 0.68), (TALL, 0.74))
ROOTS = (
    (((36, 0), (39, 14), (34, 32), (41, 50), (37, 70)), 3.4, 3), (((37, 26), (46, 38), (44, 54)), 1.8, 4),
    (((58, 0), (55, 18), (60, 34), (56, 48)), 2.6, 6), (((14, 0), (17, 16), (13, 34), (18, 58), (14, 80)), 3, 9),
    (((82, 0), (79, 20), (83, 44), (78, 62)), 2.6, 12), (((88, 6), (97, 22), (94, 40), (103, 58), (101, 76)), 2.2, 15),
)


def stones():
    """Whole blocks from side to side and as far down as the wall of the ride needs help, no two in one tone."""
    x, y = np.arange(WIDE)[None], np.arange(TALL)[:, None]
    ragged = 4 * noise((WIDE, 16), (19, 16), 4)[0]
    torn = [much * noise((TALL, 16), (12, 16), seed)[0][:, None] for much, seed in zip(TORN, (5, 6))]
    inside = (x > SIDES[0] + torn[0]) & (x < SIDES[1] + torn[1]) & (y < WHOLE + ragged[None])
    out = rubble(WIDE, TALL, SEED, where=inside, inside=0.35, base=0.44, deep=0.07, form=0.46)
    random = np.random.default_rng(8)
    for _, rows, columns in stones_in(out.light)[1]:
        # a stone is as light as the depth its middle lies at, so no line of tone goes across them
        deep = np.interp(rows.mean() + random.uniform(-7, 7), *zip(*DEPTH))
        out.light[rows, columns] = out.light[rows, columns] * deep * random.uniform(0.9, 1.12)

    out.light = np.where(np.isnan(out.light), np.nan, out.light + 0.05 * noise((WIDE, TALL), (5, 3), 9))
    # the day over the deck comes down past its edges, on whatever looks up
    lit = facing(np.nan_to_num(out.light) > 0.1, (0, -1), 1) > 0
    out.light[lit] += 0.12 * np.interp(np.nonzero(lit)[0], (0, 30, 90), (0.3, 1, 1.2))
    out.light = np.clip(out.light, 0.02, 0.82)

    return ended(out)


def ended(out):
    """The end of each stone on the open side, a few columns deep and darker to the last of them, and a line round it."""
    solid = ~np.isnan(out.light)
    # how far it still is to the open air on the right of a pixel
    left = solid[:, ::-1].cumsum(1)[:, ::-1]
    for i, much in enumerate(ENDS):
        out.light[solid & (left == i + 2)] *= much

    out.light[solid & (left == 1)] = 0.04
    foot = solid & ~np.vstack([solid[1:], np.zeros((1, WIDE), bool)]) & (np.arange(WIDE) > SIDES[1] - 6)
    out.light[foot] = 0.04

    return out


def cane(out, x, seed):
    """One of them, from under the sill to the baulk: a round pole in joints, its light on the left."""
    for row in range(BAULK + 3):
        shade = np.interp(row, *zip(*DEPTH)) + 0.1
        for across, tone in enumerate((0.05, 0.92, 0.7, 0.5, 0.05)):
            knot = (row + seed) % 27 in (0, 1)
            out.light[row, x - 2 + across] = tone if tone < 0.1 else tone * shade * (0.55 if knot else 1)
            out.ink[row, x - 2 + across] = 'bamboo'


def lashed(out, x):
    """The rope round a cane and the baulk behind it."""
    for turn in range(3):
        row = BAULK - 5 + turn * 4
        for across in range(-4, 5):
            slant = row + (across + 4) // 4
            out.light[slant:slant + 2, x + across], out.ink[slant:slant + 2, x + across] = (0.86, 0.5), 'rope'
            out.light[slant + 2, x + across], out.ink[slant + 2, x + across] = 0.1, 'rope'


def throat():
    out = stones()
    for points, thick, seed in ROOTS:
        grow(out, points, (thick, 1), seed, base=0.34)

    # every root is as dark as what it lies on
    root = out.ink == 'root'
    out.light[root] = (out.light * np.interp(np.arange(TALL)[:, None], (0, 20, 60, TALL), (0.3, 0.5, 0.9, 1)))[root]
    wood = blank(WIDE, TALL)
    timber(wood, (10, BAULK), (86, BAULK + 1), 8, 5, base=0.4)
    for i, x in enumerate(CANES):
        cane(wood, x, i * 11)
        lashed(wood, x)

    return lay(out, wood)


if __name__ == '__main__':
    pixels = np.asarray(inked(throat(), HEAP))
    print(save(Image.fromarray(pixels), 'backdrops/beng-mealea/ride/hoist-throat.png', most=80))
