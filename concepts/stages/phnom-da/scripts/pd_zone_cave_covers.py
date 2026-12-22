"""What raiders hide behind in the Cave: the camp's stalagmites, in the buff of old flowstone, and the
sledge with the last stone they cut out of the hill, a moulded sandstone block roped down on it."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_hill_kit import picture_of, rgba
from pd_kit_matter import noise, ramp

FLOW = ramp('#33281f', '#4d3d2e', '#6d5840', '#8e7453', '#ab8f68', '#c4a97e', '#d8c298')
SAND = ramp('#2f2826', '#4d433d', '#6c6055', '#8b7d6b', '#a89a81', '#c3b598')
HEMP = ramp('#3a2416', '#7a5230', '#b28249', '#dcb273')
# the block on the sledge, in its picture's columns and rows
BLOCK = (9, 0, 36, 25)


def weathered(name):
    """A small piece of the hill's dress whose pale stone goes to old buff; leaves and shade as they were."""
    pixels = rgba(Image.open(home(f'dress/{name}.png')))
    light = light_of(pixels)
    pale = (pixels[..., 3] == 255) & (np.ptp(pixels[..., :3], axis=-1) < 62) & (light > 70)
    pixels[pale, :3] = FLOW[np.clip((light[pale] - 60) / 34, 1, 5).round().astype(int)]

    return picture_of(pixels)


def light_of(pixels):
    return pixels[..., :3] @ np.array([0.3, 0.59, 0.11])


def stalagmites():
    """The painted cluster on the flowstone's own ramp; its shade on the ground stays as it is."""
    pixels = rgba(Image.open(home('dress/hide-stalagmites.png')))
    solid = pixels[..., 3] == 255
    tones = np.clip((light_of(pixels) - 26) / 205, 0, 1) * 6
    tones += noise((pixels.shape[1], pixels.shape[0]), (4, 9), 241) * 0.45
    pixels[solid, :3] = FLOW[np.clip(tones, 0, 6).round().astype(int)][solid]

    return picture_of(pixels)


def sledge():
    pixels = rgba(Image.open(home('dress/hide-sledge.png')))
    left, top, right, foot = BLOCK
    here = pixels[top:foot, left:right].copy()
    red, blue = here[..., 0], here[..., 2]
    stone = (here[..., 3] == 255) & (np.abs(red - blue) < 26)
    height, width = stone.shape
    y, x = np.mgrid[0:height, 0:width]
    tones = np.clip((light_of(here) - 30) / 120, 0, 1) * 2.6 + 1.3 + noise((width, height), (6, 4), 243) * 0.5
    # a moulding along its upper edge: a lit fillet, a shadowed groove, a round, a groove
    for row, change in ((4, -1.6), (5, 1.0), (6, 0.5), (7, -1.7), (8, 0.6)):
        tones[y == row] += change
    # the holes it was lifted by
    for hole_x, hole_y in ((8, 14), (19, 12), (14, 19)):
        tones[(np.abs(x - hole_x) < 1) & (np.abs(y - hole_y) < 2)] = 0
        tones[(x == hole_x + 1) & (np.abs(y - hole_y) < 2)] += 0.7
    here[stone, :3] = SAND[np.clip(tones, 0, 5).round().astype(int)][stone]
    pixels[top:foot, left:right] = here

    return picture_of(roped(pixels))


def roped(pixels):
    """Two turns of rope over the block and down to the sledge's bed."""
    for column in (15, 28):
        for row in range(0, 27):
            if pixels[row, column, 3] < 255:
                continue

            for step in range(3):
                pixels[row, column + step] = (*HEMP[(3, 2, 0)[step] - ((row + step) % 3 == 0) * (step < 2)], 255)

    return pixels
