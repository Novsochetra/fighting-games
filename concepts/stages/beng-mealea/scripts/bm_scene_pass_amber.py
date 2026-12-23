"""What a lamp makes of a colour it falls on. From the rim of its round in, blue stone goes over by small steps: a warm
grey-blue, a dull tan, copper, ochre, gold. Every step is lighter than the one before it and none is darker than the
stone was, so the round is light on a wall and has no edge of its own. Lines and joints stay the darkest thing of their
stone, as each colour is brightened by a share of its own light.
"""
import numpy as np

from bm_inks import LAMPLIT
from bm_scene_pass_light import grid

WEIGHTS = np.array((0.3, 0.59, 0.11)) / 255
LIGHTS = LAMPLIT @ WEIGHTS
# for every step, from the rim of a round in: how much brighter it makes a colour, and how far that goes over to the
# lamp's own ink of the same light
BRIGHTER = (1.0, 1.06, 1.12, 1.19, 1.28, 1.4, 1.58, 1.84, 2.14)
TURNED = (0, 0.2, 0.42, 0.64, 0.82, 0.93, 1.0, 1.0, 1.0)
STEPS = len(BRIGHTER) - 1
# in a niche, whose back throws the light about: how light each step is at the least, of all that is lighter than a joint
GLOW, GLOWS_OVER = (0, 0.14, 0.18, 0.23, 0.3, 0.38, 0.46, 0.54, 0.62), 0.14
# and how much brighter all of it is there than on an open wall
THROWN = 1.12
# over this the lamp adds less and less, or the day on a stone would burn out
KNEE, PALEST = 0.72, 0.95
# leaves and moss stay green, and what is gold or red already keeps most of that
GREEN, WARM = 0.66, 0.68
# two steps give way to each other over this much of one, so each is a clear band and no edge is seen between them
OVER = 0.62


def kept(rgb):
    """How much of its own hue a colour keeps in the lamp's light: blue stone none of it."""
    red, green, blue = np.moveaxis(rgb, -1, 0)
    greatest = np.maximum(rgb.max(-1), 1)
    warm = np.clip((greatest - blue) / greatest * 1.3 - 0.1, 0, WARM)

    return np.where((green > red + 5) & (green > blue + 5), GREEN, warm)


def wanted(light, step, glows):
    out = light * np.array(BRIGHTER)[step]
    if glows:
        out = np.maximum(out * THROWN, np.array(GLOW)[step] * np.clip(light / GLOWS_OVER, 0, 1))

    out = np.where(out > KNEE, KNEE + (out - KNEE) * 0.5, out)

    return np.maximum(np.minimum(out, PALEST), light)


def in_amber(rgb, step, glows=False):
    """`rgb`, 0 to 255, at each step of a lamp's light, 0 for none. Where it `glows` nothing stays dark near the flame."""
    step = np.clip(step, 0, STEPS)
    light = np.maximum(rgb @ WEIGHTS, 0.02)
    much = wanted(light, step, glows)
    own = np.minimum(rgb * (much / light)[..., None], 255)
    warm = np.stack([np.interp(much, LIGHTS, LAMPLIT[:, i]) for i in range(3)], -1)
    hue = kept(rgb)
    left = np.maximum(hue, 1 - np.array(TURNED)[step])[..., None]
    out = own * left + warm * (1 - left)
    # half way between blue and copper, or red cloth and tan, lies mauve: the green of a warm grey keeps it tan
    out[..., 1] = np.maximum(out[..., 1], (out[..., 0] + out[..., 2]) / 2)
    # what was clipped on the way is made up for, so that nothing comes out darker than it was
    out = out * np.maximum(much / np.maximum(out @ WEIGHTS, 0.01), 1)[..., None]

    return np.where((step > 0)[..., None], out.clip(0, 255), rgb)


def steps_of(share):
    """Which step of a round's light each pixel takes, by how near its flame it is: 0 past the rim, 1 at the flame."""
    place = share * (STEPS + 0.9)
    dither = (grid(*share.shape) - 0.5) * OVER

    return np.where(share > 0, np.floor(place + dither), 0).clip(0, STEPS).astype(int)
