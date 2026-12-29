"""Lengths of the painted old bamboo laid over a picture along lines given. The bamboo comes out of Pixelize first
(pb_bamboo_sheet.py), takes the light of its scene, one colour to one, and is then laid on whole pixels."""
import shutil

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, CACHE
from pb_bamboo_parts import crossed_rope, post_run
from pb_bamboo_sheet import on_pixels
from pb_bridge_tones import LIGHT, worn

COLD, SUNNY = np.array([32, 38, 40]), np.array([58, 44, 30])


def mine(colours):
    """old bamboo under the ground: cold, dark, its light drawn in"""
    grey = colours @ LIGHT

    return (colours * 0.3 + grey[:, None] * np.array([1.02, 0.96, 0.86]) * 0.7) * 0.6 + COLD * 0.4


def sunned(colours):
    return worn(colours) * 0.66 + SUNNY * 0.36


def toned(values, tone):
    out = values.astype(float)
    solid = values[..., 3] > 0
    out[solid, :3] = tone(out[solid, :3])

    return out.clip(0, 255).round().astype(np.uint8)


class Poles:
    """one picture and the painted poles that go over it"""

    def __init__(self, name, tone, kept=None):
        """`kept` says which of the first picture's colours lie before the pole and stay"""
        self.path, self.tone = BACKDROPS / f'{name}.png', tone
        first = CACHE / f'drawn-{name}.png'
        first.parent.mkdir(parents=True, exist_ok=True)
        if not first.exists():
            shutil.copy(self.path, first)
        self.before = np.asarray(Image.open(first).convert('RGBA'))
        self.over = np.zeros_like(self.before)
        self.free = self.before[..., 3] > 0
        if kept:
            self.free &= ~kept(self.before[..., :3].astype(float))

    def spot(self, x, y, pixel):
        inside = 0 <= y < self.over.shape[0] and 0 <= x < self.over.shape[1]
        if inside and self.free[y, x] and pixel[3]:
            self.over[y, x] = pixel

    def pole(self, start, end, thick, turned=False):
        """a pole whose upper left edge runs from one spot to the other"""
        (x0, y0), (x1, y1) = start, end
        long = max(abs(x1 - x0), abs(y1 - y0))
        grain = toned(on_pixels(post_run(thick, long + 1, turned)), self.tone)
        upright = abs(y1 - y0) >= abs(x1 - x0)
        for step in range(long + 1):
            x, y = round(x0 + (x1 - x0) * step / long), round(y0 + (y1 - y0) * step / long)
            for side in range(thick):
                self.spot(x + side if upright else x, y if upright else y + side, grain[step, side])

    def rope(self, x, y, wide, tall):
        knot = on_pixels(crossed_rope().resize((wide * 10, tall * 10), Image.LANCZOS))
        for row, line in enumerate(toned(knot, self.tone)):
            for column, pixel in enumerate(line):
                self.spot(x + column, y + row, pixel)

    def picture(self):
        solid = self.over[..., 3] > 0

        return Image.fromarray(np.where(solid[..., None], self.over, self.before))
