"""The thick of the first roof's walls, on both sides of the window low in it and by the first bay: blocks of
every size laid by hand over the kit's, their ends long and short by turns where the forest is beside them,
darker the deeper they stand."""
import numpy as np
from PIL import Image

from bm_scene_roofs_floor import bonded
from bm_scene_roofs_ground import DOWN
from bm_scene_roofs_masonry import OTHER, STONE, Masonry, stone

# [left, top, right, foot] of what each wall is laid of
FIRST = (-64, 158, -11, DOWN), (-12, 141, 14, DOWN)
JOINT_WALL = (-206, 158, -147, DOWN)
SECOND = (162, 150, 190, DOWN)
# stones that tie its two parts together: [left, top, right, foot, how light]
TIES = ((-22, 166, -3, 177, 3.0), (-16, 186, -1, 194, 2.6), (-27, 200, -6, 211, 2.4))
# how far a long and a short stone stand out at a wall's open end
LONG, SHORT = 3, 0


def ends(out, column, rows, way, random):
    """The open end of a wall, stone over stone: `way` is 1 where the air is on its right."""
    row, number = rows[0], int(random.integers(2))
    while row < rows[1]:
        tall, wide = int(random.choice((8, 9, 11, 13))), int(random.integers(11, 19))
        reach = LONG if number % 2 else SHORT
        left = column + reach - wide if way > 0 else column - reach
        ink = OTHER if random.random() < 0.14 else STONE
        out.seat((left, row, left + wide, row + tall - 1), stone((tall - 1, wide), random.uniform(2.6, 3.4), random), ink)
        row, number = row + tall, number + 1


def shaded(out):
    """The roof's shade along its head, and less of the day the nearer the ground."""
    y = np.arange(out.top, out.top + out.tone.shape[0])[:, None]
    first = np.argmax(~np.isnan(out.tone), axis=0)[None] + out.top
    out.tone = np.where(out.tone > 0.5, out.tone + np.clip((176 - y) / 44, -0.7, 0.5) - (y - first < 3) * 1.1, out.tone)


def weathered(picture):
    """The west walls stand in the haze of the forest, as the kit's do there: a greyer blue."""
    pixels = np.asarray(picture).astype(float)
    grey = pixels[..., :3] @ (0.3, 0.55, 0.15)
    pixels[..., :3] += (grey[..., None] + (0, 4, 8) - pixels[..., :3]) * 0.24

    return Image.fromarray(pixels.round().astype(np.uint8))


def first_wall():
    out = Masonry(-68, 141, 20, DOWN)
    random = np.random.default_rng(29)
    for box in FIRST:
        out.fill(box)
        bonded(out, box, random, 2.7)

    for left, top, right, foot, light in TIES:
        out.seat((left, top, right, foot), stone((foot - top, right - left), light, random), STONE)

    ends(out, 14, (141, DOWN), 1, random)
    ends(out, -64, (168, DOWN), -1, random)
    shaded(out)

    return weathered(out.picture())


def joint_wall():
    """The one he comes along from the scaffold, whole on that side and toothed towards the window."""
    out = Masonry(-210, 158, -140, DOWN)
    random = np.random.default_rng(53)
    out.fill(JOINT_WALL)
    bonded(out, JOINT_WALL, random, 2.7)
    ends(out, -147, (158, DOWN), 1, random)
    shaded(out)

    return weathered(out.picture())


def second_wall():
    """A square pier: a stone right through it, then two side by side, and none of them quite in line."""
    left, top, right, foot = SECOND
    out = Masonry(left - 6, top, right + 6, foot)
    random = np.random.default_rng(41)
    out.fill(SECOND)
    row, number = top, 0
    while row < foot:
        tall = int(random.choice((9, 11, 12, 14)))
        first, last = left - int(random.integers(0, 3)), right + int(random.integers(0, 3)) * (row < 186)
        parted = first + int(random.integers(9, 19)) if number % 2 else last
        for start, end in ((first, parted), (parted, last))[: 1 + number % 2]:
            ink = OTHER if (number, start) == (3, first) else STONE
            out.seat((start, row, end - 1, row + tall - 1), stone((tall - 1, end - start - 1), random.uniform(2.5, 3.1), random), ink)

        row, number = row + tall, number + 1

    shaded(out)

    return out.picture()
