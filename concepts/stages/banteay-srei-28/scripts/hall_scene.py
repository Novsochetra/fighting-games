"""Lays the drowned hall's pictures out for the game, as their design in Pixelize shows them (scene 11): the back wall, the
ceiling with its hole in one long picture, the old pillars behind the way, and the things that stand along it. It draws
nothing: it runs the two cutters into a folder of the cache and takes from there what the zone uses. The water that falls
out of the drain is the painted water, let down its own columns.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_scene.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, CACHE, save

HERE = Path(__file__).resolve().parent
MADE = CACHE / 'hall'
SCREEN, ZONE, VIEW = 216, 1212, 448
# the design's first column lies this far into the zone
LEAD = 8
# the fall into the hall shows this much before its first column: there the ceiling goes on
BEFORE = 208
# rows of the back wall that stand over the top of the screen, and of the ceiling
OVER, CEILING_OVER = 14, 16
# the middle of the old well the raiders' lift goes up, and where the ceiling round it begins
WELL, WELL_CEILING = 1116, 962
# how fast the back wall goes by (banteay-srei-dawn-scene-hall.js)
BACK_PACE = 0.82
# left edge and top row
BEHIND = [('pillar', 1016, -46)]
OVERHEAD = [
    ('root-curtain', 470, 8), ('root-small', 790, 14), ('ceiling', -459, -16), ('ceiling-hole', -75, -16),
    ('ceiling-hole', 693, -16),
    ('ceiling', 309, -16), ('bats-asleep', 372, 24),
]
DRESS = [
    'bridge-long', 'bridge-short', 'pillar-broken', 'machine', 'pump', 'heap', 'tripod', 'candles', 'mushrooms', 'mushrooms-small',
    'fern-small', 'leaves-wide', 'leaves-small', 'raft',
]
# the stones that stand out under the old tank, off the ceiling's own torn edge: its columns, and their first row
UNDER = (120, 40, 360)
# the middle of the painted hole in the ceiling
HOLE_MIDDLE = 195
MOUTH_WATER_FROM, MOUTH_STEPS, STILL_ROWS = 46, 4, 3


def made(name):
    return Image.open(MADE / f'hall-{name}.png').convert('RGBA')


def long_picture(places, before=0, wide=ZONE, rows=SCREEN):
    wide += before
    long = Image.new('RGBA', (wide, rows))
    for name, left, top in places:
        piece, x = made(name), before + left + LEAD
        seen = piece.crop((max(0, -x), max(0, -top), min(piece.width, wide - x), min(piece.height, rows - top)))
        long.alpha_composite(seen, (max(0, x), max(0, top)))

    return long


def ceiling(wide=ZONE):
    """with the rows of it that stand over the screen; round the well it goes on from the first hole's own far side"""
    over = [(name, left, top + CEILING_OVER) for name, left, top in OVERHEAD]
    whole = long_picture(over, BEFORE, wide, SCREEN + CEILING_OVER)
    hole = made('ceiling-hole')
    at = BEFORE + WELL - HOLE_MIDDLE
    first = BEFORE + WELL_CEILING
    whole.paste((0, 0, 0, 0), (first, 0, whole.width, whole.height))
    for left in (at, at + hole.width):
        piece = made('ceiling') if left > at else hole
        if left >= whole.width:
            continue

        whole.alpha_composite(piece.crop((max(0, first - left), 0, min(piece.width, whole.width - left), piece.height)), (max(left, first), 0))

    return whole


def over_the_hall(first, last):
    """the rows over the screen, as the last screen of the hall would show them: its ceiling and, through the holes, its back wall"""
    out = Image.new('RGBA', (last - first, CEILING_OVER))
    camera = ZONE - 384
    left = round(camera * BACK_PACE) + first - camera
    back = made('back')
    wall = back.crop((left, 0, min(left + out.width, back.width), OVER))
    out.alpha_composite(wall, (0, CEILING_OVER - OVER))
    out.alpha_composite(ceiling(last).crop((BEFORE + first, 0, BEFORE + last, CEILING_OVER)))

    return out


def falling(mouth):
    """its water comes down a quarter of its own height in each picture, under the lip it runs over"""
    pixels = np.asarray(mouth)
    red, green, blue, solid = (pixels[..., i].astype(int) for i in range(4))
    water = (solid > 0) & (blue > red + 12) & (green > red + 12)
    water[:MOUTH_WATER_FROM] = False

    for step in range(MOUTH_STEPS):
        out = pixels.copy()
        for x in range(mouth.width):
            rows = np.flatnonzero(water[:, x])[STILL_ROWS:]
            if len(rows) > MOUTH_STEPS:
                # the torn foot of each thread stays under the pool's face, so a row may come round from it
                out[rows, x] = np.roll(pixels[rows, x], round(step * len(rows) / MOUTH_STEPS), 0)
        yield Image.fromarray(out)


if __name__ == '__main__':
    MADE.mkdir(parents=True, exist_ok=True)
    for cutter in ('hall_far', 'hall_pieces'):
        subprocess.run([sys.executable, HERE / f'{cutter}.py', MADE], check=True, capture_output=True)

    back = made('back').crop((0, OVER, made('back').width, OVER + SCREEN))
    save(back.crop((0, 0, VIEW, SCREEN)), 'hall-plate.png')
    save(back, 'hall-back.png')
    save(long_picture(BEHIND), 'hall-pillars.png')
    whole = ceiling()
    save(whole.crop((0, CEILING_OVER, whole.width, whole.height)), 'hall-ceiling.png')
    for name in DRESS:
        save(made(name), f'dress/hall-{name}.png')
    left, top, right = UNDER
    save(made('ceiling').crop((left, top, right, made('ceiling').height)), 'dress/hall-under.png')
    for step, picture in enumerate(falling(made('mouth'))):
        save(picture, f'dress/hall-mouth-{step}.png')
    print(4, 'layers and', len(DRESS) + 2, 'pieces, in', BACKDROPS)
