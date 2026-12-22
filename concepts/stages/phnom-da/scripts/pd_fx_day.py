"""Daylight, to be added onto the picture (`lighter`): it always comes from the upper LEFT and
falls down to the right.

    shaft-gold-a, -b, -c        240 x 132, 176 x 104, 300 x 96: gold through torn cloud, soft ends
    sun-fan                     320 x 190: rays out of the upper left corner
    halo-sun                    132 across
"""
import numpy as np

from pd_fx_lamps import round_light
from pd_fx_tools import glow, wavy

GOLD = (255, 198, 106)
SUN = (255, 226, 160)


def strands(across, seed, rough=0.45):
    """The unevenness across a beam, as its crack or cloud lets it through: 0..1 at each place."""
    line = 1 - rough + rough * np.clip(0.5 + wavy((1, 256), 30, 1, seed)[0] * 0.9, 0, 1)

    return np.interp(np.clip(across, 0, 1) * 255, np.arange(256), line)


def beam(shape, seed, lean, widths, soft=0.24):
    """Light between two leaning lines: `lean` columns a row, `widths` at its top and its foot."""
    ys, xs = np.mgrid[0 : shape[0], 0 : shape[1]]
    down = ys / (shape[0] - 1)
    wide = widths[0] + (widths[1] - widths[0]) * down
    left = lean[0] + lean[1] * ys - wide * 0.18 * down
    across = (xs - left) / wide
    edge = np.clip(np.minimum(across, 1 - across) / soft, 0, 1)

    return edge * edge * (3 - 2 * edge) * strands(across, seed), down


def gold(shape, seed, lean, widths):
    share, down = beam(shape, seed, lean, widths, soft=0.34)
    ends = np.clip(down / 0.16, 0, 1) * np.clip((1 - down) / 0.62, 0, 1) ** 1.1

    return glow(share * ends, GOLD, 0.44)


def sun_fan(width=320, height=190, apex=(-14, -10)):
    ys, xs = np.mgrid[0:height, 0:width]
    dx, dy = xs - apex[0], ys - apex[1]
    angle = np.degrees(np.arctan2(dy, dx))
    share = np.zeros((height, width))
    rays = [(9, 2.4, 0.55), (16, 4.4, 0.95), (24, 2.2, 0.6), (31, 5.2, 1.0), (41, 2.6, 0.7), (49, 4.2, 0.85), (58, 2.0, 0.5), (66, 3.2, 0.55)]
    for middle, spread, strength in rays:
        near = np.clip(1 - np.abs(angle - middle) / spread, 0, 1)
        share = np.maximum(share, strength * near * near * (3 - 2 * near))

    haze = 0.16 * np.clip(1 - np.abs(angle - 37) / 44, 0, 1)
    far = np.hypot(dx, dy) / width
    fade = np.clip(1.04 - far, 0, 1) ** 1.35 * np.clip(far * 7, 0, 1)

    return glow(np.clip(share + haze, 0, 1) * fade, GOLD, 0.62)


def build():
    return {
        'shaft-gold-a': gold((132, 240), 51, (4, 1.3), (22, 58)),
        'shaft-gold-b': gold((104, 176), 52, (4, 1.3), (12, 30)),
        'shaft-gold-c': gold((96, 300), 53, (2, 2.3), (34, 82)),
        'sun-fan': sun_fan(),
        'halo-sun': glow(round_light(132, 2.4, 0.2), SUN, 0.6, levels=12),
    }
