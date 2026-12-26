"""The far plate of Baray's Edge, one painting from its top to its foot (`np-sky-edge`): a hazy morning sky
with its few clouds, the palms of the far shore, and the still lake that gives both back. Only its light is
set here: straw over the low sun at the left, pale blue-green away from it, the lake deeper toward the front.
"""
import numpy as np
from PIL import Image

from np_art import painting
from np_fit import folded
from np_layers_water_kit import LIGHT, TALL, mix, ramp

# as wide as the painting is at this size; the horizon on the Gallop's own row, as the two lakes are one
WIDE, HORIZON = 460, 96
# the painting twice, the lake's front rows at double the size as they lie nearer: (its width, the row of
# its horizon, its column under the plate's first)
FAR, NEAR = (560, 175, 100), (1120, 350, 310)
# rows under the horizon that still show the far palms' image
SHORE = 15

# what the light is multiplied by, by the plate's row, under the sun and away from it
WARM = ramp([(0, '#ccb890'), (52, '#e0c08e'), (95, '#eac896'), (96, '#bccab6'), (131, '#a4c2ba'),
             (170, '#86b0b2'), (216, '#528492')])
COOL = ramp([(0, '#a8bcb8'), (52, '#bec6b4'), (95, '#dcc8a2'), (96, '#b0c8be'), (131, '#9cc2c0'),
             (170, '#80aeb4'), (216, '#508294')])
# the undersides of its clouds, which came out as olive as the shore: the painter's ink for them holds
# less red than any other of the sky (RED), and each cloud takes one dove grey, warm by the sun, bluer away from it
RED, PALMS = 208, 19
CLOUDS, DOVES = (190, 332), np.array([(187, 175, 140), (158, 174, 159), (149, 170, 162)], np.uint8)
# how much of the morning is up
CLEAR = 1.07
# the far shore stands in the haze: this much of the way to it
HAZE, THICK = (186, 178, 146), 0.42


def pixels_of(width):
    return np.asarray(painting('sky-edge', width=width, colours=48, keyed=False).convert('RGB')).astype(float)


def whole():
    """Sky, shore and lake on the plate's rows."""
    out = np.zeros((TALL, WIDE, 3))
    wide, line, left = FAR
    cut = pixels_of(wide)[line - HORIZON:line + SHORE, left:left + WIDE]
    out[:len(cut)] = cut

    wide, line, left = NEAR
    front = pixels_of(wide)[line + SHORE * 2:, left:left + WIDE]
    rows = np.minimum(np.arange(TALL - len(cut)), len(front) - 1)
    out[len(cut):] = front[rows]

    return out


def morning(pixels):
    away = np.clip((np.arange(WIDE) - 60) / 260, 0, 1)[None, :, None]
    warm, cool = (np.array([light(row) for row in range(TALL)])[:, None] / 255 for light in (WARM, COOL))

    return pixels * (warm * (1 - away) + cool * away) * CLEAR


def hazed(pixels):
    """Palms and woods on the horizon, and their image, told by how dark they are on their own row."""
    rows = slice(HORIZON - 18, HORIZON + SHORE)
    light = pixels[rows] @ LIGHT
    trees = light < np.percentile(light, 70, axis=1, keepdims=True) - 12
    trees[13:19] = light[13:19] < 170
    pixels[rows][trees] = mix(pixels[rows][trees], np.array(HAZE, float), THICK)

    return pixels


def doved(picture, painted):
    """The clouds' undersides out of the olive of the shore."""
    pixels = np.asarray(picture.convert('RGB')).copy()
    rows, columns = np.nonzero(painted[:HORIZON - PALMS, :, 0] < RED)
    pixels[rows, columns] = DOVES[np.digitize(columns, CLOUDS)]

    return Image.fromarray(pixels)


def plate():
    painted = whole()
    lit = np.clip(hazed(morning(painted)), 0, 255).round().astype(np.uint8)

    return doved(folded(Image.fromarray(lit).convert('RGBA'), 44), painted)
