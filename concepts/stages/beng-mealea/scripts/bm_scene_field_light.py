"""The noon of the Rubble Field: beams that come down through the leaves and lean right as they fall, what
they strike painted in the sun and all else in the shade."""
import numpy as np
from PIL import Image

from bm_fx_shafts import rays_across
from bm_fx_tools import faded, lit
from bm_inks import SHADE
from bm_kit_matter import noise, ramp

LEAN = 0.42
# (where a beam's middle meets the screen's top, how wide it is at the screen's foot), in the zone's columns
BEAMS = {'ramp': (38, 62), 'door': (246, 74), 'court': (563, 80), 'library': (742, 84), 'pit': (934, 78), 'late': (1022, 66)}
# the two that light the great things of the zone are its strongest
PEAK = {'court': 0.62, 'late': 0.6}
SUNLIGHT = ramp('#c9a63c', '#ecd97f', '#fbe678', '#fdf2b2')
TALL = 206


def beam(name):
    """Light on black: strong at the leaves, still there where it lands."""
    _, wide = BEAMS[name]
    width = round(wide + LEAN * TALL)
    down, column = np.mgrid[0:TALL, 0:width]
    half = wide / 2 * (0.55 + 0.45 * down / TALL)
    share = (column - wide / 2 - LEAN * down) / (2 * half) + 0.5
    cover = rays_across(share, 5, 17 + len(name), (0.07, 0.2)) * faded(TALL, 0.24, 0.3)[:, None]

    return lit(cover * 1.2, SUNLIGHT, PEAK.get(name, 0.5), seam=3)


def struck(size, left, top, name, rough=0.42):
    """Which pixels of a picture laid at (left, top) of the zone a beam falls on, its edge broken by leaves."""
    width, tall = size
    at, wide = BEAMS[name]
    y, x = np.mgrid[0:tall, 0:width]
    row = y + top
    half = wide / 2 * (0.55 + 0.45 * np.clip(row, 0, TALL) / TALL)
    away = np.abs(x + left - at - LEAN * row) / half
    leaves = noise((max(width, 16), max(tall, 16)), (11, 8), len(name))[:tall, :width] + 0.6 * noise(
        (max(width, 16), max(tall, 16)), (5, 4), len(name) + 1)[:tall, :width]

    return away + leaves * rough < 0.95


def sunlit(image, *masks, shade=0.8):
    """What the beams strike a step lighter and warmer, all else a step into the zone's cool shade."""
    pixels = np.asarray(image.convert('RGBA')).astype(float)
    hit = np.logical_or.reduce(masks)[..., None]
    rgb = pixels[..., :3]
    sun = rgb * np.array([1.08, 1.04, 0.9]) + np.array([10, 8, 0]) * (rgb.mean(-1, keepdims=True) > 60)
    dim = rgb * shade + np.array(SHADE['field'], float) * (1 - shade) * 0.9
    pixels[..., :3] = np.where(hit, sun, dim)

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


FX = {f'field-beam-{name}': lambda name=name: beam(name) for name in BEAMS}
