"""What stirs the flood, in each zone's own colours: the effects builder's drawings (pd_fx_touch,
pd_fx_rush) and the crest that runs ahead of a rise, their one set of colours changed for the look's."""
import numpy as np
from PIL import Image

import pd_fx_rush as rush
from pd_art import home
from pd_fx_tools import FOAM, FRAMES, PEWTER, SILT, SPILL, array

SURGE = (150, 24)
# where the crest and the two swells after it stand, how tall they are and how far their backs run
SWELLS = [(22, 12, 58), (74, 7, 40), (112, 4, 30)]
# the rows of the torrent's picture that are waves
WAVES = 21


def between(first, last, share):
    return tuple(start + (end - start) * share for start, end in zip(first, last))


def inks(look):
    """Every colour the drawings are made of, and what it is in this look."""
    spill = [between(look['ramp'][4], look['foam'], share) for share in (0.05, 0.3, 0.56, 0.8, 1)]
    pairs = [*zip(SILT, look['ramp']), *zip(PEWTER, look['light']), *zip(SPILL, spill), (FOAM, look['foam'])]

    return {tuple(old): new for old, new in pairs}


def dyed(pixels, look):
    out = pixels.copy()
    for old, new in inks(look).items():
        out[(pixels[..., :3].round() == old).all(-1), :3] = new

    return out


def surge(frame):
    """The torrent's own waves, one tall and two after it, turned to run to the right."""
    pixels = np.zeros((rush.HEIGHT, rush.WIDTH, 4))
    for i, (x, tall, back) in reversed(list(enumerate(SWELLS))):
        rush.lay_wave(pixels, (x, tall + (0.8 if (frame + i) % 2 else 0), back))

    lay_spray(pixels, frame)
    width, height = SURGE
    cut = pixels[:height, 2 : 2 + width][:, ::-1]
    # the crest rides on the water that is there: nothing of it lies under the line
    cut[rush.LEVEL + 1 :] = 0

    return cut


def lay_spray(pixels, frame, seed=5):
    rng = np.random.default_rng(seed)
    x, tall, _ = SWELLS[0]
    for _ in range(7):
        age = (rng.random() + frame / FRAMES) % 1
        column = round(x - 4 - rng.uniform(1, 11) * age)
        row = round(rush.LEVEL - tall * (1.25 - 1.1 * age**2) - rng.uniform(0, 3))
        for wide in range(2):
            pixels[max(row, 0), column + wide] = (*(FOAM if wide else PEWTER[3]), 255)


def lap(frame):
    """Froth heaped against the wall at its right, washing out along the line and back."""
    out = np.zeros((6, 14, 4))
    reach = [7, 11, 13, 9][frame]
    for step in range(reach):
        if step % 4 == 3 and step > 4:
            continue

        up = 2 if step < 2 + frame % 2 else 1 if step < reach * 0.55 else 0
        x = 13 - step
        for row in range(3 - up, 4):
            out[row, x] = (*(FOAM if row == 3 - up else SPILL[3]), 255)

    return out


def kept(name):
    return array(Image.open(home(f'fx/{name}.png')))


def turned(pixels):
    return pixels[:, ::-1]


def marks():
    """{name: its frames}, each frame of one size, in the drawings' own colours."""
    found = {name: [kept(f'{name}-{i}') for i in range(count)]
             for name, count in (('ring', 4), ('wade', 4), ('wake', 4), ('splash-s', 5), ('splash-l', 5))}
    found['surge'] = [surge(frame) for frame in range(FRAMES)]
    found['lap'] = [lap(frame) for frame in range(FRAMES)]
    found['wake-back'] = [turned(frame) for frame in found['wake']]
    found['lap-back'] = [turned(frame) for frame in found['lap']]

    return found


def torrent():
    """The waves of running water, to the left and to the right, two frames of 256 side by side."""
    left = [kept(f'rush-{frame}')[:WAVES] for frame in range(FRAMES)]

    return [*left, *(turned(frame) for frame in left)]
