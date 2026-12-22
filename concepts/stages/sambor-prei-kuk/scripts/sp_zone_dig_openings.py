"""The small openings of the Dig (sp_zone_dig_small.py): a niche that broke open, a ledge for a candle and a square drain.
None is a flat dark hole: each lightens in steps to its sill or its water, and its lit lip is the brick's own.
"""
import numpy as np

from sp_zone_dig_draw import block, lit_edges
from sp_zone_dig_heap import BRICK, WATER

LATERITE = [(34, 26, 30), (72, 44, 38), (98, 58, 46), (124, 76, 56), (150, 98, 70)]
DEEP = [(20, 30, 36), (26, 38, 44), (34, 50, 54)]
LEAF = [(44, 60, 60), (74, 88, 80), (108, 116, 98), (144, 146, 120)]


def framed(size, hole, seed):
    """Old brick round a hole that broke through it: each course ends where its own bricks did."""
    height, width = size
    left, right, top, foot = hole
    out = block(size, np.random.default_rng(seed), bite=2)
    random = np.random.default_rng(seed)
    for y in range(top, foot):
        if (y - top) % 4 == 0:
            ends = left - int(random.integers(0, 3)), right + int(random.integers(0, 3))

        deep = DEEP[min(2, (y - top) * 3 // (foot - top))]
        out[y, ends[0]:ends[1]] = (*deep, 255)
        out[y, ends[0]:ends[0] + 2, :3] = np.array(deep) * 0.72
        out[y, ends[1] - 1, :3] = LATERITE[3]

    out[foot, left:right, :3] = LATERITE[4]

    return out


LEAF_STONE = [
    '....cd....',
    '...bcdc...',
    '..bcbdcc..',
    '..cbcdbc..',
    '.bcdbdcbc.',
    '.cbcbdbdb.',
    '.bdbcdcbc.',
    '.bcbcdbcb.',
    '..bcbdbc..',
    '..abcdca..',
    '.abbccbba.',
    '.aaaaaaaa.',
]


def niche():
    out = framed((22, 26), (7, 19, 4, 18), 31)
    for y, line in enumerate(LEAF_STONE):
        for x, key in enumerate(line):
            if key != '.':
                out[6 + y, 8 + x, :3] = LEAF['abcd'.index(key)]

    return out


def shelf():
    """Its top is the row a candle stands on; a stain of soot over it on the wall behind."""
    out = np.zeros((9, 20, 4))
    for left, right, top in ((2, 11, 0), (12, 18, 1), (5, 14, 5)):
        out[top:top + 4, left:right] = (*BRICK[2], 255)
        out[top, left:right, :3], out[top:top + 4, left, :3] = BRICK[3], BRICK[3]
        out[top + 3, left:right, :3], out[top:top + 4, right - 1, :3] = BRICK[0], BRICK[0]

    out[4, 4:13] = (*BRICK[0], 255)

    return out


def drain():
    height, width = 24, 38
    random = np.random.default_rng(12)
    out = np.zeros((height, width, 4))
    out[6:, 1:36] = (*LATERITE[0], 255)
    out[6:, 7:31, :3], out[11:, 7:31, :3], out[16:, 7:31, :3] = (20, 32, 40), (24, 42, 48), WATER[2]
    out[height - 3:, 7:31, :3] = WATER[3]
    out[height - 3, 10:15, :3] = np.array(WATER[3]) * 0.5 + np.array(WATER[4]) * 0.5
    # its lintel broke and hangs in the middle; two courses stand to the left, one to the right
    for box in ((0, 20, 0, 6), (20, 38, 2, 8), (0, 8, 7, 15), (1, 7, 16, 24), (30, 37, 9, 24)):
        laterite(out, box, random)

    for box in ((23, 30, 17, 22), (18, 24, 19, 24), (25, 31, 12, 17)):
        laterite(out, box, random)

    return lit_edges(out, 16, dark=False)


def laterite(out, box, random):
    left, right, top, foot = box
    part = out[top:foot, left:right]
    part[:] = (*LATERITE[2], 255)
    pores = random.random(part.shape[:2])
    part[pores < 0.14, :3], part[pores > 0.9, :3] = LATERITE[1], LATERITE[3]
    part[0, :-1, :3], part[:, 0, :3] = LATERITE[4], LATERITE[3]
    part[-1, :, :3], part[:, -1, :3] = LATERITE[0], LATERITE[0]
