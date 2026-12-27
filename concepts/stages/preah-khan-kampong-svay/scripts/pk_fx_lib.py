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


def cover(alpha, steps=8):
    """Alpha 0 to 1 in a few flat steps, dithered between them, so a soft edge is still pixels."""
    index = np.floor(np.clip(alpha, 0, 1) * steps + dither(alpha.shape)).astype(int)

    return np.clip(index, 0, steps) * 255 // steps


def picture(rgb, alpha):
    return Image.fromarray(np.dstack([rgb, alpha]).astype(np.uint8), 'RGBA')


def save(image, name, folder=FX):
    folder.mkdir(parents=True, exist_ok=True)
    image.save(folder / f'{name}.png', optimize=True)
