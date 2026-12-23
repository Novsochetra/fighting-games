"""The morning over the Naga Causeway: the clean blue with its thin far streaks and the haze under it
(`moat-sky`), and by themselves the painting's clouds (`moat-clouds`, 960 wide), each a heap of its own, wide
enough to go round and round on the wind without two alike on a screen."""
from functools import cache

import numpy as np
from PIL import Image

from bm_art import snapped, without_specks
from bm_glow import threshold
from bm_kit_matter import noise, ramp
from bm_light import hue_of
from bm_scene_causeway_temple import light_of, onto_ramp
from bm_scene_causeway_woods import crown

WIDE, TALL = 504, 216
# the painting's clouds end here, on its own far mist
CLOUDS = 121

BLUE = ramp('#6fb4c6', '#7fbfcb', '#93cbd0', '#a9d7d4', '#c0e1d6', '#d6ead6')
CLOUD = ramp('#8fbcbc', '#a4c8bd', '#bdd3bd', '#d6dcbd', '#ece3bd', '#fbeec4', '#fff7da')
HAZE = ramp('#cfe3ce', '#dde9cf', '#eaeecf', '#f5f1d0')


def stepped(share, colours, dashes=None):
    """A rising share onto a ramp, one tone let into the next only close to where they meet: dithered in
    the air, in level `dashes` (a seed) on water."""
    height, width = share.shape
    place = np.clip(share, 0, 0.999) * len(colours) - 0.5
    step = np.floor(place)
    grain = threshold(height, width) if dashes is None else noise((width, height), (13, 1.2), dashes) * 0.5 + 0.5
    over = np.clip((place - step - 0.5) * 3 + 0.5, 0, 1) > grain

    return colours[np.clip(step + over, 0, len(colours) - 1).astype(int)]


@cache
def painting():
    rgb = np.asarray(snapped('sky-moat', width=WIDE, keyed=False).convert('RGB'))[:TALL].astype(float)
    light = light_of(rgb)
    hue, _ = hue_of(rgb)
    row = np.arange(TALL)[:, None]
    open_sky = (hue > 128) & (hue < 230) & (light > 186)

    return light, ~open_sky & (row < CLOUDS)


def streaks(out):
    """Thin high cloud in short level dashes, more of it toward the haze."""
    row = np.arange(TALL)[:, None]
    long = noise((WIDE, TALL), (26, 2.6), 61) + noise((WIDE, TALL), (74, 13), 62) * 0.9
    on = (long > 1.0 - row / 300) & (row > 48) & (row < 114)
    # one tone lighter than the air they lie in, and no more
    lighter = np.vstack([out[14:], out[-14:]])
    out[on] = lighter[on]


def sky():
    """From the deep blue overhead down to the cream of the haze in one run of tones."""
    row = np.arange(TALL)[:, None] / TALL
    air = np.clip(row * 1.45, 0, 1) ** 0.94 + noise((WIDE, TALL), (60, 9), 4) * 0.035
    out = stepped(air, np.concatenate([BLUE, HAZE[1:]]))
    streaks(out)

    return Image.fromarray(out.astype(np.uint8)).convert('RGBA')


# each cloud of the painting, [left, top, right, bottom], and where it stands on the strip: its left edge, and
# how far down it is moved
HEAPS = (((96, 0, 256, 118), 60, 0), ((24, 56, 98, 118), 292, 2), ((276, 8, 372, 118), 372, 5), ((372, 56, 470, 118), 540, 0),
         ((24, 56, 98, 118), 690, 16), ((276, 8, 372, 118), 790, 34))
STRIP, BASE = 960, 119
# small heads that swell out of a heap's upright side, (x, row, radius)
SWELLING = ((374, 103, 8), (368, 112, 6), (384, 96, 7), (381, 109, 9), (797, 107, 8), (792, 114, 5), (805, 112, 8))


def clouds():
    """Each heap thinned out in dashes along its foot and its sides, as far clouds are."""
    light, cloudy = painting()
    out = Image.new('RGBA', (STRIP, TALL))
    pixels = np.zeros((TALL, WIDE, 4), np.uint8)
    pixels[..., :3], pixels[..., 3] = onto_ramp(light, CLOUD, 142, 246), np.where(cloudy, 255, 0)
    pixels[~cloudy] = 0
    for i, ((left, top, right, foot), at, down) in enumerate(HEAPS):
        # one moved down loses its foot, never its head
        tall, wide = min(foot, BASE - down) - top, right - left
        piece = pixels[top:top + tall, left:right].copy()
        y, x = np.mgrid[0:tall, 0:wide]
        out_there = np.minimum(np.minimum(x, wide - 1 - x) / 13, (tall - 1 - y) / 16)
        grain = noise((wide, tall), (17, 2.4), 70 + i) * 0.5 + 0.5
        piece[(out_there < grain) & (out_there < 1)] = 0
        out.alpha_composite(without_specks(Image.fromarray(piece), 30), (at, top + down))

    pixels = np.asarray(out).copy()
    swell(pixels)

    return Image.fromarray(pixels)


def swell(pixels):
    ragged = noise((STRIP, TALL), (5, 4), 81) * 0.7
    for x, row, radius in SWELLING:
        turned = crown((STRIP, TALL), x, row, radius, ragged)
        on = ~np.isnan(turned)
        steps = np.clip(3.2 + (turned[on] + 0.9) / 1.8 * 3.2, 0, 6).round().astype(int)
        pixels[on, :3], pixels[on, 3] = CLOUD[steps], 255
