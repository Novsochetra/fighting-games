"""Marks drawn by hand on Koh Ker's walls: drain arches, niches, moss stains, cracks, lichen
streaks, roots, a burrow and a crowbar left in a joint. A frame's stone is passed in
(`kk_under.stone` reads it from the wall's kit).
"""
import numpy as np
from PIL import Image, ImageDraw

from kk_ramps import RAMPS, rgb

LEAF = [rgb(colour) for colour in RAMPS['leaf']]
TIMBER = [rgb(colour) for colour in RAMPS['timber']]
EARTH_ROOTS = [rgb(colour) for colour in RAMPS['earth']] + [rgb(RAMPS['timber'][4])]


def drain(kerb, wide=22, tall=28):
    # a drain arch through the wall: pale voussoirs, cool dark inside, a trickle and its green stain
    out = Image.new('RGBA', (wide, tall + 18))
    draw = ImageDraw.Draw(out)

    draw.pieslice((0, 0, wide - 1, wide - 1), 180, 360, fill=(*[int(channel) for channel in kerb], 255))
    draw.rectangle((0, wide // 2, wide - 1, tall - 1), fill=(*[int(channel) for channel in kerb], 255))

    draw.pieslice((3, 3, wide - 4, wide - 4), 180, 360, fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.rectangle((3, wide // 2, wide - 4, tall - 1), fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.rectangle((3, tall - 6, wide - 4, tall - 1), fill=(*rgb(RAMPS['teal'][2]), 255))

    for x in range(1, wide, 5):
        draw.point((x, wide // 2 + 2), fill=(*rgb(RAMPS['bleached'][1]), 255))

    draw.rectangle((0, tall, wide - 1, tall + 1), fill=(*[int(channel * 0.8) for channel in kerb], 255))

    rng = np.random.default_rng(7)
    for y in range(tall + 2, tall + 18):
        reach = max(1, 6 - (y - tall) // 3)
        for x in range(wide // 2 - reach, wide // 2 + reach):
            if rng.random() < 0.7:
                draw.point((x, y), fill=(*LEAF[int(rng.integers(1, 4))], 255))

    draw.line((wide // 2, tall - 4, wide // 2, tall + 17), fill=(*rgb(RAMPS['slate'][4]), 255))

    return out


def moss(seed, wide=18, tall=26):
    # a stain of moss running down from a joint, widest at its top
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for y in range(tall):
        reach = (wide / 2) * (1 - y / tall) ** 0.7
        for x in range(wide):
            if abs(x - wide / 2 + rng.normal(0, 1)) < reach and rng.random() < 0.8 - 0.4 * y / tall:
                draw.point((x, y), fill=(*LEAF[int(rng.integers(0, 3))], 255))

    return out


def crack(seed, tall=40):
    # a crack wandering down a wall, dark with a lit right lip
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (12, tall))
    draw = ImageDraw.Draw(out)
    x = 5
    for y in range(tall):
        x = int(np.clip(x + rng.integers(-1, 2), 1, 9))
        draw.point((x, y), fill=(*rgb(RAMPS['teal'][1]), 255))
        if y % 3:
            draw.point((x + 1, y), fill=(*rgb(RAMPS['bleached'][3]), 200))

    return out


def niche(lip, wide=14, tall=18):
    # a small square niche in a wall face, cool dark inside, its sill lit
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 0, wide - 1, tall - 1), fill=(*[int(channel * 0.85) for channel in lip], 255))
    draw.rectangle((2, 2, wide - 3, tall - 3), fill=(*rgb(RAMPS['teal'][1]), 255))
    draw.rectangle((2, tall - 5, wide - 3, tall - 3), fill=(*rgb(RAMPS['teal'][2]), 255))
    draw.line((0, tall - 1, wide - 1, tall - 1), fill=(*[int(channel) for channel in lip], 255))

    return out


def crowbar():
    # a crowbar left in a joint, its bent claw up
    out = Image.new('RGBA', (14, 12))
    draw = ImageDraw.Draw(out)
    draw.line((1, 11, 11, 2), fill=(*rgb(RAMPS['teal'][1]), 255))
    draw.line((2, 11, 12, 2), fill=(*rgb('#6c7c84'), 255))
    draw.line((12, 2, 13, 0), fill=(*rgb('#a4b4b8'), 255))
    draw.point((11, 1), fill=(*rgb(RAMPS['teal'][1]), 255))

    return out


def streak(ramp, seed, wide=10, tall=30, shades=(0, 1)):
    # a stain run down a wall from a joint
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for y in range(tall):
        reach = (wide / 2) * (1 - y / tall) ** 0.6
        for x in range(wide):
            if abs(x - wide / 2 + rng.normal(0, 0.8)) < reach and rng.random() < 0.75 - 0.5 * y / tall:
                draw.point((x, y), fill=(*rgb(RAMPS[ramp][shades[int(rng.integers(0, len(shades)))]]), 150))

    return out


def roots(seed, wide=26, tall=40, colours=TIMBER):
    # roots let down a wall face: a few strands that wander and fork, lit on their left
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for start in rng.integers(3, wide - 3, 5):
        x, length = int(start), int(rng.integers(tall // 2, tall))
        for y in range(length):
            x = int(np.clip(x + rng.choice((-1, 0, 0, 0, 1)), 1, wide - 2))
            draw.point((x, y), fill=(*colours[3 if y < length * 0.6 else 2], 255))
            draw.point((x + 1, y), fill=(*colours[1], 255))
            if rng.random() < 0.08:
                for step in range(int(rng.integers(3, 7))):
                    draw.point((x - 1 - step, y + step), fill=(*colours[2], 255))

    return out


def burrow():
    out = Image.new('RGBA', (13, 9))
    draw = ImageDraw.Draw(out)
    draw.ellipse((0, 0, 12, 8), fill=(*rgb(RAMPS['earth'][0]), 255))
    draw.ellipse((2, 1, 10, 6), fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.arc((0, 0, 12, 8), 20, 160, fill=(*rgb(RAMPS['earth'][4]), 255))

    return out
