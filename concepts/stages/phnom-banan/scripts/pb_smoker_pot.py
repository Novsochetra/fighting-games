"""The thrown pot: the painted one out of his fist, turned over itself in eight steps, every pixel by the user's Pixelize.
The game draws it as an effect strip, assets/sprites/fx/smokePot.png.

    ~/flux3-env/bin/python -B pb_smoker_pot.py [--look <folder>]
"""
import sys
from pathlib import Path

from PIL import Image

from pb_art import GAME
from pb_raider_poses import part, pose, turned
from pb_raider_sheet import drawn_small
from pb_smoker import HERB, MOVE

CELL, STEPS = 40, 8
STANDING = 4
# the pot with its herbs, without the cords he holds it by, and its middle
POT = [(1712, 345), (1727, 336), (1733, 345), (1745, 345), (1757, 328), (1764, 342), (1776, 347), (1795, 338), (1800, 350),
       (1800, 440), (1700, 440), (1700, 352)]
MIDDLE = (1755, 390)


def tumbling():
    pot = part(MOVE.figure(STANDING), POT)
    to = MOVE.hips[STANDING], MOVE.ground - 122

    return {step: pose(MOVE, STANDING, turned(pot, step * 360 / STEPS, MIDDLE, to)) for step in range(STEPS)}


def main():
    small, _ = drawn_small('smoke-pot', tumbling(), HERB)
    strip = Image.new('RGBA', (CELL * STEPS, CELL))
    for step, pot in small.items():
        strip.alpha_composite(pot.picture, (step * CELL + CELL // 2 - pot.before, CELL // 2 + 20 - pot.over))

    folder = Path(sys.argv[sys.argv.index('--look') + 1]) if '--look' in sys.argv else GAME / 'sprites/fx'
    strip.save(folder / 'smokePot.png', optimize=True)


if __name__ == '__main__':
    main()
