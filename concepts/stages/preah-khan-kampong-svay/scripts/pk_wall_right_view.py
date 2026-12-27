"""What stands against the evening at the Outer Wall's right end: the sky behind the small door with one sugar palm in it, and
the broken tower over the gate."""
import numpy as np
from PIL import Image

from pk_sheet import OUT
from pk_wall_painted_cut import GATE_RUIN, GATE_SCENE, LUMA, cut, keyed, lay, lay_on, sheet
from pk_wall_painted_sheets import calm, is_leaf, numbered
from pk_wall_painted_tones import toned
from pk_wall_right_courses import WORLD
from pk_wall_right_tones import FOOT, LOW_SUN, SHADED, SKY_LIGHT, edges, healed, softer, swapped, topped

# the evening behind the small door: the brightest of the painted sky over its forest, then the first fields under it. Each a
# picture of the game, its box, the row it goes to
EVENING, WIDTH, HEIGHT = (('painted-sky', (300, 94, 388, 121), 0), ('painted-plain', (200, 152, 288, 168), 26)), 88, 42
# the palm of the scene's own small door: its sky is lighter than this in the red
PALM, PALM_SKY, PALM_AT = (200, 157, 212, 173), 225, (38, 9)
PALM_TONES, PALM_LIGHTS = ((128, 80, 48), (150, 96, 56)), (118,)

# the tower without the course over its window, so that its top is under the lines the game writes there: the columns between its
# upright joints, and from which row on so many are left out
TOWER, TOWER_AT = (8, 8, 98, 112), (4547, 20)
COURSE, LEFT_OUT = ((0, 19, 25), (19, 52, 13), (52, 61, 12), (61, 90, 11)), 12
# the last sun reaches its broken edges down to this row; under it they have only the sky's light, and from course to course
# its stones have less of theirs, so that the jar before them is read
SUN_FROM, SHADES = 62, ((58, 0.92), (76, 0.82), (94, 0.74))
# and the stones of its foot, by the row their middle is on
FOOT_FROM = 74
# the one pale stone right behind the jar is a brown one
BEHIND_THE_JAR = (slice(62, 78), slice(8, 32))
# of the green in its joints only what hangs beside its window stays: the boxes of the rest
GREEN = ((slice(44, 58), slice(16, 32)), (slice(70, 84), slice(58, 74)))


def evening():
    on = np.zeros((HEIGHT, WIDTH, 4))
    for name, (x0, y0, x1, y1), row in EVENING:
        lay_on(on, np.array(Image.open(OUT / 'wall' / f'{name}.png').convert('RGBA'), float)[y0:y1, x0:x1], 0, row)
    palm = cut(GATE_SCENE, PALM, lambda art: art[..., 0] < PALM_SKY)

    return lay_on(on, toned(palm, PALM_TONES, PALM_LIGHTS, 0), *PALM_AT)


def bare(raw):
    """Without the tufts in its joints, but for the one."""
    green = np.zeros(raw.shape[:2], bool)
    for box in GREEN:
        green[box] = is_leaf(raw[box])

    return healed(raw, green)


def lower(piece):
    return np.concatenate([np.delete(piece[:, first:past], slice(row, row + LEFT_OUT), 0) for first, past, row in COURSE], 1)


def dimmed(piece, row):
    """Every stone in one shade, by the row its middle is on."""
    light = piece[..., :3] @ LUMA
    numbers, _middle = numbered(piece, light)
    out, browner = piece.copy(), piece
    for kind, tones in FOOT.items():
        browner = swapped(browner, SHADED[kind], tones)
    for number in range(1, numbers.max() + 1):
        own = numbers == number
        at = row + np.nonzero(own)[0].mean()
        if at >= FOOT_FROM:
            out[own] = browner[own]
        out[own, :3] *= min([share for first, share in SHADES if at >= first], default=1)

    return out


def tower():
    column, row = TOWER_AT
    piece = lower(calm(bare(keyed(GATE_RUIN, TOWER)), SHADED))
    brown = SHADED['brown']
    piece[BEHIND_THE_JAR] = edges(swapped(piece[BEHIND_THE_JAR], SHADED['sand'], brown), (brown[4],) * 3)
    piece = edges(edges(piece, LOW_SUN, slice(SUN_FROM - row)), SKY_LIGHT)

    return lay(sheet(), softer(topped(dimmed(piece, row))), column - WORLD, row)
