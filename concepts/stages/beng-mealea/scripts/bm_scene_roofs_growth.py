"""What grows in the damp under the Gallery Roofs besides its ferns, each only once: a taro in the rain
water, a creeper from an eave, a fig that has just found a joint in the wall; and roof stones that came
down into the shade, dry or with the water standing round them."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, outlined
from bm_inks import LEAF
from bm_kit_matter import noise, ramp
from bm_scene_roofs_courses import COLD

LINE = (20, 38, 58)
GREEN = LEAF['pass']
# the side of a leaf that has the sun or the lamp on it
WARM = ramp('#3f6b47', '#6f9350', '#a8b25c', '#d8d07c')
SWAY = (0, 1, 1, 0)


def clear(wide, tall):
    return np.zeros((tall, wide, 4), np.uint8)


def heart(out, middle, half, tilt, lit=0):
    """One broad leaf that hangs by its notch, a pale rib down it, the half on the side `lit` in the light."""
    tall, wide = out.shape[:2]
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    across, down = x - middle[0], y - middle[1]
    aside, along = across * np.cos(tilt) + down * np.sin(tilt), -across * np.sin(tilt) + down * np.cos(tilt)
    along = (along + half * 0.7) / (half * 2)
    reach = half * np.sqrt(np.clip(np.sin(np.pi * np.clip(along, 0, 1) ** 0.6), 0, 1))
    there = (along > 0) & (along < 1) & (np.abs(aside) < reach) & ~((along < 0.14) & (np.abs(aside) < 0.8))
    turned = np.sign(aside) * (lit or -1)
    tone = 3.0 + turned * 0.9 - along * 0.9
    colours = GREEN[np.clip(tone.round(), 0, len(GREEN) - 1).astype(int)]
    if lit:
        warm = there & (turned > 0) & (along < 0.8)
        colours = np.where(warm[..., None], WARM[np.clip((2.6 - along * 2 + (np.abs(aside) > reach * 0.55)).round(), 0, 3).astype(int)], colours)

    rib = there & (np.abs(aside) < 0.55) & (along > 0.1) & (along < 0.9)
    colours = np.where(rib[..., None], GREEN[5], colours)
    leaf = clear(wide, tall)
    leaf[there, :3], leaf[there, 3] = colours[there], 255
    laid = np.asarray(outlined(Image.fromarray(leaf), LINE))
    out[laid[..., 3] > 0] = laid[laid[..., 3] > 0]


# [middle, how large, turned, the side that is lit] of each leaf, and the foot its stalk comes from, the
# farther ones first; the lamp hangs to the right of them
TARO = (((8, 8), 5, 0.6, 1, 15), ((27, 9), 5, -0.6, 1, 19), ((17, 6), 5.6, 0.1, 1, 17), ((5, 18), 3.8, 0.8, 0, 14), ((31, 19), 4, -0.8, 1, 20))


def taro(wide=38, tall=29):
    """Broad leaves on long stalks, a drop running off one; the water stands round their feet."""
    frames = []
    for beat in range(4):
        out = clear(wide, tall)
        for number, (middle, half, tilt, lit, foot) in enumerate(TARO):
            blow = SWAY[(beat + number) % 4]
            x, y = middle[0] + blow, middle[1]
            for part in np.linspace(0, 1, 40):
                column, row = foot + (x - foot) * part ** 1.7, tall - 1 + (y - tall + 1) * part
                out[int(row), int(column)] = (*GREEN[2 + (part > 0.5)], 255)
                out[int(row), int(column) + 1] = (*GREEN[1], 255)

            heart(out, (x, y), half, tilt, lit)

        frames.append(Image.fromarray(out))

    return frames


STRANDS = ((4, 16, 0), (9, 22, 1), (15, 13, 2), (20, 19, 3))


def creeper(wide=26, tall=24):
    """It hangs over the eave in four strands with small leaves in pairs, the sun on the outer ones."""
    frames = []
    for beat in range(4):
        out = clear(wide, tall)
        for number, (x, length, seed) in enumerate(STRANDS):
            blow = (0, 1.2, 2.2, 1.0)[(beat + number) % 4]
            for row in range(length):
                column = int(round(x + np.sin(row * 0.32 + seed * 2) * 1.2 + blow * (row / tall) ** 1.5))
                out[row, np.clip(column, 0, wide - 1)] = (*GREEN[1], 255)
                if row % 4 == (seed + 1) % 4 and row > 1:
                    leaflet(out, column, row, -1 if (row // 4 + seed) % 2 else 1, number < 2)

        frames.append(Image.fromarray(out))

    return frames


def leaflet(out, x, y, side, sunny):
    tones = WARM[[1, 2, 3]] if sunny and side < 0 else GREEN[[2, 3, 4]]
    for across, down, tone in ((1, 0, 1), (2, 0, 2), (1, 1, 0), (2, 1, 1), (3, 1, 1), (3, 2, 0)):
        column = x + across * side
        if 0 <= column < out.shape[1] and y + down < out.shape[0]:
            out[y + down, column] = (*tones[tone], 255)


def shaded_stones(spots, size, seed, wet=None):
    """Blocks in the shade, whole and few: a pale top, a dark side, their outline. `wet`: the row the
    water stands on: it laps at both sides of each, whose foot has gone dark under it."""
    wide, tall = size
    out = clear(wide, tall)
    y, x = np.mgrid[0:tall, 0:wide]
    for number, (left, top, right, foot, lean) in enumerate(spots):
        head = top + np.round((x - left) * lean)
        there = (x >= left) & (x < right) & (y >= head) & (y < foot) & ((x - left) + (y - head) >= 2) & ((right - 1 - x) + (y - head) >= 1 + number % 3)
        tone = 4.2 - (x - left) / (right - left) * 1.9 - (y - head) / (foot - top) * 0.8 + noise((wide, tall), (5, 4), seed + number) * 0.5
        tone = np.where(y < head + 2, 6.2 - (x - left) / (right - left) * 1.4, tone)
        tone = np.where((np.abs(x - left - (right - left) * 0.55 - (y - top) * 0.3) < 0.6) & (y > head + 1) & (number % 2 == 0), 1, tone)
        one = clear(wide, tall)
        one[there, :3], one[there, 3] = COLD[np.clip(tone.round(), 0, 7).astype(int)][there], 255
        laid = np.asarray(outlined(Image.fromarray(one), LINE))
        out[laid[..., 3] > 0] = laid[laid[..., 3] > 0]

    if wet is not None:
        solid = out[..., 3] > 0
        laps = (y == wet) & (x > 3) & ~solid & (np.roll(solid, 2, 1) | np.roll(solid, -2, 1))
        out[laps] = (*COLD[7], 255)
        under = solid & (y > wet)
        step = np.abs(out[..., None, :3].astype(int) - COLD[None, None]).sum(-1).argmin(-1)
        out[under, :3] = COLD[np.clip(step - 1, 0, 3)][under]

    return Image.fromarray(out)


def drift(wide=17):
    """Leaves the wind has laid against a step, highest where they lean on it: half of a heap."""
    heap = Image.open(BACKDROPS / 'dress/pass-leaves-0.png').convert('RGBA')

    return heap.crop((0, 0, wide, heap.height - 2))
