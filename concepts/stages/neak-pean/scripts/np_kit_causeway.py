"""The strip kit of the Drowned Causeway, laid from paintings (../chatgpt/rework/): the wall of old uneven
masonry out of cw-wall-b.png and, under water, cw-wall-wet.png, its kerbs, undersides and torn ends out of
c-kit.png. The pictures are as wide as the zone, so every stretch of wall shows a part of the painting of
its own, and one stretch passes into the next only behind an arch, a pier or a step.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_kit_causeway.py
"""
import numpy as np
from PIL import Image

from np_art import save
from np_kit_causeway_wall import SHIFT, WET_GLARE, WIDTH, dulled, pixels, under_water
from np_kit_sheet import CELL, WALK, atlas, mat
from np_kit_turf import shadow_under
from np_settle import settled
from np_zone_causeway_painted import LIGHT, drowned, masonry, stone

SHADE = (20, 48, 47)
# these stretches of the road itself are under water, (from, to, their kerb's row); a kerb lit as brightly
# as a dry one would draw a ruled line of light through it
SUNKEN = [(332, 460, 184), (700, 844, 176)]
# in c-kit.png at 250 across: the kerb's rows from its lit edge to the tips of its moss, a second kerb's,
# and the course with the stones that hang under it
KERBS = [(14, 26, 23), (67, 76, 76)]
UNDER, HANGING = (66, 76), (71, 92)
ENDS = {'r': (13, 70, 29, 106), 'l': (47, 70, 65, 106)}
FEW = 0.02
# the atlas's cells whose left (or right) side stands free, by column and row: no shade lies on the air there
FREE_LEFT = [(0, 1), (6, 1), (7, 1), (0, 5), (0, 9), (6, 9), (0, 10), (1, 10)]
FREE_RIGHT = [(5, 1), (6, 1), (7, 1), (5, 5), (5, 9), (6, 9), (2, 10), (3, 10)]
AIR = 4


def sunken(run):
    """The kerbs of the road's sunken stretches, as drowned as the wall under them."""
    out = run.copy()
    for start, end, row in SUNKEN:
        columns = slice(start + SHIFT, end + SHIFT)
        out[:, columns] = pixels(dulled(drowned(Image.fromarray(run[:, columns]), row - WALK), WET_GLARE))

    return out


def slabs(strip, seen=None):
    """The whole stones of a painted course, parted at its dark upright joints; `seen` is the same course in the
    paving's pale tone, where the joints stand out alone."""
    face = (strip if seen is None else seen)[1:8]
    joint = ((face[..., :3] @ LIGHT < 78) | (face[..., 3] == 0)).all(0)
    edges = np.flatnonzero(joint[1:] & ~joint[:-1]) + 1
    starts = [0, *(edge + 1 for edge in edges)]
    parted = [strip[:, start:end + 1] for start, end in zip(starts, edges)]

    return [slab for slab in parted if slab.shape[1] > 6]


def laid(stones, width, seed):
    """Stones in a shuffled order, all of them once before one comes again, the last cut to fit."""
    chance = np.random.default_rng(seed)
    row, left = [], width
    while left > 0:
        for i in chance.permutation(len(stones)):
            slab = stones[i]
            if left - slab.shape[1] < 14:
                slab = np.concatenate([np.tile(slab, (1, 4, 1))[:, :left - 6], slab[:, -6:]], 1)

            row.append(slab)
            left -= slab.shape[1]
            if left <= 0:
                break

    return np.concatenate(row, 1)


def top_strip(course):
    out = np.zeros((2 * CELL, course.shape[1], 4), np.uint8)
    out[WALK:WALK + len(course)] = course
    holes = out[WALK, :, 3] == 0
    out[WALK, holes] = out[WALK + 2, holes]

    return shadow_under(out, SHADE, (165, 120, 70, 35))


def bare(cells):
    out = cells.copy()
    for places, columns in ((FREE_LEFT, slice(0, AIR)), (FREE_RIGHT, slice(CELL - AIR, CELL))):
        for column, row in places:
            side = out[row * CELL:(row + 1) * CELL, column * CELL:(column + 1) * CELL][:, columns]
            side[side[..., 3] < 255] = 0

    return out


def tops(kit):
    tall = KERBS[0][1] - KERBS[0][0]
    stones = []
    for top, foot, _ in KERBS:
        strip = np.zeros((tall, kit.shape[1], 4), np.uint8)
        strip[:foot - top] = kit[top:foot]
        stones += slabs(strip[:, 9:242])

    # plain ends: a crack in a cell that every step wears would be counted
    left, right = stones[0][:, :CELL], stones[2][:, -CELL:]
    one = np.concatenate([left[:, :CELL // 2], right[:, CELL // 2:]], 1)

    return {'run': sunken(top_strip(laid(stones, WIDTH, 4))),
            **{name: top_strip(end) for name, end in (('l', left), ('r', right), ('one', one))}}


def torn(kit, pale, hand):
    """Eight cells of a wall's torn end: the painted courses, each a different one each time round."""
    left, top, right, foot = ENDS[hand]
    piece, seen = (one[top:foot, left:right] for one in (kit, pale))
    piece, seen = (one[:, :CELL] if hand == 'l' else one[:, -CELL:] for one in (piece, seen))
    dark = (seen[..., :3] @ LIGHT < 80) | (seen[..., 3] == 0)
    joints = [row for row in range(1, len(piece)) if dark[row].mean() > 0.9]
    courses = [piece[start:end] for start, end in zip([0, *joints], [*joints, len(piece)]) if end - start > 3]
    order = np.random.default_rng(3).permutation(np.tile(np.arange(len(courses)), 9))
    stood = np.concatenate([courses[i] for i in order])[:8 * CELL]

    # its cells come round every 128 rows of the world: those over the line are the screen's 128th to 172nd
    return pixels(drowned(Image.fromarray(stood), 8 * CELL))


def feet(kit, pale):
    top, foot = UNDER
    course = laid(slabs(*(one[top:foot, 9:242] for one in (kit, pale))), WIDTH, 9)

    return np.concatenate([np.zeros((CELL - len(course), WIDTH, 4), np.uint8), course])


def fringe(kit):
    top, foot = HANGING

    return np.tile(kit[top:foot, 9:241], (1, 9, 1))[:, :WIDTH]


def kit():
    (paving, wall), (pale, small) = ([pixels(settled(tone('c-kit', width), FEW)) for tone in (stone, masonry)] for width in (250, 170))
    sides = {hand: torn(small, pale, hand) for hand in 'lr'}
    corners = {f'{at}{hand}': sides[hand][:CELL] for at in 'tb' for hand in 'lr'}

    return dict(tops=tops(paving), sides=sides, corners=corners, feet=feet(wall, paving), fill=under_water(),
                fringe=fringe(wall), shade=SHADE, round=((1,), (3, 1)))


if __name__ == '__main__':
    parts = kit()
    pictures = {'kit': bare(atlas(parts)), 'mat': mat(parts), 'fill': parts['fill'], 'fringe': parts['fringe']}
    for name, picture in pictures.items():
        print(save(Image.fromarray(picture), f'{name}-np-causeway.png').name, picture.shape)
