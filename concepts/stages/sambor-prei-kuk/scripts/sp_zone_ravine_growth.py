"""What grows on the Ravine's rims beside its painted grass, so no two neighbours match: tufts drawn blade by
blade in that grass's own straw (a low fan, a tall one in seed), and the stump by the way out, its far side turned away in steps and not as one flat band.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME
from sp_dress_kit import grounded
from sp_layers_west_kit import image, rgba

# the painted tuft's straw, from its root to a blade in the sun
STRAW = np.array([(119, 62, 24), (154, 100, 32), (191, 138, 62), (228, 192, 116), (250, 238, 172)], float)
SEED = np.array([(214, 160, 96), (166, 108, 62)], float)


def blade(values, root, way, shade):
    """from its root out, bending down as it goes; `way` is (its angle, how long it is, how it bends)"""
    x, y = root
    angle, long, bend = way
    for step in range(long):
        share = step / max(1, long - 1)
        tone = np.clip(share * 3.4 + shade, 0, 4)
        if 0 <= round(x) < values.shape[1] and 0 <= round(y) < values.shape[0]:
            values[round(y), round(x)] = (*STRAW[int(tone)], 255)

        angle += bend * (1 if np.cos(angle) < 0 else -1) * share
        x, y = x + np.cos(angle), y - np.sin(angle)

    return x, y


def tuft(size, seed, blades, form):
    """`form` is how far its outmost blades lean, how they bend and how long its seed heads are"""
    wide, tall = size
    spread, bend, heads = form
    chance = np.random.default_rng(seed)
    values = np.zeros((tall, wide, 4), float)
    for i in range(blades):
        across = np.sign(chance.uniform(-1, 1)) * ((i + chance.uniform(0.1, 0.9)) / blades) ** 1.3
        angle = np.pi / 2 - across * spread
        long = round((tall - 2) * chance.uniform(0.6, 1) * (1 - 0.18 * abs(across)))
        # the lit ones are the ones that look up and left
        shade = 0.9 - across * 0.7 + chance.uniform(-0.5, 0.5)
        root = (wide / 2 + across * wide * 0.16, tall - 1)
        x, y = blade(values, root, (angle, long, bend * chance.uniform(0.3, 1)), shade)
        if i % 3 == 1 and heads:
            for down in range(heads):
                at = round(y) + down, round(x) + (down % 2)
                if 0 <= at[0] < tall and 0 <= at[1] < wide:
                    values[at] = (*SEED[down % 2], 255)

    return image(values)


TUFTS = {
    'ra-grass-fan': ((30, 15), 4, 19, (1.2, 0.12, 0)), 'ra-grass-tall': ((24, 31), 12, 19, (0.66, 0.05, 4)),
}


def tufts():
    return {name: grounded(tuft(*how), 'no', name, thick=0) for name, how in TUFTS.items()}


# the stump's far side from its lit bark out, and the row its splintered rim ends at there
FAR_SIDE = [(96, 74, 54), (72, 64, 54), (50, 62, 64), (36, 52, 60)]
SPLINTERS = {0: 4, 1: 7, 2: 11, 3: 9}


def stump():
    values = rgba(Image.open(GAME / 'backdrops/sambor-prei-kuk/dress/ra-stump.png').convert('RGBA'))
    teal = (values[..., 3] > 0) & (values[..., 2] > values[..., 0] + 20) & (np.indices(values.shape[:2])[0] < values.shape[0] - 3)
    for y in range(values.shape[0]):
        for i, x in enumerate(np.flatnonzero(teal[y])):
            # the grain runs down it: one column in three a step darker
            step = min(3, i + (x % 3 == 0) + (y % 7 == x % 7))
            values[y, x] = 0 if y < SPLINTERS[min(i, 3)] else (*FAR_SIDE[step], 255)

    # no splinter hangs beside it
    labels, count = ndimage.label(values[..., 3] > 0)
    sizes = ndimage.sum(labels > 0, labels, range(1, count + 1))
    values[labels != 1 + int(np.argmax(sizes))] = 0

    return image(values)


def build():
    return {'ra-stump-b': stump()}
