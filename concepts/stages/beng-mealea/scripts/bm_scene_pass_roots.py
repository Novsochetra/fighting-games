"""The roots that come down through the vault: thin ones over every broken lip, a thick bundle beside the
fallen heap, and the great ones a tree has let down the hoist's shaft.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_roots.py
"""
import numpy as np

import bm_props_lines
from bm_art import save
from bm_props_lines import STEPS as SHORT, along, grow
from bm_props_matter import Drawing, blank, cropped, lay, put
from bm_scene_pass_lips import LIP, under_stone
from bm_scene_pass_stone import painted

FOLDER = 'backdrops/beng-mealea/dress'


def wander(random, x, top, foot, reach, bends):
    """A way down that never keeps to a line: a point every so often, each off to one side of the last."""
    rows = np.linspace(top, foot, bends + 1)
    side = random.choice((-1, 1))
    out = [(x, top)]
    for row in rows[1:]:
        x += side * random.uniform(0.35, 1) * reach
        side = -side if random.random() < 0.72 else side
        out.append((x, row))

    return out


def curtain(width, height, strands, seed, hairs=4):
    """Strands are (where from, how far down, how thick): the ones behind first, thin hairs off each."""
    out, random = blank(width, height), np.random.default_rng(seed)
    for i, (x, down, thick) in enumerate(strands):
        way = wander(random, x, -2, down, 2.4 + thick * 0.5, max(3, round(down / 15)))
        for _ in range(round(hairs * thick / 4)):
            px, py = way[int(random.integers(1, len(way)))]
            off = random.choice((-1, 1)) * random.uniform(4, 9)
            grow(out, ((px, py), (px + off * 0.7, py + 6), (px + off, min(height - 1, py + random.uniform(12, 22)))), (1.6, 1), seed + 40 + i, press=False)

        grow(out, way, (thick, 1), seed + i, base=0.5 + 0.05 * (i % 3))

    return out


# the trunk is one line from the rim of the hoist's shaft (bm_scene_hoist.py) to the hall's floor, on the
# shaft's own rows and columns, thickest where it comes through the vault. Its picture in the hall starts at
# GREAT_AT
GREAT_AT, GREAT_SIZE = (310, 681), (92, 190)
TRUNK = ((452, -6), (438, 62), (458, 140), (444, 226), (436, 306), (428, 384), (425, 452), (418, 520), (400, 582), (372, 638), (354, 684), (353, 712), (357, 742), (352, 770), (356, 799))
THICK, THICKEST = (11, 20, 13), 0.82
# the thin ones beside it: where each comes out, on the row its own stone under the cornice ends on
# (bm_scene_pass_ring.py, `corbels`), how far down it goes and how thick it is
BESIDE = (70, 42, 118, 4), (12, 45, 96, 4), (82, 40, 80, 3)
# `grow` weighs every pixel against every step of the line, and a line this long needs many: it is grown in
# bands, each no wider than the trunk needs there
BAND, REACH, STEPS = 45, 20, 1500


def trunk(out, left, top):
    """The trunk on a picture whose corner is at `left`, `top` of the shaft: in two stretches, as `grow` thins
    a line one way only."""
    first, most, last = THICK
    stretches = (((first, first + (most - first) / THICKEST), (0, THICKEST)), ((last + (most - last) / (1 - THICKEST), last), (THICKEST, 1)))
    course, bm_props_lines.STEPS = along(TRUNK, np.linspace(0, 1, STEPS)), STEPS
    for row in range(0, out.height, BAND):
        rows = slice(row, min(out.height, row + BAND))
        near = course[np.abs(course[:, 1] - top - row - BAND / 2) < BAND, 0]
        if not len(near):
            continue

        columns = slice(max(0, int(near.min()) - REACH - left), max(0, min(out.width, int(near.max()) + REACH - left)))
        part = Drawing(out.light[rows, columns], out.ink[rows, columns])
        line = [(x - left - columns.start, y - top - row) for x, y in TRUNK]
        for thick, stretch in stretches:
            grow(part, line, thick, 9, part=stretch, base=0.52)

    bm_props_lines.STEPS = SHORT

    return out


def great(seed=3):
    """As thick as a man: down the shaft, parted round a block it holds, and into the joints under it."""
    out = blank(*GREAT_SIZE)
    random = np.random.default_rng(seed)
    for x, under, down, thick in BESIDE:
        grow(out, wander(random, x, under, down, 4, 6), (thick, 1), seed + x, base=0.42)
        side = 1 if x < 40 else -1
        grow(out, ((x + side * 7, under - 9), (x + side * 5, under - 4), (x + side, under + 1), (x, under + 7)), (1.2, thick), seed + x + 1, base=0.46, press=False)

    for points, thick, base in (
        (((46, 108), (58, 126), (66, 146), (64, 168), (70, 189)), (10, 3), 0.44), (((44, 110), (30, 128), (22, 152), (25, 172), (17, 189)), (11, 3), 0.5),
        (((46, 112), (48, 134), (42, 158), (46, 189)), (8, 3), 0.46), (((62, 136), (76, 152), (80, 172)), (4, 1), 0.44),
        (((26, 138), (12, 154), (8, 176)), (4, 1), 0.52),
    ):
        grow(out, points, thick, seed + len(points) * 7, base=base)

    trunk(out, *GREAT_AT)
    for points, thick, base in ((((38, 36), (24, 58), (27, 86), (16, 116)), (6, 1), 0.56), (((48, 60), (62, 78), (60, 102)), (5, 1), 0.48)):
        grow(out, points, thick, seed + len(points) * 7, base=base)

    return mossy(out)


def mossy(out, seed=11, spots=((40, 104), (33, 124), (52, 120), (38, 72))):
    """Moss in the crook of it, where the wet runs."""
    random = np.random.default_rng(seed)
    for spot in spots:
        for _ in range(16):
            x, y = (round(value + random.normal(0, 2.6)) for value in spot)
            if not np.isnan(out.light[y, x]):
                put(out, np.full((1, 2), random.uniform(0.42, 0.8)), 'moss', x, y)

    return out


CURTAINS = {
    'roots-0': ((34, 46), ((8, 30, 3), (24, 38, 3), (15, 44, 4), (29, 22, 2)), 2),
    'roots-1': ((26, 32), ((6, 20, 2), (18, 30, 3), (12, 24, 2)), 5),
    'roots-2': ((46, 70), ((8, 46, 3), (38, 40, 3), (20, 68, 5), (30, 56, 4)), 9),
    'roots-3': ((22, 24), ((5, 16, 2), (15, 22, 2)), 14),
    # under the floors over the cellars: short, or they would hang in the faces of whoever goes there
    'roots-4': ((34, 17), ((6, 8, 2), (17, 16, 3), (28, 11, 2)), 22, 1),
    'roots-5': ((22, 14), ((6, 13, 2), (16, 7, 2)), 26, 1),
}


def swayed(out, side):
    """The roots gone to one `side` in the air, the farther down the more, and the stones they come out of still."""
    moved = blank(out.width, out.height)
    for row in range(out.height):
        down = max(0, row - LIP - 5) / (out.height - LIP - 5)
        aside = round(side * (1 + out.height / 60) * down ** 1.3)
        lay(moved, cropped(out, (0, row, out.width, row + 1)), aside, row)

    return moved


def pictures():
    out = {name: under_stone(curtain(*size, strands, seed, *hairs), [x for x, *_ in strands], seed) for name, (size, strands, seed, *hairs) in CURTAINS.items()}
    swaying = {f'{name}-{i + 1}': swayed(drawing, side) for name, drawing in out.items() for i, side in enumerate((1, -1))}

    return {**out, **swaying, 'great-root': great()}


if __name__ == '__main__':
    for name, drawing in pictures().items():
        print(save(painted(drawing), f'{FOLDER}/pass-{name}.png'))
