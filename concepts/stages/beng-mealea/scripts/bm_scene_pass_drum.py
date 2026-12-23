"""The drum of a column in the flood that somebody stood a jar on, to keep it dry: itself, what of it is over the water,
and it and the jar upside down in that.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_drum.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp
from bm_props_matter import blank
from bm_scene_pass_cellar import stone
from bm_scene_pass_stone import painted
from bm_scene_pass_water import DEEP, FRAMES

FOLDER = 'backdrops/beng-mealea'
# the drum in the flood: what of it stands over the water, its own first and last column, and the jar's foot on it
DRUM, OVER_WATER, ROUND, FOOT = (44, 18), 4, (5, 39), (15, 29)
# its dark face, its lip in two inks, the shade on that and the joint, and its moss, lit and in the shade
TOP = ramp('#16283c', '#a8cadb', '#d5e9ec', '#4b728c', '#0f1c2c', '#7fa06a', '#38644f').round().astype(int)
# the drum the jar stands on, in the water: its first and last column, and the jar's; the drum upside down, then
# the jar, blue over the brown its foot was fired to, and the white ring where the water meets the stone
IN_THE_WATER, JAR = (275, 309), (283, 301)
DRUM_INKS, JAR_INKS, RING_INKS = ramp('#16283c', '#1c3148'), ramp('#5b4a3c', '#35628a', '#6f9db1'), ramp('#a8cadb', '#eef7f4')
RING_WIDE = 48


def drum():
    """One round of a fallen column, eight wider than the jar's foot on either side: its worn top a pale lip two rows
    deep, its face under that dark down to the water, a smaller stone sunk beside it."""
    out = blank(*DRUM)
    left, right = ROUND
    stone(out, (right - 3, 2, 44, 18), 0.24, 9)
    out.light[2, right:43] = 0.6
    stone(out, (left, 0, right, 18), 0.22, 5)
    out.light[0, left + 1:right - 1], out.light[1, left:right] = 0.94, 0.76
    # flakes of it have gone, one corner more than the other
    out.light[0, left + 1:left + 3], out.light[0, right - 5:right - 1] = np.nan, np.nan
    out.light[1, left:left + 1], out.light[1, right - 4:right] = np.nan, 0.88
    for x in (left + 8, right - 9):
        out.light[1, x:x + 2] = 0.42

    # what the jar keeps the light off
    out.light[0, FOOT[0]:FOOT[1] + 1], out.light[1, FOOT[0] + 1:FOOT[1] + 4] = 0.1, 0.34
    out.light[2:OVER_WATER, left:right] = 0.2
    out.light[OVER_WATER - 1, left:right] = 0.1
    out.light[2:OVER_WATER, left + 1:left + 4], out.light[2:OVER_WATER, right - 1] = 0.36, 0.04
    out.light[OVER_WATER:, left:right] -= 0.04
    # moss where it stays wet
    for first, last in ((left + 3, left + 7), (right - 4, right - 1)):
        out.ink[1:3, first:last] = 'moss'
        out.light[1:3, first:last] = (np.array([0.62, 0.4])[:, None])

    return painted(out)


def drum_top():
    """What of that is over the water, in the colours that are seen: the day that falls on it (bm_scene_pass_light.py) is
    so bright that nothing under it stays dark, and the jar would stand on light."""
    left, right = ROUND
    pixels = np.zeros((OVER_WATER, right - left, 4), np.uint8)
    for row, colour in enumerate((TOP[2], TOP[1], TOP[0], TOP[0])):
        pixels[row] = (*colour, 255)

    first, last = FOOT[0] - left, FOOT[1] - left
    for row, spans in enumerate((((0, 1), (2, 3), (right - left - 2, right - left), (last + 4, last + 6)), ((0, 1), (right - left - 1, right - left)))):
        for start, end in spans:
            pixels[row, start:end] = 0 if row == 0 else (*TOP[0], 255)

    # the shade of the jar, longer on the side away from the day
    pixels[0, first:last + 1, :3], pixels[1, first + 1:last + 5, :3] = TOP[4], TOP[3]
    pixels[2:, 0:3, :3], pixels[2:, 9:10, :3], pixels[2:, -6:-5, :3] = TOP[3], TOP[4], TOP[4]
    for start, end in ((4, 7), (right - left - 6, right - left - 3)):
        pixels[1, start:end, :3], pixels[2, start + 1:end, :3] = TOP[5], TOP[6]

    return Image.fromarray(pixels)


def drum_in_it(frame):
    """The ring the water draws round the drum, then the drum's own dark and the jar's colours under that, broken where
    a ripple crosses them, thinner the farther down."""
    middle = (IN_THE_WATER[0] + IN_THE_WATER[1]) // 2
    out = np.zeros((DEEP + 2, RING_WIDE, 4), np.uint8)
    dash(out, 0, (IN_THE_WATER[0] - middle, IN_THE_WATER[1] - middle), RING_INKS[1], gaps=((5 + frame) % 9, 9))
    dash(out, 1, (IN_THE_WATER[0] - middle - 3 - frame % 2, IN_THE_WATER[1] - middle + 3 + frame % 2), RING_INKS[0], gaps=((2 + 3 * frame) % 7, 7))
    for row in range(2, DEEP + 2):
        random = np.random.default_rng(row * 7 + 3)
        aside = round(1.4 * np.sin(frame * np.pi / 2 + row * 1.7))
        if row % 3 == 1:
            continue

        first, last = IN_THE_WATER if row < 6 else JAR
        slim = (row - 2) // 2 if row < 6 else max(0, row - 9)
        ink = DRUM_INKS[row % 2] if row < 6 else JAR_INKS[min(2, (row - 6) // 2)]
        dash(out, row, (first + aside + slim - middle, last + aside - slim - middle), ink)
        gap = RING_WIDE // 2 + first - middle + int(random.integers(4, last - first - 5))
        out[row, gap:gap + 2 + row // 4] = 0

    return Image.fromarray(out)


def dash(out, row, span, ink, gaps=None):
    """One row of the picture from one column to another off its middle, open at every so many when it has `gaps`."""
    columns = np.arange(span[0], span[1]) + RING_WIDE // 2
    if gaps:
        columns = columns[(columns % gaps[1]) != gaps[0]]

    out[row, columns[(columns >= 0) & (columns < RING_WIDE)]] = (*ink.astype(int), 255)


if __name__ == '__main__':
    print(save(drum(), f'{FOLDER}/dress/pass-drum.png'))
    print(save(drum_top(), f'{FOLDER}/fx/pass-drum-top.png', soft=True))
    for frame in range(FRAMES):
        print(save(drum_in_it(frame), f'{FOLDER}/fx/pass-drum-under-{frame}.png'))
