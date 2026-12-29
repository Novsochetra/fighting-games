"""The fires' flames, drawn in code in the painting `fx-flame`'s own colours, as its four frames are
nearly one: a sheet a size, eight frames across, its rows the flame straight, half leant, leant to the
left before the bats, blown low, and flaring up once.

    ~/flux3-env/bin/python pb_stream_fire.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save

FRAMES = 8
TAU = 2 * np.pi
CORE = (252, 240, 190)
LIGHT = (250, 190, 70)
AMBER = (240, 138, 26)
OUTER = (212, 78, 12)
TIP = (150, 50, 14)
BLUE = (74, 122, 146)
DEEP_BLUE = (44, 82, 104)

# a tongue: its foot off the middle, its height and half width as shares, and its own beat
BOWL = {
    'cell': (56, 56), 'tall': 33, 'half': 9.6,
    'tongues': [(-0.7, 0.6, 0.52, 2.1), (0.72, 0.68, 0.5, 4.0), (0, 1, 0.84, 0.0)],
}
TORCH = {'cell': (36, 36), 'tall': 17, 'half': 4.4, 'tongues': [(-0.5, 0.56, 0.6, 2.6), (0.5, 0.5, 0.6, 4.4), (0, 1, 1, 0.3)]}
LANTERN = {'cell': (12, 12), 'tall': 6, 'half': 2.0, 'tongues': [(0, 1, 1, 0.3)]}

ROWS = ['straight', 'half', 'lean', 'low', 'flare']


def tongue(shape, plan, look, turn, layer):
    """The pixels one tongue covers; each hotter `layer` is the same tongue drawn smaller inside it."""
    foot, tall_share, half_share, beat = plan
    wide_share, high_share, raised, _ = layer
    wide, deep = shape['cell']
    full = shape['tall'] * tall_share * look['tall'] * (1 + 0.16 * np.sin(turn + beat))
    ys, xs = np.mgrid[0:deep, 0:wide]
    height = deep - 3 - ys - raised * shape['half'] * 0.36
    reach = np.clip(height / full, 0, 1)

    wave = (0.16 + 0.62 * reach) * np.sin(turn - reach * 4.2 + beat) + 0.16 * np.sin(2 * turn - reach * 7 + beat * 1.7)
    blown = look['lean'] * full * reach ** 1.3
    middle = foot * shape['half'] * (1 - 0.35 * reach) + wave * shape['half'] * reach * look['sway'] - blown

    share = np.clip(height / (full * high_share), -1, 1)
    body = np.where(share < 0.24, np.sqrt(np.clip(1 - ((share - 0.24) / 0.42) ** 2, 0, 1)), np.clip(1 - ((share - 0.24) / 0.76), 0, 1) ** 0.85)
    half = shape['half'] * half_share * wide_share * look['wide'] * body

    return (np.abs(xs - wide * look['root'] - middle) <= half) & (half >= 0.4) & (share < 1)


def painted(shape, look, turn):
    out = np.zeros((shape['cell'][1], shape['cell'][0], 4), np.uint8)
    for layer in look['layers']:
        for plan in shape['tongues']:
            out[tongue(shape, plan, look, turn, layer)] = (*layer[3], 255)

    return out


# how wide and how high a layer reaches in its tongue, how far it is raised off the foot, its colour
FIRE = [(1.0, 1.0, 0.0, TIP), (0.98, 0.86, 0.0, OUTER), (0.68, 0.64, 0.7, AMBER), (0.5, 0.48, 1.0, LIGHT), (0.34, 0.34, 1.5, CORE)]
BLUE_FIRE = [(1.0, 1.0, 0.0, DEEP_BLUE), (0.86, 0.86, 0.3, BLUE), (0.52, 0.7, 0.8, AMBER), (0.26, 0.4, 1.2, LIGHT)]


def look_of(row, frame):
    calm = {'tall': 1, 'lean': 0, 'sway': 1, 'wide': 1, 'root': 0.5, 'layers': FIRE}
    if row == 'half':
        return {**calm, 'tall': 0.92, 'lean': 0.46, 'root': 0.58}
    if row == 'lean':
        return {**calm, 'tall': 0.72, 'lean': 1.24, 'sway': 0.8, 'wide': 0.94, 'root': 0.68}
    if row == 'low':
        return {**calm, 'tall': 0.34, 'wide': 0.62, 'sway': 0.6, 'layers': BLUE_FIRE}
    if row == 'flare':
        rise = [0.42, 0.8, 1.2, 1.38, 1.32, 1.22, 1.12, 1.04][frame]
        return {**calm, 'tall': rise, 'wide': [0.8, 1.15, 1.25, 1.12, 1.05, 1, 1, 1][frame], 'sway': 1.2}

    return calm


def sparks(rng, shape, row, frame):
    """A few licks torn off the top, each climbing over its own part of the loop."""
    wide, deep = shape['cell']
    found = []
    count = {'straight': 3, 'half': 3, 'lean': 4, 'low': 0, 'flare': 6}[row] if shape['cell'][0] > 12 else 0
    for i in range(count):
        start, side = rng.uniform(0, 1), rng.uniform(-1, 1)
        age = (frame / FRAMES + start) % 1
        up = shape['tall'] * (0.62 + 0.62 * age)
        lean = {'half': 0.5, 'lean': 1.5}.get(row, 0)
        tall = 0.55 if row == 'lean' else 1
        x = wide * look_of(row, frame)['root'] + side * shape['half'] * (0.6 + age) - lean * up * (0.7 + 0.35 * age)
        y = deep - 3 - up * tall
        if age < 0.72:
            found.append((round(x), round(y), 2 if age < 0.3 and shape['tall'] > 20 else 1, AMBER if age < 0.4 else OUTER))

    return found


def cell(shape, row, frame):
    turn = frame / FRAMES * TAU
    out = painted(shape, look_of(row, frame), turn)
    rng = np.random.default_rng(ROWS.index(row) * 31 + shape['cell'][0])
    for x, y, size, colour in sparks(rng, shape, row, frame):
        if 0 <= x < out.shape[1] - size and 0 <= y < out.shape[0] - size:
            out[y:y + size, x:x + size] = (*colour, 255)

    return Image.fromarray(out)


def sheet_of(shape):
    wide, deep = shape['cell']
    out = Image.new('RGBA', (wide * FRAMES, deep * len(ROWS)))
    for line, row in enumerate(ROWS):
        for frame in range(FRAMES):
            out.alpha_composite(cell(shape, row, frame), (frame * wide, line * deep))

    return out


if __name__ == '__main__':
    for name, shape in {'bowl': BOWL, 'torch': TORCH, 'lantern': LANTERN}.items():
        path = f'{sys.argv[1]}/flame-{name}.png' if len(sys.argv) > 1 else f'fx/flame-{name}.png'
        print(save(sheet_of(shape), path))
