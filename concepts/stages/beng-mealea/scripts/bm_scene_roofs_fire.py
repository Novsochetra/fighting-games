"""The raiders' cooking fire on the third roof, in the low sun: tall, orange and sooty, or it would be lost
against the evening."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_inks import BAMBOO, FLAME
from bm_kit_matter import ramp
from bm_scene_roofs_tones import lightness


def cooking():
    """The raiders' pot over a fire that shows by day: tall orange flames against its own soot."""
    pot = np.asarray(Image.open(home_of(BACKDROPS / 'dress/roof-pot-hot-0.png')).convert('RGBA'))[:23]
    found = []
    for beat in range(8):
        out = Image.new('RGBA', (44, 46))
        out.alpha_composite(hearth())
        flame = by_day(Image.open(home_of(BACKDROPS / f'fx/flame-fire-{beat}.png')).convert('RGBA'))
        out.alpha_composite(flame, (22 - flame.width // 2, 42 - flame.height))
        out.alpha_composite(Image.fromarray(pot.copy()), (5, 0))
        found.append(out)

    return found


def by_day(flame):
    """The night's flame two steps deeper: orange all through, pale only where it is born."""
    pixels = np.asarray(flame).copy()
    there = pixels[..., 3] > 0
    light = lightness(pixels)
    step = np.interp(light, (70, 130, 190, 236, 250), (0.6, 2, 2.9, 3.7, 4.6))
    step = np.minimum(step, 3.2 + np.clip(np.arange(flame.height)[:, None] - flame.height + 9, 0, 2))
    pixels[there, :3] = FLAME[np.clip(step.round(), 1, 5).astype(int)][there]

    return Image.fromarray(pixels)


def hearth():
    """Its two canes down to the ground, three sooty stones and what glows between them."""
    out = np.zeros((46, 44, 4), np.uint8)
    y, x = np.mgrid[0:46, 0:44]
    for side in (-1, 1):
        along = (x - 22) * side - 7.5 - (y - 20) * 0.5
        for reach, tone in ((2.2, 0), (1.2, 2), (0.5, 4)):
            out[(np.abs(along) < reach) & (y >= 18) & (y < 43), :] = (*BAMBOO[tone].astype(int), 255)

    for middle, tone in ((12, '#2c3138'), (32, '#262c35'), (22, '#3a2a26')):
        stone = np.hypot((x - middle) / 6, (y - 41) / 4) < 1
        out[stone & (y < 44)] = (*ramp(tone)[0].astype(int), 255)
        out[stone & (y == 38)] = (*ramp('#6d7478')[0].astype(int), 255)

    out[(y == 42) & (np.abs(x - 22) < 8)] = (*ramp('#e35a17')[0].astype(int), 255)
    out[(y >= 44) & (np.abs(x - 22) < 21 - (y - 44) * 3)] = (28, 52, 74, 110)

    return Image.fromarray(out)
