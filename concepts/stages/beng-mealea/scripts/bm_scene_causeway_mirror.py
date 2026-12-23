"""The moat's far water (`moat-mirror`): the far shore and the sky upside down in it, broken into dashes
that get longer toward the viewer, a lit line along the shore, mist lying on it."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_causeway_far import FOOT, TALL, WIDE
from bm_scene_causeway_sky import stepped
from bm_scene_causeway_temple import light_of

# the sky in the water, from the shore to the viewer, and what stands on the shore, in the same steps
CLEAR = ramp('#eaf2d8', '#d6ecda', '#bfe4db', '#a9dbd8', '#96d1d2', '#85c6ca', '#76bbc0', '#69b0b6')
DEEP = ramp('#b6d5b6', '#a0cab5', '#8bbeb2', '#79b2ae', '#6ba7a8', '#5f9ca2', '#55929b', '#4b8894')
GLINT, GOLD = np.array([255, 251, 224]), np.array([255, 224, 142])
MIST = np.array([233, 239, 212])


def dashes(row, seed):
    """How far each pixel of a row is pushed: the same for a dash's whole length."""
    down = row - FOOT
    length = 4 + down // 5
    push = noise((WIDE, 8), (length * 2.2, 8), seed + row)[0]

    return np.round(push * (0.6 + down * 0.11)).astype(int)


def mirror(shore):
    """Where the shore's own dark lies on the water, by row and column, and how light it is there."""
    solid = shore[..., 3] > 0
    light = light_of(shore)
    dark, tone = np.zeros((TALL, WIDE), bool), np.zeros((TALL, WIDE))
    for row in range(FOOT + 1, TALL):
        source = FOOT - int((row - FOOT) * 1.9)
        if source < 0:
            break

        columns = np.clip(np.arange(WIDE) + dashes(row, 40), 0, WIDE - 1)
        dark[row], tone[row] = solid[source, columns], light[source, columns]

    return dark, tone


def mirrored(shore):
    dark, tone = mirror(np.asarray(shore))
    row = np.arange(TALL)[:, None]
    down = np.clip((row - FOOT) / (TALL - FOOT), 0, 1)
    swell = noise((WIDE, TALL), (34, 3), 7) * 0.09 + noise((WIDE, TALL), (12, 2), 8) * 0.05
    out = stepped(np.clip(down ** 0.85 + swell, 0, 1), CLEAR, dashes=51)
    # what is pale over the water is pale in it
    under = stepped(np.clip(down ** 0.85 + swell - (tone - 150) / 420, 0, 1), DEEP, dashes=52)
    # a breath of wind opens long lines of sky in it
    dark &= noise((WIDE, TALL), (38, 2.1), 21) + noise((WIDE, TALL), (90, 9), 22) * 0.4 < 0.34 + down * 0.6
    out[dark] = under[dark]

    # light lies in broken lines where the sky is open, thick by the shore and thin toward the viewer
    bright = noise((WIDE, TALL), (15, 1.6), 12) + noise((WIDE, TALL), (70, 14), 13) * 0.7
    open_sky = ~dark & (row > FOOT + 2)
    out[open_sky & (bright > 0.7 + down * 0.5)] = GLINT
    out[open_sky & (bright > 0.7 + down * 0.5) & (bright < 0.78 + down * 0.5)] = GOLD
    out[(row == FOOT + 1) & (noise((WIDE, TALL), (22, 4), 15) > -0.35)] = MIST

    picture = np.dstack([out, np.where(row > FOOT, 255, 0) + np.zeros((TALL, WIDE))]).astype(np.uint8)
    picture[picture[..., 3] == 0] = 0

    return Image.fromarray(picture)


# the sun's own path over the water, under the bright cloud: its box on the picture
PATH = (150, 156, 450, 192)
FRAMES = 4


def glitter():
    """Short level lights that open and close along the path, thick in its middle, their frames side by side."""
    left, top, right, foot = PATH
    wide, tall = right - left, foot - top
    row, x = np.mgrid[0:tall, 0:wide]
    about = 1 - np.abs(x / wide - 0.42 - row / tall * 0.06) * (2.6 - row / tall * 0.9)
    frames = []
    for frame in range(FRAMES):
        lit = np.maximum(*(noise((wide, tall), (7 + 3 * i, 1.3), 90 + 7 * i + frame) for i in range(2)))
        out = np.zeros((tall, wide, 4), np.uint8)
        on = lit + about * 0.55 > 1.02
        out[on] = (*GLINT, 255)
        out[on & (lit + about * 0.55 < 1.1)] = (*MIST, 255)
        frames.append(out)

    return Image.fromarray(np.hstack(frames))


# the same path once more at the ferry, where it lies on the water between him and the outer gate, right behind the gong
ROAD = (104, 52)


def sun_road(frame):
    """Level lights again, close together in its middle and longer toward the viewer, some of them gold."""
    wide, tall = ROAD
    row, x = np.mgrid[0:tall, 0:wide]
    down = row / tall
    about = 1 - np.abs(x - wide * (0.5 + down * 0.06)) / (wide * (0.2 + down * 0.3))
    lit = np.maximum(*(noise((wide, tall), (5 + 5 * i, 1.3), 140 + 7 * i + frame) for i in range(2)))
    glow = lit + np.clip(about, -1, 1) * 0.72
    out = np.zeros((tall, wide, 4), np.uint8)
    out[glow > 0.98] = (*MIST, 255)
    out[glow > 1.1] = (*GOLD, 255)
    out[glow > 1.24] = (*GLINT, 255)
    out[about < -0.35] = 0

    return Image.fromarray(out)
