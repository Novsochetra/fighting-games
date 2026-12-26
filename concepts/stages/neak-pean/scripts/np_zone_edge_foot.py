"""The foot of the great tree's bank and the two basins beside it, one painting (`rework/edge-tree-pools`):
the basins as they are painted, and under the bank's caves the courses of their wall, which run on to the
left stone after stone, each piece cut along its joints."""
from functools import lru_cache

import numpy as np
from PIL import Image

import np_zone_edge_stone as stones
from np_art import graded
from np_settle import settled
from np_zone_edge_wall import lay

# where the painting's first column and row lie on the road: its kerbs under the road's two levels
OFFSET, TOP = 679, 129
# its own bank, which the great tree's stands in place of, but for its lowest courses
BANK, COURSES = 15, 40
# nothing of the bank stands beside the small basin over its near kerb; the long one's notch is open to the lake
KERB, NOTCH = 26, (35, slice(111, 121))
# the mossy course once more, under the wall where the lake would show the old rock: its columns between the tuft
# and the fall and its first row in the painting, and how far it reaches under the lake's line
MOSSY, SUNK = (35, 111, 53), 2
# the wall's pieces: (first column, last, first row), and how they follow each other from the basins on, each
# turned round or not and sunk so many rows, for the bank has settled on them unevenly
TUFTED, HOLED, PLAIN, LICHEN = (0, 34, 43), (34, 69, 43), (69, 109, 43), (121, 143, 44)
RUN = [(LICHEN, True, 1), (PLAIN, False, 4), (HOLED, True, 0), (TUFTED, False, 3), (PLAIN, True, 1),
       (HOLED, False, 2), (LICHEN, False, 0)]
# where the run ends in the old rock behind the sluice's pillar: the first column left of its last piece, row by row
TEETH = [13, 14, 13, 5, 4, 3, 3, 3, 3, 4, 4, 5, 13, 12, 13, 14, 13, 12, 13, 14]
ENDS = OFFSET - sum(end - start for (start, end, _), _, _ in RUN)
# the row the courses stand on: the lake is over what lies lower
STANDS = 197
# the earth hangs over their top by so many rows
OVERHANG = [0, 0, 1, 2, 1, 1, 0, 0, 0, 1, 1, 0, 2, 3, 3, 2, 1, 0, 0]
# damp and in the tree's shade; the kerbs alone keep the morning
DAMP = dict(multiply=(0.84, 0.8, 0.74), saturation=0.92)
KERBED = [(BANK, 49, 38), (49, 156, 46)]
OUTLINE = 130
# seen square from the side a basin shows its near kerb and the water brimming over it, no far rim: (first
# column, last, first row of the water)
BRIMS = [(20, 49, 31), (54, 147, 39)]
# where the small one runs over into the long one
LIP = (31, slice(44, 53))
SURFACE, UNDER = (70, 108, 86), (44, 74, 58)
# the near kerbs in the wall's own brown, but for single stones the sun still finds
KERBS = [(16, 48, 33, 37), (47, 111, 40, 45), (121, 156, 40, 45)]
SUNNY = [(22, 26), (57, 64), (90, 97), (127, 133)]
KERB_DIM, SUN_DIM, PALE, HELD = 0.8, 0.94, 150, 0.45


@lru_cache(maxsize=None)
def painted():
    whole = stones.cut('edge-tree-pools', 192, 48)

    return settled(whole.crop(whole.getbbox()), 0.02)


@lru_cache(maxsize=None)
def damp():
    return graded(painted(), **DAMP)


def piece(start, end, top):
    return damp().crop((start, top, end, painted().height))


def basins():
    out = np.asarray(damp()).copy()
    for start, end, wall in KERBED:
        out[:wall, start:end] = np.asarray(painted())[:wall, start:end]

    out[:COURSES, :BANK] = 0
    out[:KERB, BANK] = 0
    out[NOTCH] = 0
    # of the line over the far kerbs the cut leaves only ticks
    columns = np.arange(out.shape[1])
    first = (out[..., 3] > 0).argmax(0)
    tone = out[..., :3].astype(int).sum(-1)
    out[first, columns] *= ((tone[first, columns] > OUTLINE) | (tone[first + 1, columns] < OUTLINE * 2))[:, None]

    return brimming(dimmed(out))


def dimmed(pixels):
    for start, end, top, foot in KERBS:
        by = np.full(end - start, KERB_DIM)
        for left, right in SUNNY:
            by[max(left - start, 0):max(right - start, 0)] = SUN_DIM

        part = pixels[top:foot, start:end, :3].astype(float)
        light = part @ np.array([0.3, 0.59, 0.11])
        held = np.where(light > PALE, (PALE + (light - PALE) * HELD) / np.maximum(light, 1), 1)
        stone = part[..., 0] > part[..., 1]
        pixels[top:foot, start:end, :3] = np.where(stone[..., None], part * (held * by[None])[..., None], part).round()

    return pixels


def brimming(pixels):
    for start, end, row in BRIMS:
        pixels[:row, start:end] = 0
        water = pixels[row:row + 2, start:end]
        wet = water[..., 1] > water[..., 0]
        water[0][wet[0]] = (*SURFACE, 255)
        water[1][wet[1]] = (*UNDER, 255)

    row, lip = LIP
    pixels[:row, lip] = 0
    pixels[row, lip] = (*SURFACE, 255)

    return pixels


def under_earth(part, x):
    """A piece whose top the earth of the bank hangs over raggedly."""
    pixels = np.asarray(part).copy()
    hangs = np.resize(np.roll(OVERHANG, -x), part.width)
    pixels[np.arange(part.height)[:, None] < hangs[None]] = 0

    return pixels


def toothed(pixels):
    pixels[np.arange(pixels.shape[1])[None] < np.array(TEETH[:len(pixels)])[:, None]] = 0

    return pixels


def footing(canvas):
    """The mossy course turned round and round again, each length as far down as it has settled."""
    course = piece(*MOSSY)
    for i, x in enumerate(range(0, painted().width, course.width)):
        part = course if i % 2 else course.transpose(Image.FLIP_LEFT_RIGHT)
        part = part.crop((0, 0, min(part.width, painted().width - x), part.height))
        lay(canvas, np.asarray(part), OFFSET + x, STANDS - part.height + SUNK + i % 2)


def laid(canvas, roots):
    """`roots`: what of the canvas grows down over the stones and stays before them."""
    under = canvas.copy()
    x = OFFSET
    for (start, end, top), turned, sunk in RUN:
        part = piece(start, end, top)
        x -= part.width
        part = part.transpose(Image.FLIP_LEFT_RIGHT) if turned else part
        pixels = under_earth(part, x)
        lay(canvas, toothed(pixels) if x == ENDS else pixels, x, STANDS - part.height + sunk)

    footing(canvas)
    lay(canvas, basins(), OFFSET, TOP)
    canvas[roots] = under[roots]
