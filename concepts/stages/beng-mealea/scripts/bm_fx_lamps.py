"""The raiders' amber light: round halos, the pool a flame lays on the floor, the wash it lays on the
wall behind it. Three lamps, a candle and the camp fire, by night and by day; and `glow-halo.png`,
which breathes on every flame of the dress.

A halo is hollow: added onto a flame it would bleach the one warm thing in a blue hall, so it burns
round the flame and not on it. Its colours hold next to no blue, or cool slate would only turn grey.
"""
import numpy as np

from bm_fx_tools import lit_by, on_grid, round_cover
from bm_kit_matter import ramp

NOTHING = [[0, 0, 0]]
# what each step adds, from the rim in
AMBER = np.vstack([NOTHING, ramp('#1a0b01', '#2a1202', '#4a2206', '#6e380c', '#93500f', '#b46812')])
EMBER = np.vstack([NOTHING, ramp('#2a1402', '#45240a', '#6a3209', '#8f4408', '#b45c0c', '#cf7614')])
FLOOR = np.vstack([NOTHING, ramp('#2a1202', '#4f2404', '#7e3e05', '#ae5e08', '#d07c12')])
# what a flame's own spot gets, as a share of the way to the brightest step
SPOT = 0.45

# the halo's width, how far out its brightest ring lies, the pool's width, how strong
LIGHTS = {
    'candle': (26, 4.5, 30, 0.62),
    'lamp-small': (40, 6.5, 46, 0.78),
    'lamp': (60, 8, 74, 0.92),
    'lamp-large': (88, 10, 112, 1),
}


def hollow(width, height, ring, strong, power=1.55):
    """A round light whose brightest place is a ring `ring` pixels out."""
    x, y = on_grid(width, height)
    far = np.hypot(x, y * width / height)
    outer = np.clip((width / 2 - far) / (width / 2 - ring), 0, 1) ** power
    inner = SPOT + (1 - SPOT) * np.clip((far - 2.5) / (ring - 2.5), 0, 1) ** 1.3

    return strong * np.minimum(outer, inner)


def pool_rows(width):
    # a pool on a level floor is seen edge on: wide, and only a few rows deep
    return 2 * round(width * 0.055) + 5


def pool(width, colours, strong):
    """Whole and clear in its middle third, then quickly thinner."""
    x, y = on_grid(width, pool_rows(width))
    far = np.hypot(x / (width / 2), y / (pool_rows(width) / 2))

    return lit_by(strong * np.clip((1 - far) / 0.68, 0, 1) ** 1.25, colours)


def wash(width, height, colours, strong):
    """The light on a wall round a lamp: no heart, for the lamp stands before it."""
    return lit_by(strong * round_cover(width, height, share=0, power=1.05), colours)


def halo(width, ring, colours, strong):
    return lit_by(hollow(width, width, ring, strong), colours)


def pictures():
    out = {}
    for name, (across, ring, floor, strong) in LIGHTS.items():
        out[f'halo-{name}'] = halo(across, ring, AMBER, strong)
        out[f'pool-{name}'] = pool(floor, FLOOR, strong)

    out['wash-lamp'] = wash(76, 88, AMBER, 0.66)
    out['halo-fire'] = halo(80, 13, EMBER, 0.92)
    out['pool-fire'] = pool(108, EMBER, 0.8)
    out['wash-fire'] = wash(120, 104, EMBER, 0.55)
    # by day a fire lights little more than its own logs
    out['halo-fire-day'] = halo(52, 12, EMBER, 0.42)
    out['pool-fire-day'] = pool(72, EMBER, 0.45)

    return out


def glow_halo():
    return halo(48, 7, AMBER, 1)
