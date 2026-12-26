"""Tools for Preah Khan's dust and light: the paintings on black, each pixel put on a ramp of our own
inks by its brightness, never scaled and never averaged.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
GAME = ROOT / 'apps/web/games/steel-and-dust-2'
FX = GAME / 'assets/backdrops/preah-khan/fx'
NATIVE = Path.home() / 'ComfyUI-Shared/output/preah-khan-pixel/native'
SHEETS = Path(__file__).resolve().parent.parent / 'sheets'
# the dither the paintings themselves use, as thresholds from 0 to 1
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + 0.5) / 16


def painted(name, box=None):
    image = Image.open(NATIVE / f'{name}.png').convert('RGB')

    return np.asarray(image.crop(box) if box else image).astype(np.float32)


def light_of(rgb):
    return rgb @ np.array([0.299, 0.587, 0.114], np.float32) / 255


def inks(*codes):
    return np.array([tuple(bytes.fromhex(code)) for code in codes], np.uint8)


def dither(shape, shift=(0, 0)):
    rows = (np.arange(shape[0]) + shift[0]) % 4
    columns = (np.arange(shape[1]) + shift[1]) % 4

    return BAYER[rows][:, columns]


def on_ramp(level, ramp, soft=0.0):
    """`level` 0 to 1 as an ink of the ramp; `soft` lets the steps between inks dither into each other."""
    steps = np.clip(level, 0, 1) * (len(ramp) - 1)
    index = np.floor(steps + 0.5 + soft * (dither(level.shape) - 0.5)).astype(int)

    return ramp[np.clip(index, 0, len(ramp) - 1)]


def cover(alpha, steps=8):
    """Alpha 0 to 1 in a few flat steps, dithered between them, so a soft edge is still pixels."""
    index = np.floor(np.clip(alpha, 0, 1) * steps + dither(alpha.shape)).astype(int)

    return np.clip(index, 0, steps) * 255 // steps


def picture(rgb, alpha):
    return Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA')


def least_seam(cost):
    """The cheapest way down through `cost`, one column a row, moving at most one column a step."""
    total = cost.copy()
    for y in range(1, len(cost)):
        before = np.pad(total[y - 1], 1, constant_values=np.inf)
        total[y] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])

    path = [int(total[-1].argmin())]
    for y in range(len(cost) - 2, -1, -1):
        left = max(0, path[-1] - 1)
        path.append(left + int(total[y][left:path[-1] + 2].argmin()))

    return path[::-1]


def beside(left, right, overlap):
    """Two pictures of one height joined along the seam where they differ least, not on a straight line."""
    a, b = left[:, -overlap:], right[:, :overlap]
    seam = least_seam(((a - b) ** 2).reshape(*a.shape[:2], -1).sum(2))
    middle = np.where(np.arange(overlap)[None, :, None] < np.array(seam)[:, None, None], a, b)

    return np.concatenate([left[:, :-overlap], middle, right[:, overlap:]], 1)


def below(top, bottom, overlap):
    return beside(top.transpose(1, 0, 2), bottom.transpose(1, 0, 2), overlap).transpose(1, 0, 2)


def ringed_round(strip, overlap):
    """A strip whose right end runs on into its left: its two ends are laid over each other."""
    joined = beside(strip, strip, overlap)
    half = (strip.shape[1] - overlap) // 2

    return joined[:, half:half + strip.shape[1] - overlap]


def save(image, name, folder=FX):
    folder.mkdir(parents=True, exist_ok=True)
    image.save(folder / f'{name}.png', optimize=True)
