"""What the raiders built in the Ravine: the bamboo ramp onto the brick platform, every pole of it let into
the rock at a depth of its own.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_layers_west_kit import image, rgba, turned
from sp_zone_ravine_planes import planed
from sp_zone_ravine_stones import stone

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
# the ramp's own foot row, its rail, and how far under it each pole runs on
FOOT = 56
RUN_ON = (7, 11, 6, 14, 9, 16, 8, 13)
# the poles that stand on a stone left jutting out of the face instead: which stone, how far to the left of the pole
# it starts, and whether it is turned round
SEATS = {1: ('chip', 7, False), 3: ('nub', 9, True), 5: ('chip', 9, True)}
HOLE, LIP = np.array([24, 32, 42], float), np.array([226, 160, 104], float)
WEDGE = np.array([(196, 150, 100), (120, 86, 62)], float)


def picture(name):
    return Image.open(DRESS / f'{name}.png').convert('RGBA')


def poles_of(values):
    """Each upright's columns, from the row just under the rail."""
    solid = values[FOOT, :, 3] == 255
    edges = np.nonzero(np.diff(np.pad(solid.astype(int), 1)))[0].reshape(-1, 2)

    return [(int(left), int(right)) for left, right in edges if 3 <= right - left <= 7]


def socket(values, left, right, y):
    """A hole cut in the rock's face, dark over the pole's end, its lower lip in the sun, a wedge driven in."""
    values[y - 3:y + 2, left - 2:right + 2] = (*HOLE, 255)
    values[y - 4, left - 1:right + 1] = (*HOLE, 255)
    values[y + 2, left - 1:right + 2] = (*LIP, 255)
    values[y - 2:y + 1, right] = (*WEDGE[0], 255)
    values[y - 2:y + 1, right + 1] = (*WEDGE[1], 255)


def seated(picture, poles):
    """a pole's foot stands in a dent of its stone's top, and the stone throws its shade on the face under it"""
    for i, (name, back, over) in SEATS.items():
        left, _, end = poles[i]
        one = planed(turned(stone(name)) if over else stone(name), i + 3)
        foot = rgba(one)
        rows = np.nonzero(foot[:, back + 2, 3])[0]
        x, y = left - back, end - int(rows[0]) - 2
        shade = np.zeros_like(foot)
        shade[foot[..., 3] > 0] = (*HOLE, 150)
        for down in (1, 2):
            picture.alpha_composite(image(shade), (x + down, y + down))

        picture.alpha_composite(one, (x, y))

    return picture


def scaffold():
    ramp = rgba(picture('scaffold-ramp'))
    values = np.zeros((ramp.shape[0] + 32, ramp.shape[1] + 6, 4), float)
    values[:FOOT + 1, 3:-3] = ramp[:FOOT + 1]
    poles = [(left, right, FOOT + more) for (left, right), more in zip(poles_of(values), RUN_ON)]
    for i, (left, right, end) in enumerate(poles):
        if i not in SEATS:
            socket(values, left, right, end)

        values[FOOT:end + 1, left:right] = values[FOOT, left:right]
        # into the hole's own shade
        values[end - 2:end + 1, left:right, :3] *= 0.6

    return seated(image(values), poles)


def build():
    return {'ra-scaffold': scaffold()}
