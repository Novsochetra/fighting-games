"""Cells that break a tile body's grid (the quality review's F3, S2, C2, E2): brown-slate joints in
the top courses, packed earth, a root strand wandering through a block, a band of strata, one big
dark stone for the deep, a lit ledge with straw on it. Each takes a cell or a palette and gives a
16 x 16 cell; `tiles.py` mixes them into the courses so no two neighbours read the same.
"""
import numpy as np

import kit_paint as paint
from kit_cells import BLOCK
from pv_cut import array, picture
from ramps import rgb

ROOT = ('#3a2a22', '#5a3a26', '#8a5634')
STRAW = ('#7a7434', '#b58450', '#e8c060')


def joints_to(cell, colour='#4a3a30', share=0.15):
    # the darkest pixels of a cell (its joints) take a warm brown-slate instead of navy
    values = array(cell)
    light = values[..., :3].mean(axis=2)
    dark = light <= np.quantile(light, share)
    values[dark, :3] = rgb(colour)

    return picture(values)


def lifted(cell, share=0.15):
    values = array(cell)
    values[..., :3] += (255 - values[..., :3]) * share

    return picture(values)


def packed_earth(palette, seed):
    # earth tamped hard, a few pebbles caught in it
    rng = np.random.default_rng(seed)
    tones = np.array([rgb(colour) for colour in palette], dtype=float)
    values = np.zeros((BLOCK, BLOCK, 4))
    values[..., 3] = 255
    values[..., :3] = tones[rng.integers(1, len(tones) - 1, (BLOCK, BLOCK))] * 0.3 + tones[1] * 0.7
    for _ in range(3):
        y, x = rng.integers(2, BLOCK - 3, 2)
        values[y:y + 2, x:x + 2, :3] = tones[-1]
        values[y + 2, x:x + 2, :3] = tones[0]

    return picture(values)


def root_strand(cell, seed):
    # a root wandering down through the block, dark with a lit side
    rng = np.random.default_rng(seed)
    values = array(cell)
    x = int(rng.integers(3, BLOCK - 4))
    for y in range(BLOCK):
        values[y, x, :3] = rgb(ROOT[1])
        values[y, x + 1, :3] = rgb(ROOT[2]) if y % 3 else rgb(ROOT[1])
        values[y, max(0, x - 1), :3] = rgb(ROOT[0])
        x = int(np.clip(x + rng.integers(-1, 2) * (y % 2), 2, BLOCK - 3))

    return picture(values)


def big_stone(palette, seed):
    # one stone filling the cell, darker toward its foot: the deep courses in larger stones
    face, light, joint = palette

    return paint.block_cell(face, light, joint, seed + 90)


def strata_cells(palette, seed, count=8):
    strip = paint.strata_strip(palette, seed)

    return [strip.crop((i * BLOCK, 0, (i + 1) * BLOCK, BLOCK)) for i in range(count)]


def ledge_with_straw(cell, seed):
    # a ledge in the bedrock: its top a lit line, a tuft of straw on it
    rng = np.random.default_rng(seed)
    values = array(cell)
    row = int(rng.integers(5, 10))
    values[row, :, :3] = values[row, :, :3] * 0.5 + np.array(rgb('#f2843c')) * 0.5
    values[row + 1, :, :3] *= 0.6
    x = int(rng.integers(3, 10))
    for i, tone in enumerate(STRAW):
        values[row - 1 - i, x + i:x + i + 2, :3] = rgb(tone)
        values[row - 1 - i, x - i, :3] = rgb(tone)

    return picture(values)


def torn_right(cell, seed, hot='#f2843c'):
    # a face torn rather than ruled: each course's strata end at their own depth, 0-5 px short of
    # the cell's right side, the broken ends catching the sunset
    rng = np.random.default_rng(seed)
    values = array(cell)
    row = 0
    while row < BLOCK:
        run = int(rng.integers(2, 5))
        cut = int(rng.integers(0, 6))
        if cut:
            values[row:row + run, BLOCK - cut:, 3] = 0
        values[row:row + run, BLOCK - cut - 1, :3] = rgb(hot)
        row += run

    return picture(values)


def edged_block(cell, seed):
    # a block with its lit top and right edge a pixel lighter, its foot darker, and every third one
    # mottled in two tones
    values = array(cell)
    values[0, :, :3] += (255 - values[0, :, :3]) * 0.25
    values[:, -2, :3] += (255 - values[:, -2, :3]) * 0.25
    values[-2, :, :3] *= 0.75
    if seed % 3 == 0:
        rng = np.random.default_rng(seed)
        spots = rng.random((BLOCK, BLOCK)) < 0.18
        values[spots, :3] *= 0.86

    return picture(values)


def strata_crops(palette, count=8, thick=(2, 7)):
    # eight different crops of eight different runs of strata, so no deep cell repeats another
    return [paint.strata_strip(palette, 40 + i, thick=thick).crop((16 * i, 0, 16 * i + BLOCK, BLOCK)) for i in range(count)]
