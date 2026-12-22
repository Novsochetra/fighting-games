"""The Yeak's whole sheet: `~/flux3-env/bin/python pd_yeak.py`. Writes assets/sprites/enemies/yeak.png,
a row a strip in the order of STRIPS, right-facing, the flood's line on row FEET[1] of every cell and
a little of him under it for the causeway to hide; the two strips of him across the flood stand on that row. `PD_LOOK=<folder>` also writes a contact
sheet to look at."""
import os
from pathlib import Path

import numpy as np
from PIL import Image

from pd_art import GAME, sheet
from pd_yeak_poses import WADES, Pose
from pd_yeak_stone import cooled, gilded, in_gold
from pd_zone_court_guards import returned

CELL = (264, 184)
FEET = (124, 124)
STONE_TICKS = 11
UNDER = 16


def walk(index, dx=0, dy=0):
    return Pose('walk', index).by(dx, dy)


def slam(index, dx=0, dy=0):
    return Pose('slam', index).by(dx, dy)


def sweep(index, dx=0, dy=0):
    return Pose('sweep', index).by(dx, dy)


def throw(index, dx=0, dy=0):
    return Pose('throw', index).by(dx, dy)


def end(index, dx=0, dy=0):
    return Pose('end', index).by(dx, dy)


GUARD = slam(0)
DIP = slam(0, dy=3)
LIFT = [slam(1, dy=10), slam(1, dy=2), slam(1).lean(-3).by(dy=-1)]
SWING = slam(2, dx=2, dy=2)
CLUB_DOWN = [sweep(2, dx=3, dy=13), sweep(2, dx=3, dy=14)]
HAUL = [slam(2, dy=8), slam(2, dy=4)]
ROAR = [end(1, dy=5), end(1, dy=1).lean(-1), end(1).lean(-3).by(dy=-1), end(1).lean(-2)]
STANCE = [end(3), end(3).breathe(1)]
BOW = [end(3, dy=1).lean(3), end(2), end(2, dy=2)]

IDLE = [
    walk(0),
    walk(0).breathe(1),
    walk(0).breathe(1),
    walk(0).breathe(1).by(dy=1),
    walk(0, dy=1),
    walk(0, dy=1),
]
WALK = [walk(0), walk(0, dy=-2), walk(1, dy=2), walk(1), walk(2), walk(2, dy=-2), walk(3, dy=2), walk(3)]

STRIPS = {
    'idle': IDLE,
    'walk': WALK,
    'attack': [
        GUARD,
        sweep(1, dy=1),
        sweep(0).lean(-1),
        sweep(0, dx=-2).lean(-3),
        sweep(0, dx=-2).lean(-4),
        sweep(2),
        sweep(2, dx=3, dy=1),
        sweep(3, dx=2, dy=2),
        sweep(3, dx=1, dy=3),
        DIP,
    ],
    'hurt': [end(0, dx=-3).lean(-3), end(0, dx=-2), end(0), GUARD],
    'ko': [end(0), end(0), end(0), end(0), end(0), DIP, *BOW],
    'slam': [GUARD, DIP, *LIFT, SWING, *CLUB_DOWN, *HAUL],
    'charge': WALK[:1],
    'blockThrow': [
        DIP,
        throw(0, dy=2),
        throw(0, dy=12),
        throw(0, dy=11),
        throw(0),
        throw(1, dy=5),
        throw(1),
        throw(2, dy=2),
        throw(2).lean(-3),
        throw(3),
        throw(3, dx=1, dy=2),
        walk(0, dy=2),
    ],
    'floodStamp': [
        walk(0, dy=1),
        walk(1),
        walk(1, dy=-4),
        ROAR[0].by(dy=4),
        ROAR[0].by(dy=1),
        ROAR[1],
        walk(0, dy=1),
    ],
    # the club into the flood, his roar, and the club on the stones: his ultimate plays all of it
    'highWater': [
      DIP, *LIFT, SWING, sweep(2, dx=1, dy=24), sweep(2, dy=26), *ROAR, *CLUB_DOWN, *HAUL,
    ],
    'rise': [BOW[2], BOW[1], BOW[0], STANCE[0]],
    'yield': [end(0), end(0, dy=2), GUARD, STANCE[0], *BOW, BOW[1]],
}
# across the flood, as small as the stone twin beside the door: he climbs his pedestal in gold light, his
# soles on the cell's own feet row, and takes his stance there, where it runs off him
FAR_STANCE = Pose('far-end', 3)
CLIMB = [Pose('far-walk', 0), Pose('far-walk', 3), Pose('far-walk', 1), FAR_STANCE]
COOLED = (0.2, 0.45, 0.7, 0.9)


def cell(pose, legs=False):
    pixels = pose if isinstance(pose, np.ndarray) else pose.pixels
    left, top = Pose.MIDDLE - FEET[0], Pose.SOLE - FEET[1] - (0 if legs else WADES)
    cut = Image.fromarray(pixels).crop((left, top, left + CELL[0], top + CELL[1]))
    if not legs:
        cut = cut.crop((0, 0, CELL[0], FEET[1] + UNDER))

    out = Image.new('RGBA', CELL)
    out.paste(cut, (0, 0))

    return out


def statue():
    """What he turns into, on a canvas as a pose's: its soles and its middle where his are."""
    out = np.zeros_like(FAR_STANCE.pixels)
    picture = np.asarray(returned())
    left = Pose.MIDDLE - picture.shape[1] // 2
    out[Pose.SOLE - picture.shape[0]:Pose.SOLE, left:left + picture.shape[1]] = picture

    return out


def crown_of(pixels):
    return int(np.argmax(pixels[..., 3].any(axis=1)))


def climbing():
    """In gold up to his stance on the pedestal, and out of it there from his crown down."""
    himself = FAR_STANCE.pixels
    span = (Pose.SOLE, crown_of(himself))

    return [in_gold(pose.pixels) for pose in CLIMB] + [cooled(himself, share, span) for share in COOLED] + [himself]


def turned_to_stone():
    """The gold climbs him, and he is stone."""
    pixels, stone = FAR_STANCE.pixels, statue()
    crown = min(crown_of(one) for one in (pixels, stone))
    shares = [i / (STONE_TICKS - 1) for i in range(STONE_TICKS)]

    return [gilded(pixels, stone, share, (Pose.SOLE, crown)) for share in shares] + [stone]


def cells():
    ashore = {'climb': climbing(), 'stone': turned_to_stone()}
    found = {name: [cell(pose) for pose in strip] for name, strip in STRIPS.items()}

    return found | {name: [cell(pose, legs=True) for pose in strip] for name, strip in ashore.items()}


def one_palette(picture):
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    colours, index = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    flat = np.zeros(solid.shape, np.uint8)
    flat[solid] = index.reshape(-1) + 1
    out = Image.fromarray(flat, 'P')
    out.putpalette([0, 0, 0, *colours.reshape(-1).tolist()])

    return out, len(colours)


def main():
    rows = cells()
    whole = Image.new('RGBA', (CELL[0] * max(map(len, rows.values())), CELL[1] * len(rows)))
    for y, strip in enumerate(rows.values()):
        for x, one in enumerate(strip):
            whole.paste(one, (x * CELL[0], y * CELL[1]))

    out, colours = one_palette(whole)
    out.save(GAME / 'sprites/enemies/yeak.png', transparency=0)
    print(', '.join(f'{name} {len(strip)}' for name, strip in rows.items()), f'| {colours} colours')

    if look := os.environ.get('PD_LOOK'):
        for name, strip in rows.items():
            sheet([one.crop((0, 0, CELL[0], CELL[1])) for one in strip], Path(look) / f'strip-{name}.png', 2, 6)


if __name__ == '__main__':
    main()
