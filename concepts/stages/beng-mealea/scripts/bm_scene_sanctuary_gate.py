"""The last gate still standing over the court: the porch of the temple's own library (library.png) with a
piece of its roof, at the blue hour, on two low steps. The wall it was let into is gone from its left side,
where the great fig stands now (bm_scene_sanctuary_fig.py), and one of its roots lies over the gable."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_art import onto, palette_of, snapped, toward
from bm_inks import MOSS, OUTLINE, STONE
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_fig import over_gable
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_planes import in_shade, lit_up, turned_away, unblued
from bm_scene_sanctuary_room import room
from bm_scene_sanctuary_trees import SETS

LINE = np.array(OUTLINE['heap'])
# the part of the painting it is, and the columns left out of its gable and of what stands under that
PORCH, GABLE_FOOT = (84, 8, 200, 168), 74
FROM_GABLE, FROM_DOOR = (*range(21, 26), *range(63, 68)), range(39, 49)
# its sill's row, and the rows of its plinth that are kept under it
SILL, PLINTH = 124, (*range(124, 131), *range(145, 152))
# light steps of the painting on the hour's ramps
LIGHTS = ((40, 0), (58, 0.9), (84, 1.7), (110, 2.4), (138, 3.1), (170, 3.9), (200, 4.6), (228, 5.4))
# the first column left of every course of the roof: (row, column)
BROKEN = ((0, 99), (5, 30), (24, 27), (32, 20), (40, 15), (50, 9), (60, 5), (74, 5))
# the carved gable's own line before that roof, and the row its ridge is on
GABLE = ((4, 60), (8, 58), (11, 63), (14, 60), (17, 56), (21, 51), (26, 48), (30, 50), (33, 45), (37, 40), (40, 40))
RIDGE = 20
# the porch goes on to the left for the lamp to stand on, and a step before that
FLOOR, STEP = 20, 6
# where the sprite's upper left corner comes to stand on the screen
AT = (284, 14)
# the evening before it: the court is fought over in front of it
AIR, SHARE = (112, 172, 166), 0.13
# the doorway inside its frame
DOOR = (31, 81, 47, SILL)


def narrowed(pixels):
    keep = lambda out: [x for x in range(pixels.shape[1]) if x not in out]

    return np.concatenate([pixels[:GABLE_FOOT, keep(FROM_GABLE)], pixels[GABLE_FOOT:, keep(FROM_DOOR)]])


@lru_cache
def painted():
    whole = np.asarray(snapped(SETS / 'library.png', width=256).crop(PORCH).convert('RGBA'))
    tall = narrowed(whole)

    return np.concatenate([tall[:SILL], tall[list(PLINTH)]])


def step_of(light):
    return np.clip(np.round(light), 0, 7).astype(int)


def at_dusk(pixels):
    """Its cream mouldings in the heap's own stone, its wall in the bluer one, its moss in the hour's."""
    rgb = pixels[..., :3].astype(float)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    light = np.interp(rgb @ WEIGHTS, *zip(*LIGHTS))
    grown = (green > red + 6) & (green > blue + 40)
    wall = blue > red + 6
    out = np.where(wall[..., None], BLUES[step_of(light - 1.1)], STONE['heap'][step_of(light + 0.25)])
    out = np.where(grown[..., None], MOSS['heap'][np.minimum(step_of(light - 0.9), 5)], out)
    out[light < 0.5] = LINE

    return np.dstack([out, pixels[..., 3]]).astype(np.uint8)


def broken_off(pixels):
    """Its left side as it broke: every course a stone shorter than the one under it, the gable whole."""
    out = pixels.copy()
    rows, columns = np.mgrid[:len(out), :out.shape[1]]
    starts, firsts = zip(*BROKEN)
    first = np.array(firsts)[np.searchsorted(starts, rows[:, 0], 'right') - 1]
    ragged = np.random.default_rng(6).integers(0, 2, len(out))
    gone = columns < (first + ragged)[:, None]
    gable = (rows >= np.interp(columns, *zip(*GABLE), right=0)) & (columns >= 4)
    out[gone & ~gable & (rows < GABLE_FOOT)] = 0

    # beside its left pillar the wall is gone from the foot of the gable to the porch
    pillar = np.interp(rows[:, 0], (74, 80, 90, 104, 112, 123, 124), (10, 12, 14, 14, 12, 10, 8)).round()
    out[(rows >= GABLE_FOOT) & (rows < SILL) & (columns < pillar[:, None])] = 0

    # no finial on its ridge: the score lies over that, and one that shows between two panels hangs in the air
    out[:RIDGE] = 0

    return edged(out)


def edged(pixels):
    """A dark line where a break shows bare stone against the air."""
    solid = pixels[..., 3] > 0
    air = lambda by, axis: ~np.roll(solid, by, axis)
    rim = solid & (air(1, 1) | air(1, 0))
    rim[0], rim[:, 0] = False, False
    pixels[rim, :3] = LINE

    return pixels


def with_steps(pixels):
    """More of the porch to its left, out of its own right side, and one step before that."""
    tall, wide = pixels.shape[:2]
    more = FLOOR + STEP
    out = np.zeros((tall, wide + more, 4), np.uint8)
    out[:, more:] = pixels
    spare = pixels[SILL:, 72:72 + FLOOR + 8]
    out[SILL:, STEP:more + 8] = spare
    out[SILL:, more + 8:] = pixels[SILL:, 8:]
    out[SILL:, STEP] = (*LINE, 255)
    out[SILL + 7:, :STEP + 1] = pixels[SILL + 7:, 55:55 + STEP + 1]
    out[SILL + 7:, 0] = (*LINE, 255)

    return out


def low_steps(image):
    """Its two steps a tone lower than the ledge they lie on: that one is walked on, and these are not."""
    steps = in_shade(image.crop((0, SILL, image.width, image.height)), 1)
    out = image.copy()
    out.paste(steps, (0, SILL))

    return out


def moonlit(image):
    """The night comes through the door: a strip of it over the sill and down both steps, a little to the left on
    each, and some on whatever of the frame looks at it."""
    left, _, right, bottom = DOOR
    rows, columns = np.mgrid[:image.height, :image.width]
    first, last, down = left + FLOOR + STEP, right + FLOOR + STEP, rows - bottom
    slant = down * 0.7 + (down >= 7) * 3
    strip = (down >= 0) & (columns >= first + 1 - slant) & (columns < last - 2 - slant * 0.8)
    edge = strip & ~np.roll(strip, 1, 1)

    return lit_up(lit_up(unblued(image, strip), strip, 2), strip & ~edge & (down < 7), 1)


def gate():
    pixels = np.asarray(turned_away(Image.fromarray(broken_off(at_dusk(painted()))), 0.66, 4)).copy()
    left, top, right, bottom = DOOR
    pixels[top:bottom, left:right] = room(right - left, bottom - top)
    out = moonlit(low_steps(Image.fromarray(with_steps(pixels))))
    out = toward(out, AIR, SHARE)
    out = onto(out, palette_of([out], 30))
    out.alpha_composite(over_gable(out.size, *AT))

    return out


def numbers():
    """What doors.js needs, in the sprite's own pixels, two to one of these."""
    more, (left, _, right, bottom) = FLOOR + STEP, DOOR
    twice = lambda *of: [2 * one for one in of]

    return dict(
        width=2 * gate().width, feetY=2 * gate().height, opening=twice(left + more, bottom - 40, right + more, bottom),
        steps=twice(0, STEP + 6),
    )
