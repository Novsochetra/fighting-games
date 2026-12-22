"""The block on the smith's bench, the frame saw left standing in the cut they had begun in it."""
import numpy as np

from pd_dress_hill_lift import shadowed
from pd_dress_hill_tone import WOOD
from pd_hill_kit import picture_of
from pd_zone_cut_flames import warm_rim
from pd_zone_cut_stack import STONE, WET, face
from pd_zone_cut_wares_drawn import STEEL
from pd_zone_cut_wood import DARK, ROPE, pole

# the picture, and the block's box in it
SAWN, BLOCK = (54, 44), (9, 21, 36, 23)
# the blade's two ends, deeper on the left, where the last stroke stopped
BLADE = ((2, 24), (51, 19))
# the forge's fire as this picture counts it
FROM_BLOCK = (-37, 24)


def bladed(pixels):
    """The blade from arm to arm, its teeth down; the block drawn after it hides what is sunk in the cut."""
    (left, low), (right, high) = BLADE
    for x in range(left, right + 1):
        row = round(low + (high - low) * (x - left) / (right - left))
        pixels[row - 2:row + 1, x] = [(*STEEL[4], 255), (*STEEL[2], 255), (*STEEL[1], 255)]
        if x % 2:
            pixels[row + 1, x] = (*STEEL[2], 255)


def framed(pixels):
    """An arm at either end of the blade, the stretcher between them, and the twisted cord with its winding stick
    that draws their tops together."""
    pole(pixels, (5, 15), (49, 10), (2.6, 2.6), WOOD, 7)
    for foot, top, seed in (((3, 27), (5, 7), 5), ((50, 22), (49, 2), 6)):
        pole(pixels, foot, top, (3.4, 3), WOOD, seed)
        pixels[foot[1], foot[0] - 1:foot[0] + 2, :3] = DARK
    for x in range(6, 49):
        row = round(8 - 5 * (x - 5) / 44)
        pixels[row, x] = (*ROPE[3 if x // 2 % 2 else 1], 255)
        pixels[row + 1, x] = (*ROPE[1 if x // 2 % 2 else 2], 255)
    pole(pixels, (27, 14), (28, 3), (2, 2), WOOD, 9)


def dusted(pixels):
    """The red dust the saw has thrown: along the cut's lip, and down the face in thin runs."""
    left, top, wide, _ = BLOCK
    rng = np.random.default_rng(9)
    for x in range(left + 2, left + wide - 2):
        for down in range(int(rng.choice((0, 1, 1, 2, 3, 5)))):
            pixels[top + 1 + down, x, :3] = STONE[5 if (x + down) % 3 else 4]


def half_cut():
    """`cut-half-cut`"""
    wide, tall = SAWN
    pixels = np.zeros((tall, wide, 4))
    bladed(pixels)
    left, top, across, _ = BLOCK
    hidden = pixels[top - 3:top].copy()
    face(pixels, BLOCK, 3.5, 151)
    pixels[top - 3:top] = np.where(hidden[..., 3:] > 0, hidden, pixels[top - 3:top])
    for x in range(left + across - 9, left + across - 1):
        pixels[top, x, :3] = WET[x % 3]
    dusted(pixels)
    framed(pixels)

    return shadowed(warm_rim(picture_of(pixels), FROM_BLOCK, 62), 'cut')
