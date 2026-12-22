"""How a room on the far bank shows its light, no two alike: a plain window, an open doorway with a hearth low in it, a
window with one leaf of its shutter drawn, a small lamp hung out under the eave with the window behind it dark."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of, pixels_of
from pd_back_water_lit import AMBER, lit

BOARDS = tones('2f3d42', '4a5a5c', '66756f')
DOOR = 11
# the lamp under the eave of the red house's porch, by its post: column and row of its cord on the picture
EAVE = (53, 33)
LAMP = [((226, 148, 74), 3), ((250, 212, 140), 1)]


def window(picture, box, is_lit):
    return lit(picture, [box], 6) if is_lit else picture


def hearth(picture, box, is_lit):
    left, top, right, _ = box

    return lit(picture, [(left, top, right, top + DOOR)], 4, (0.4, 1)) if is_lit else picture


def half_shuttered(picture, box, is_lit):
    left, top, right, foot = box
    pixels = pixels_of(window(picture, box, is_lit))
    middle = (left + right) // 2
    pixels[top:foot, middle:right] = (*BOARDS[1], 255)
    pixels[top:foot, right - 1] = (*BOARDS[0], 255)
    pixels[top, middle:right] = (*BOARDS[2], 255)

    return picture_of(pixels)


def under_the_eave(picture, _, is_lit):
    x, y = EAVE
    pixels = pixels_of(picture)
    pixels[y:y + 2, x] = (*BOARDS[0], 255)
    if is_lit:
        rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
        near = np.round(np.clip(1 - np.hypot(columns - x, rows - y - 4) / 8, 0, 1) * 4) / 4 * 0.4
        around = (near > 0) & (pixels[..., 3] > 0)
        warm = pixels[..., :3] * (1 - near[..., None]) + AMBER * near[..., None]
        pixels[around, :3] = warm[around]

    pixels[y + 2:y + 7, x - 1:x + 2] = (*BOARDS[0], 255)
    if is_lit:
        for colour, high in LAMP:
            pixels[y + 6 - high:y + 6, x - (high > 1):x + 1 + (high > 1)] = (*colour, 255)

    return picture_of(pixels)


# by the lamp's name, for those that are not a plain window
SHOWN = {'small': hearth, 'thatch-b': half_shuttered, 'red': under_the_eave}


# a room nobody has lit, seen through the rain: its dark, a leaf of its shutter left ajar in it, and the sill
UNLIT = [np.array(tone) for tone in ((56, 68, 78), (74, 90, 93), (92, 108, 106))]
BLACK = 54


def in_the_haze(pixels, box):
    """What is still black in an opening, a door's all the way down, goes no darker than its layer's shade."""
    left, top, right, foot = box
    is_black = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < BLACK)
    while is_black[foot, left + 1:right - 1].all():
        foot += 1

    part, black = pixels[top:foot, left:right], is_black[top:foot, left:right]
    tone = np.zeros(black.shape, int)
    tone[:, :max(2, (right - left) // 3)] = 1
    tone[-1] = 2
    part[black, :3] = np.array(UNLIT)[tone[black]]


def with_its_light(picture, lamp, box, is_lit):
    return SHOWN.get(lamp, window)(picture, box, is_lit)
