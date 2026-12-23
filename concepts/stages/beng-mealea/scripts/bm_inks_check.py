"""Holds every ink to the mission's rules: five to eight steps, each lighter than the last, the shade
cooler than the light, no purple or pink, nothing near the hero's green, nothing near black, and no
two zones side by side in one colour.

    ~/flux3-env/bin/python bm_inks_check.py
"""
import sys

import numpy as np

import bm_inks
from bm_light import emerald, hue_of, purple
from bm_save import DARKEST

WARMEST = 55
# how far apart, on average, the body tones of two zones a player walks between must be
APART = 40


def every_ramp():
    for name, ramps in bm_inks.BY_ZONE.items():
        yield from ((f'{name} {zone}', colours) for zone, colours in ramps.items())

    for name, colours in {**bm_inks.SHARED, **bm_inks.SHINING, **bm_inks.WATERS}.items():
        yield name, colours

    for name, colours in bm_inks.SHARED.items():
        yield from ((f'{name} in {zone}', bm_inks.in_light(colours, zone)) for zone in bm_inks.ZONES)

    for name in ('OUTLINE', 'SHADE', 'HAZE', 'SUN'):
        yield from ((f'{name} {zone}', np.array([colour], float)) for zone, colour in getattr(bm_inks, name).items())


def from_warm(colour):
    hue, _ = hue_of(colour)

    return abs((hue - WARMEST + 180) % 360 - 180)


def pinkish(colours):
    # a pale red is pink though its hue is red: only a deep or an orange one passes
    hue, chroma = hue_of(colours)
    light = colours @ bm_inks.WEIGHTS

    return ((hue >= 345) | (hue < 10)) & (light > 130) & (chroma > 20)


def problems(name, colours):
    light = colours @ bm_inks.WEIGHTS
    is_ramp = len(colours) > 1
    # a shared ramp's darks take the shade of the zone they stand in, whatever that is
    is_own = is_ramp and ' in ' not in name
    found = [
        (is_ramp and not 5 <= len(colours) <= 8, f'{len(colours)} steps'),
        (is_ramp and np.diff(light).min(initial=99) < 6, 'two steps nearly as light'),
        (is_own and from_warm(colours[-1]) > from_warm(colours[0]) + 2, 'its shade is warmer than its light'),
        (purple(colours, 12).any() or pinkish(colours).any(), 'purple or pink'),
        (emerald(colours).any(), "near the hero's green"),
        (light.min() < DARKEST, 'near black'),
    ]

    return [f'{name}: {text}' for bad, text in found if bad]


def neighbours():
    for one, other in zip(bm_inks.ZONES, bm_inks.ZONES[1:]):
        away = np.sqrt(((bm_inks.STONE[one][1:7] - bm_inks.STONE[other][1:7]) ** 2).sum(-1)).mean()
        if away < APART:
            yield f'{one} and {other} stone: only {away:.0f} apart'


if __name__ == '__main__':
    ramps = list(every_ramp())
    wrong = [text for name, colours in ramps for text in problems(name, colours)] + list(neighbours())
    print('\n'.join(wrong) or f'{len(ramps)} ramps and colours pass')
    sys.exit(bool(wrong))
