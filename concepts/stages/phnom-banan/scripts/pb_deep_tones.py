"""The Deep's three paintings (chatgpt/ground) in the colours of a real cave: the blue of their rock goes over into a dark,
warm grey brown, as light as it was, and the pale stone he walks on a little into the shade. Only the paintings are
toned here; the user's Pixelize makes the pixels and the colours after it.

    ~/flux3-env/bin/python -B pb_deep_tones.py       # writes deep-block-warm, deep-wall-warm and deep-teeth-warm.png
"""
import numpy as np
from PIL import Image

from pb_painted_parts import GROUND, LIGHT

# how light a spot was painted, and the rock's own colour there
STEPS = [0, 30, 60, 90, 125, 160, 255]
ROCK = np.array([[14, 11, 13], [32, 26, 27], [64, 54, 49], [93, 80, 69], [126, 110, 93], [158, 141, 119], [226, 212, 188]])
PALE = np.array([0.93, 0.92, 0.94])
# the wall was painted much darker than the block before it
WALL_LIFT = 1.55


def rock_of(light):
    return np.stack([np.interp(light, STEPS, ROCK[:, channel]) for channel in range(3)], -1)


def warmed(name, lift=1, pale=True):
    values = np.asarray(Image.open(GROUND / f'{name}.png').convert('RGB')).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    light = values @ LIGHT * lift
    out = rock_of(light)
    if pale:
        backdrop = (red > green + 60) & (blue > green + 60)
        stone = (red > blue + 8) & ~backdrop
        out[stone] = values[stone] * PALE
        out[backdrop] = values[backdrop]

    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def build():
    warmed('deep-block-3').save(GROUND / 'deep-block-warm.png')
    warmed('deep-teeth-2').save(GROUND / 'deep-teeth-warm.png')
    warmed('deep-wall', WALL_LIFT, pale=False).save(GROUND / 'deep-wall-warm.png')


if __name__ == '__main__':
    build()
