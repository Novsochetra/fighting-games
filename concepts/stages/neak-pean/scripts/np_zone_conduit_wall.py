"""The Conduit's drain wall, cut from chatgpt/drain-wall.png bay by bay: shut bays that keep quiet, and three
wide openings onto the halls behind (`np_zone_conduit_halls.py`). It keeps the painter's colours, paler,
greyer and a step back in the damp air, so that the rust stone and the flames before it carry the picture.
"""
import numpy as np
from PIL import Image

from np_art import MISSION, painting
from np_zone_conduit_cells import few
from np_zone_conduit_niches import with_niches
from np_zone_conduit_openings import BAYS, PILLARS, bay, broken, opening

HEIGHT = 216
# rows the painting is set down by, so its kerb lies behind the road's lowest floors
DOWN = 12
DARK = np.array((14, 38, 42), float)
# the painter's colours as the shade leaves them, and the air between the wall and the road
KEPT, SHADE = 0.42, np.array((0.6, 0.72, 0.68))
AIR, AIR_SHARE = np.array((44, 74, 70), float), 0.34
# (column, how bright): the landing, the vault, the sump, the squeeze, the root hall, the cistern
KEY = [(0, 1), (110, 0.96), (240, 0.9), (380, 0.8), (400, 0.6), (470, 0.58), (500, 0.74), (640, 0.7), (866, 0.66)]
# the mist of the falls lies before the wall where the heroes come down to the bell, so that they stand out from it:
# the columns it lies on, its rows, how much lighter it is there
MIST, MIST_ROWS, LIFT = [(500, 0), (548, 1), (680, 1), (740, 0)], [(74, 0), (98, 1), (178, 1)], 0.22
COLOURS = 40

# left to right: an opening's number is its width, 'broken' the one half fallen in. The wall is shut behind
# the camp, behind the squeeze, which is the dark between two bright rooms, and where the second candle burns
PLAN = [84, 'plain', 'jar', 86, 'narrow', 'broken', 'plain-turned', 'lotus', 'plain']
WIDTH = 866


def source():
    return painting(str(MISSION / 'chatgpt/drain-wall.png'), keyed=False, colours=48)


def narrow(wall, width=100):
    """Two shut bays pressed close, a whole pillar between them: what is seen behind the squeeze."""
    left, right = PILLARS[4]
    plain = bay(wall, 'plain')
    near = (width - (right - left)) // 2
    far = width - (right - left) - near
    # each keeps the painted corbels at both its ends, and gives up its middle
    first = [plain[:, :near // 2], plain[:, near // 2 - near:]]
    second = [plain[:, ::-1][:, :far // 2], plain[:, ::-1][:, far // 2 - far:]]
    shaft = np.asarray(wall.crop((left, 0, right, wall.height)))

    return np.concatenate([*first, shaft, *second], 1)


def part_of(wall, one):
    if isinstance(one, int):
        return opening(wall, one)

    if one == 'plain-turned':
        return bay(wall, 'plain')[:, ::-1]

    return {'narrow': narrow, 'broken': broken}[one](wall) if one not in BAYS else bay(wall, one)


def assembled():
    wall = source()
    parts = []
    for i, one in enumerate([*PLAN, None]):
        left, right = PILLARS[(i * 2 + 1) % len(PILLARS)]
        parts.append(np.asarray(wall.crop((left, 0, right, wall.height))))
        if one is not None:
            parts.append(part_of(wall, one))

    whole = np.concatenate(parts, 1)
    out = np.zeros((HEIGHT, max(WIDTH, whole.shape[1]), 4), np.uint8)
    out[DOWN:DOWN + whole.shape[0], :whole.shape[1]] = whole[:HEIGHT - DOWN]

    return out


def stepped_back(values):
    """The painting in the drain's shade, the air of the hall over it, lost in the dark under the roof."""
    rgb = values[..., :3].astype(float)
    grey = (rgb @ (0.3, 0.59, 0.11))[..., None]
    colour = (grey + (rgb - grey) * KEPT) * SHADE
    colour += (AIR - colour) * AIR_SHARE

    rows, columns = np.arange(values.shape[0])[:, None], np.arange(values.shape[1])
    share = np.interp(columns, *zip(*KEY))[None] * np.interp(rows, [14, 30, 62], [0.1, 0.42, 1])
    share = share + np.interp(columns, *zip(*MIST))[None] * np.interp(rows, *zip(*MIST_ROWS)) * LIFT

    return DARK + (colour - DARK) * share[..., None]


def wall():
    values = assembled()
    values[:DOWN] = values[DOWN]
    solid = values[..., 3] > 0
    solid[:DOWN] = True
    values[..., :3] = stepped_back(values).round()
    # under the painting's water the wall goes on down in the dark
    low = np.arange(HEIGHT) >= DOWN + 170
    values[low, :, :3] = (DARK * 0.8).astype(int)
    values[..., 3] = np.where(solid | low[:, None], 255, 0)
    values[values[..., 3] == 0] = 0

    return with_niches(Image.fromarray(few(values, COLOURS)))


def layers():
    return {'conduit-drain': wall()}
