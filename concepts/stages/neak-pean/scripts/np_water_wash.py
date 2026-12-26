"""What a jade lake throws up (the `jade` wash of src/data/lake-washes.js), two pixels to one of the world's:

    assets/sprites/fx/jadeSplash.png    whoever bursts out of it or goes in, out of w-ball's crowns
    assets/sprites/lake/np-fish.png     the leaping carp of np_small_fish.py over the crown he breaks

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_wash.py
"""
from PIL import Image

from np_art import BACKDROPS, graded, save
from np_gallop_horse import row
from np_small_fish import ARC, CELL, MIDDLE, WATER, broken_water, leaping
from np_spray import REWORK, cells, rows, strip, water
from np_water_ring import hushed

MIRROR = Image.Transpose.FLIP_LEFT_RIGHT
SPRITES = BACKDROPS.parents[1] / 'sprites'
# broken water in her lake's green, foam and no glare
BROKEN = (0.86, 0.96, 0.84), 200, 0.5, 0.7
# the leap, look by look: how much of its water stands, which way the carp goes, and how far his middle is
# before the crown's and over the line, in sheet pixels
LEAP = ((1, None, 0, 0), (1, 0, 1, 20), (3, 1, 0, 25), (2, 2, -7, 13))


def leap(size, way, ahead, high):
    """The painted carp over the water he broke, in the light of a jade lake's noon."""
    cell = hushed(broken_water(size), (0.8, 0.88, 0.84), 176, 0.5, 0.6)
    if way is None:
        return cell

    fish = leaping(ARC[way])
    fish = fish.crop(fish.getbbox())
    top = WATER - high - fish.height // 2
    behind = Image.new('RGBA', CELL)
    shown = fish.crop((0, 0, fish.width, min(fish.height, WATER - top)))
    behind.alpha_composite(shown, (MIDDLE[0] + ahead - fish.width // 2, top))
    behind.alpha_composite(cell)

    return graded(behind, (0.9, 0.96, 0.92))


def splash():
    """It breaks open, throws up a crown, spreads and sinks back; never a column, which strikes in her fight."""
    painted = water(REWORK / 'w-ball.png', width=288)
    leaning, upright, spread, sinking = cells(painted, rows([48, 412, 776, 1140], 320, (495, 688)), 1536)
    crown = cells(water(REWORK / 'w-spouts.png', width=288), [(964, 810, 1140, 940)], 1536)[0]
    looks = [crown, leaning, upright, spread, spread.transpose(MIRROR), sinking, sinking.transpose(MIRROR)]

    return strip(looks, (62, 40), (31, 38), [(look.width // 2, look.getbbox()[3]) for look in looks], grown=2)


def keep():
    save(hushed(splash(), *BROKEN), SPRITES / 'fx/jadeSplash.png')
    save(row([leap(*look) for look in LEAP]), SPRITES / 'lake/np-fish.png')


if __name__ == '__main__':
    keep()
