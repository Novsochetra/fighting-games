"""Hollows in the Shrine Cave's painted rock: a torn arch whose back wall is seen, lit from the left,
with the cave's own dripstone along its brow and still water on its floor."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_layers_day_kit import mix, rgb

BACK_SHADE = '#2c575a'
BROW_SHADE = '#1f4145'
DEEP_WATER = '#2c7a7a'
PALE_WATER = '#8fdccb'
GLINT = '#f0fbe6'
CREAM = '#f3e3b4'


def sheet_of(name):
    return np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))


def teeth(size, seed, most):
    """Rows each column of a brow hangs down: short points, a long one now and then."""
    chance = np.random.default_rng(seed)
    out = np.zeros(size, int)
    at = 0
    while at < size:
        wide, tall = int(chance.integers(3, 8)), int(chance.integers(2, most))
        for i in range(min(wide, size - at)):
            out[at + i] = round(tall * (1 - abs(i - wide / 2 + 0.5) / (wide / 2)))

        at += wide + int(chance.integers(0, 3))

    return out


def crown_rows(profile, wide, seed):
    """The brow's row by column, along drawn corners (share across, share down from the floor), torn in
    short upright chips."""
    chance = np.random.default_rng(seed)
    across, up = zip(*profile)
    line = np.interp(np.linspace(0, 1, wide), across, up)
    torn = np.zeros(wide, int)
    at = 0
    while at < wide:
        run = int(chance.integers(2, 6))
        torn[at:at + run] = chance.integers(-2, 3)
        at += run

    return line, torn


# a low vault that leans: its crown is left of its middle and its right side comes down in two steps
VAULT = [(0, 0), (0.03, 0.34), (0.1, 0.66), (0.22, 0.9), (0.38, 1), (0.55, 0.95), (0.7, 0.86), (0.76, 0.7), (0.9, 0.58), (0.97, 0.3), (1, 0)]


def hollow(out, box, seed=1, water=None, texture=52, down=None, profile=VAULT, hang=0.5):
    """Opens `box` (left, crown row, right, floor row) in a painting (rows by columns by 4). Its back is
    the cave's wall from column `texture`, with that picture's row `down` at the crown."""
    left, crown, right, floor = box
    wide, tall = right - left, floor - crown
    line, torn = crown_rows(profile, wide, seed)
    tops = np.round(floor - line * tall + torn).astype(int)
    wall = sheet_of('pb-shrine-back').astype(float)
    down = crown + 40 if down is None else down

    for i, top in enumerate(tops):
        for row in range(max(top, 0), min(floor, out.shape[0])):
            colour = wall[(row - crown + down) % wall.shape[0], (texture + i) % wall.shape[1], :3]
            shade = np.clip(1 - (row - top) / 26, 0, 1) * 0.7 + 0.28 * (i / wide) ** 2
            colour = mix(colour, rgb(BACK_SHADE), min(0.9, round(shade * 6) / 6))
            out[row, left + i] = (*colour.round().astype(np.uint8), 255)

        rim(out, left + i, top, i / wide)

    dripstone(out, left, tops, (floor, hang, seed))
    if water:
        pool(out, (left, tops, water), min(floor, out.shape[0]), seed)


def rim(out, column, top, across):
    # the stone's own edge over the hole catches the light on its right cheek, which faces it
    for row, share in ((top - 1, 0.6), (top - 2, 0.3)):
        if 0 <= row < out.shape[0] and out[row, column, 3]:
            ink = rgb(CREAM) if across > 0.6 else rgb(BROW_SHADE)
            out[row, column, :3] = mix(out[row, column, :3].astype(float), ink, share).round().astype(np.uint8)


def dripstone(out, left, tops, spec):
    floor, hang, seed = spec
    fringe = sheet_of('fringe-pb-shrine')
    for i, top in enumerate(tops):
        most = int((floor - top) * hang)
        strip = fringe[:, (seed * 61 + i) % fringe.shape[1]]
        for depth in range(min(most, len(strip))):
            row = top + depth
            if strip[depth, 3] > 200 and 0 <= row < out.shape[0]:
                out[row, left + i] = strip[depth]


def pool(out, place, foot, seed):
    """Still water: its line, its body over the wall it lies before, and a few level dashes of light."""
    left, tops, line = place
    chance = np.random.default_rng(seed + 50)
    wet = [i for i, top in enumerate(tops) if top < line]
    for i in wet:
        for row in range(line, foot):
            seen = out[row, left + i, :3].astype(float)
            out[row, left + i, :3] = mix(seen, rgb(DEEP_WATER), min(0.92, 0.66 + (row - line) // 4 * 0.06)).round().astype(np.uint8)

        out[line, left + i, :3] = rgb(PALE_WATER)

    for _ in range(len(wet) // 6):
        start, long = int(chance.integers(wet[0], wet[-1] - 4)), int(chance.integers(3, 9))
        row = line + int(chance.choice([0, 2, 3, 5, 8]))
        ink = rgb(GLINT) if row == line else rgb(PALE_WATER)
        for i in range(start, min(start + long, wet[-1])):
            if row < foot:
                out[row, left + i, :3] = mix(out[row, left + i, :3].astype(float), ink, 0.6 if row > line else 1)
