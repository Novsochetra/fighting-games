"""The watch stage on the first dike. Its deck is split bamboo laid across, and what is seen of it from the side is
the cane that binds its edge: two lengths of it, tied down to the beam over each leg, a rag thrown over them. Its
first row is the walk line."""
import numpy as np
from PIL import Image

from pd_dress_water_bamboo import BAMBOO, LASHING, ROPE, bamboo_pole, letters
from pd_dress_water_finish import shade_under, split_toned
from pd_dress_water_paint import FIELD_AIR
from pd_zone_fields_tools import INK

WIDE, DROP = 64, 48
# the split canes under the edge, in their own shade: no two of one width or tone
SPLITS = ((5, 0), (4, 2), (6, 1), (3, 0), (5, 2), (4, 1), (6, 0), (3, 2), (5, 1), (4, 0), (5, 2), (6, 1), (4, 0), (4, 1))
SHADED = ((58, 48, 35), (70, 58, 42), (82, 69, 50))
RAG = ((150, 74, 60), (118, 54, 48), (84, 40, 38))
# the two lengths of the edge: where each begins and ends, and its first joint
EDGE = ((0, 41, 9), (36, WIDE, 11))
TIES = ((6, 0), (WIDE - 14, 7))


def edge(out):
    """The edge's cane, its two lengths laid past one another, and under it the split ones it binds."""
    left = 1
    for wide, tone in SPLITS:
        out[6:8, left:min(left + wide, WIDE - 1)] = (*SHADED[tone], 255)
        out[6:8, min(left + wide - 1, WIDE - 2)] = (*SHADED[0], 255)
        left += wide
    for start, end, joint in EDGE:
        cane = np.asarray(bamboo_pole(end - start, across=True, node=14, start=joint)).copy()
        cane[1:5, [0, -1]] = (*BAMBOO['d'], 255)
        out[:6, start:end] = cane

    return out


def tied(out, left, end):
    """The edge tied down to the beam: turns round the one, turns round the other, drawn in between the
    two, and the rope's own end let hang `end` rows."""
    turns = np.asarray(letters(LASHING, ROPE))
    out[1:5, left:left + 8] = turns[::-1]
    out[1, left + 1:left + 7] = (*ROPE['l'], 255)
    for row, inset in ((5, 1), (6, 2), (7, 2), (8, 1)):
        out[row, left:left + 8] = (*ROPE['i'], 255)
        out[row, left + inset + 1:left + 7 - inset] = (*ROPE['r'], 255)
        out[row, left + 3 + row % 2] = (*ROPE['l'], 255)
    out[9:13, left:left + 8] = turns
    for step in range(end):
        out[13 + step, left + 5 + step // 4] = (*ROPE['r' if step % 3 else 'l'], 255)

    return out


def rag(out, left):
    """A faded red rag over the edge, its hem let down in three points."""
    for x in range(12):
        fold = (x // 3) % 3
        foot = (10, 12, 11, 9, 13, 14, 12, 9, 8, 11, 10, 7)[x]
        for y in range(foot):
            out[y, left + x] = (*RAG[min(2, (0 if y < 2 else fold) + (x > 9))], 255)
        out[foot, left + x] = (*INK, 255)
    for x in (left - 1, left + 12):
        out[1:7, x] = (*INK, 255)

    return out


def watch_stage():
    out = Image.new('RGBA', (WIDE, DROP))
    leg = shade_under(bamboo_pole(DROP - 8, start=14), range(5, 13))
    for left in (7, WIDE - 13):
        out.alpha_composite(leg, (left, 8))
    out.alpha_composite(bamboo_pole(WIDE - 6, across=True, node=13, start=8), (3, 8))
    pixels = edge(np.asarray(out).copy())
    for left, end in TIES:
        tied(pixels, left, end)
    rag(pixels, 32)

    return split_toned(Image.fromarray(pixels), **FIELD_AIR)
