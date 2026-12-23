"""The sun, zone by zone, always from the upper left: its shafts, long and short, soft at both ends
and made of rays; and the pool each lays on the floor. The leaf dapple is in bm_fx_dapple.py.

The lean is the clock's: low in the morning, nearly upright at noon, long and low before evening. The
moat's is faint, in three broad bands, and only for a dark wall of trees or the gloom of the gate house:
a pale sky swallows it and turns it to mint.
"""
import numpy as np

from bm_fx_tools import faded, lit, round_cover
from bm_inks import LEAF, NEW_TIMBER, SKY, STONE, SUN

# how far a shaft goes right for each row it falls, how wide it is at its foot, how bright; how many rays
# it has, how wide each is (shares of it), and how many rows it takes to come in; how bright its pool is
SHAFTS = dict(
    moat=dict(lean=0.95, wide=66, peak=0.16, rays=3, broad=(0.2, 0.3), comes=44, floor=0.3),
    field=dict(lean=0.3, wide=58, peak=0.46, rays=7),
    roof=dict(lean=1.25, wide=62, peak=0.34, rays=4),
    **{'pass': dict(lean=0.5, wide=64, peak=0.5, rays=4)},
)
LONG, SHORT = 176, 92
LIGHT = dict(
    moat=np.array([(248, 206, 122), (250, 222, 158), (250, 240, 198)], float),
    field=np.vstack([LEAF['field'][3:5], STONE['field'][5:8]]),
    roof=np.vstack([NEW_TIMBER[3:5], [SUN['roof']]]),
    **{'pass': np.vstack([STONE['pass'][3:7], SKY['pass'][4:5]])},
)


def rays_across(share, count, seed, broad=(0.05, 0.16)):
    """The brightness across a shaft, 0 to 1 from its left side to its right: a few rays of their own
    width over a soft body, so it is light through a gap and not a slab of glass."""
    random = np.random.default_rng(seed)
    body = 0.5 * np.clip(np.sin(np.clip(share, 0, 1) * np.pi), 0, 1) ** 1.2
    middles = (np.arange(count) + random.uniform(0.25, 0.75, count)) / count
    for middle, wide, bright in zip(middles, random.uniform(*broad, count), random.uniform(0.25, 0.6, count)):
        body = np.maximum(body, body * 0.6 + bright * np.clip(1 - np.abs(share - middle) / wide, 0, 1) ** 0.8)

    return body * (share > 0) * (share < 1)


def shaft(zone, tall, seed):
    """Falls to the right, a little wider at its foot, gone before either end."""
    look = SHAFTS[zone]
    width = round(look['wide'] + look['lean'] * tall)
    down, column = np.mgrid[0:tall, 0:width]
    half = look['wide'] / 2 * (0.62 + 0.38 * down / tall)
    middle = look['wide'] / 2 + look['lean'] * down
    share = (column - middle) / (2 * half) + 0.5
    comes = min(0.5, look['comes'] / tall) if 'comes' in look else 0.2
    cover = rays_across(share, look['rays'], seed, look.get('broad', (0.05, 0.16))) * faded(tall, comes, 0.42)[:, None]

    return lit(cover * 1.15, LIGHT[zone], look['peak'])


def pool(zone, width):
    """Where a shaft ends: on the floor, seen edge on, longer on the side it falls toward."""
    tall = 2 * round(width * 0.06) + 5
    cover = round_cover(width, tall, core=0.5, share=0.35, power=1.05)
    along = np.linspace(-1, 1, width)[None]

    return lit(cover * (1 + 0.2 * along), LIGHT[zone], SHAFTS[zone].get('floor', SHAFTS[zone]['peak']) * 1.05)


def pictures():
    out = {}
    for seed, zone in enumerate(SHAFTS):
        out[f'shaft-{zone}'] = shaft(zone, LONG, seed + 3)
        out[f'shaft-{zone}-short'] = shaft(zone, SHORT, seed + 13)
        out[f'pool-{zone}'] = pool(zone, 92)
        out[f'pool-{zone}-small'] = pool(zone, 58)

    return out
