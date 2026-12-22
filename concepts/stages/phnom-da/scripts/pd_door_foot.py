"""The foot of Phnom Da's tower: where the sun leaves its plinth, stepped along the stones' joints
and never ruled; the gold edge of the ledge along the tower's foot, and the calm wall behind who
comes along it. Rows and columns are the finished sprite's own, two to a pixel of the scene."""
import numpy as np
from PIL import Image

from pd_door_light import folded
from pd_door_plinth import limed, plinth_face

# the plinth's near face: its first row, and the column the painting's light ends on
LEDGE, EDGE = 229, 123
# by course, [first row, last, how far the light runs past that column]
COURSES = ((LEDGE, LEDGE + 11, 9), (LEDGE + 11, LEDGE + 16, -5), (LEDGE + 16, LEDGE + 22, 4),
           (LEDGE + 22, LEDGE + 33, -11))
MIDTONE = 5
# the ledge's top in the last of the sun, and how it dulls toward the tower's far corner
LIP = ((246, 204, 122), (190, 150, 98), (112, 90, 78))
DULL = (150, 134, 116)
# the wall fighters stand before on the ledge: its rows, its first column, and what it is calmed to
WALL, WALL_FROM, CALM = (LEDGE - 112, LEDGE), 112, (124, 78, 66)
# the grey stone past the porch, which the painting leaves black, in its wet buff from the joints up,
# and the light it is found by, dark to light
BUFF = np.array([(50, 42, 46), (84, 72, 68), (118, 103, 88), (146, 129, 106), (172, 152, 120)], float)
DARKEST, STEP = 26, 11.5
GILT = np.array((255, 206, 118), float)
# the shade the porch throws to its right over the stone, and the ledge over the courses under it
THROWN, OVERHANG = 15, 4
# and the stair to its own right: the columns it is dark between
STAIR, STAIR_ENDS = 50, 92
# the treads' own columns, and how much of each colour is left of their brick
TREADS_TO, DEEPER = 67, (0.84, 0.76, 0.76)
LUMA = np.array([0.299, 0.587, 0.114])


def stepped_light(values):
    """Each course's light ends on its own column, a few pixels of half light after it."""
    out = values.copy()
    for first, last, runs in COURSES:
        rows = slice(first, last)
        if runs > 0:
            out[rows, EDGE:EDGE + runs] = values[rows, EDGE - 2 * runs:EDGE - runs]
        else:
            out[rows, EDGE + runs:EDGE] = values[rows, EDGE - 2 * runs:EDGE - 3 * runs]
        middle = EDGE + runs
        for x in range(middle, middle + MIDTONE):
            lit, dark = values[rows, x - MIDTONE - 6, :3].astype(float), out[rows, x, :3].astype(float)
            share = 0.6 - 0.12 * (x - middle)
            ragged = (np.arange(first, last) * 5 + x * 3) % 4 != 0
            out[rows, x, :3] = np.where(ragged[:, None], lit * share + dark * (1 - share), dark)

    return out


def risen(light):
    """Where a course's top edge comes out of the joint over it, a run of it and not a lone speck."""
    up = np.zeros(light.shape, bool)
    up[1:] = light[1:] - light[:-1] > 9

    return up & np.roll(up, 1, axis=1) & np.roll(up, -1, axis=1)


def wet_stone(values):
    """The tower's foot and its plinth past the light, in wet grey buff with the sky's gold on every
    course's top: dark only where the porch and the ledge throw their shade on it. Over the foot the
    buff climbs ragged into the slate of the wall."""
    light = values[..., :3] @ LUMA
    rows, columns = np.mgrid[0:values.shape[0], 0:values.shape[1]]

    far = np.clip((columns - EDGE) / (values.shape[1] - EDGE), 0, 1)
    step = np.clip((light - DARKEST) / STEP, 0, len(BUFF) - 1)
    tone = BUFF[step.round().astype(int)] * (1.04 - 0.2 * far)[..., None]
    gilt = (risen(light) & (step > 0.6) & (rows > LEDGE - 26))[..., None] * np.clip(0.62 - 0.5 * far, 0.14, 0.62)[..., None]
    tone += (GILT - tone) * gilt

    out = values.copy()
    past = np.where(rows > LEDGE + 1, STAIR, 96)
    climbs = LEDGE - 26 - (np.sin(columns * 0.21) * 5 + np.sin(columns * 0.57 + 1) * 4 + 9)
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    wet = (values[..., 3] > 0) & (columns >= past) & (rows >= climbs) & (red <= blue + 14)
    shade = np.array([[shade_at(y, x) for x in range(values.shape[1])] for y in range(values.shape[0])])
    out[wet, :3] = (tone * shade[..., None]).clip(0, 255).round()[wet].astype(np.uint8)
    # in a few tones of its own, not in a slope
    out[wet] = np.asarray(folded(Image.fromarray(out[wet][None].copy()), 16))[0]

    return out


def shade_at(y, x):
    if y > LEDGE + 1 and x < STAIR_ENDS + (y - LEDGE) // 3:
        return 0.66

    if LEDGE + 2 < y <= LEDGE + 2 + OVERHANG:
        return 0.72

    thrown = THROWN - (LEDGE - y) * 0.34 if y < LEDGE else 0
    past = x - EDGE - thrown

    return 0.62 if past < 0 and y < LEDGE else 0.82 if past < 3 and y < LEDGE else 1


# the road climbs to the ledge in two: the lower tread's row and the column the upper one starts on
LOWER, UPPER_FROM = 16, 32


def two_treads(values):
    """The stair's left end cut to the two treads the road has, each with a lit edge of its own."""
    lower = LEDGE + LOWER
    upper = values[LEDGE:lower, :UPPER_FROM]
    upper[..., 3] = 0
    face = values[LEDGE:lower, UPPER_FROM:UPPER_FROM + 2, :3].astype(float)
    values[LEDGE:lower, UPPER_FROM:UPPER_FROM + 2, :3] = face + (np.array(LIP[0]) - face) * 0.7

    # the lower one is whole down to the paving, its top worn bright
    stone = values[lower:LEDGE + 33]
    for row in range(stone.shape[0]):
        solid = np.flatnonzero(stone[row, :, 3])[0]
        stone[row, 1:solid] = stone[row, solid + 1:2 * solid]
    # a step deeper than the gold water that stands behind them at the flood, or only their edges show
    treads = values[LEDGE:LEDGE + 33, 1:TREADS_TO]
    pale = (treads[..., 3] > 0) & (treads[..., :3].astype(int).sum(axis=2) > 330)
    treads[pale, :3] = (treads[pale, :3] * np.array(DEEPER)).astype(np.uint8)
    stone[:2, 1:UPPER_FROM + 2, :3] = LIP[0]
    stone[2:4, 1:UPPER_FROM, :3] = LIP[1]
    stone[2:, 1:3, :3] = LIP[1]

    return values


def ledge_lip(values):
    """The ledge's top catches the sky all along, worn away here and there."""
    solid = values[LEDGE, :, 3] > 0
    for x in np.flatnonzero(solid):
        if x < EDGE + 9 or (x * 7 // 5) % 23 in (0, 1):
            continue
        dulled = np.clip((x - EDGE) / (values.shape[1] - EDGE), 0, 1) ** 1.4 * 0.6
        dulled = round(dulled * 5) / 5
        for row, colour in enumerate(LIP):
            values[LEDGE + row, x, :3] = np.array(colour) + (np.array(DULL) - np.array(colour)) * dulled

    return values


def calmed_wall(values):
    """The tower's wall a step or two lighter, its joints fainter, so who fights before it is seen."""
    first, last = WALL
    rows, columns = np.mgrid[first:last, WALL_FROM:values.shape[1]]
    share = np.clip((rows - first) / 22, 0, 1) * np.clip((columns - WALL_FROM) / 8, 0, 1) * 0.3
    spot = values[first:last, WALL_FROM:]
    solid = spot[..., 3] > 0
    lifted = spot[..., :3] + (np.array(CALM) - spot[..., :3]) * share[..., None] + 22 * share[..., None]
    spot[solid, :3] = lifted.clip(0, 255)[solid].astype(np.uint8)
    # in a few tones of its own again, not in a slope
    values[first:last, WALL_FROM:] = np.asarray(folded(Image.fromarray(spot.copy()), 20))

    return values


def founded(sprite):
    values = limed(wet_stone(stepped_light(np.asarray(sprite).copy())))

    return Image.fromarray(two_treads(plinth_face(ledge_lip(values))))
