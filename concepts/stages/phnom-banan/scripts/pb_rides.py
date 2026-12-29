"""Draws every picture of Phnom Banan's two rides into `assets/backdrops/phnom-banan/ride/`.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_rides.py [hoist] [bats] [fall] [light]

What it draws is told in `notes/made-rides.md`. The rock takes a few minutes the first time and is kept
in the cache after that. After `hoist` run `pb_zone_towers.py`: it cuts the wall's head to the paving.
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded


def kept(name, pixels):
    """A picture saved with its own colours as its palette, the way the game's other pictures are."""
    picture = pixels if isinstance(pixels, Image.Image) else Image.fromarray(np.asarray(pixels, np.uint8))
    path = save(picture, name if '/' in name else f'ride/{name}.png')
    print(path.name, picture.size, len(np.unique(np.asarray(picture).reshape(-1, 4), axis=0)))


def hoist():
    from pb_rides_ends import foot, posts
    from pb_rides_fires import candles, torches, trickle
    from pb_rides_hoist import bundle, frames, line
    from pb_rides_hoist_dressing import asleep, dressed
    from pb_rides_hoist_wall import wall
    from pb_rides_matter import painted

    matter, marks = wall()
    picture, bats = dressed(painted(matter), marks)
    kept('pb-hoist-wall', picture)
    for frame in range(4):
        kept(f'pb-hoist-roost-{frame}', asleep(bats, marks['light'], frame)[800:])
    kept('pb-hoist-foot', foot(picture, marks['open']))
    kept('pb-hoist-posts', posts())
    for name, frames_ in (('torch', torches()), ('candles', candles()), ('trickle', trickle())):
        for number, frame in enumerate(frames_):
            kept(f'pb-{name}-{number}', frame)

    platforms = frames()
    for number, platform in enumerate(platforms):
        kept(f'pb-hoist-{number}', platform)
    kept('pb-hoist-rope', line())
    kept('fx/ride-weight.png', bundle())
    kept('fx/ride-rope.png', line())


def bats():
    from pb_rides_bats import bats as sheet, dark, far, great

    kept('fx/ride-bats.png', sheet())
    kept('fx/ride-bats-far.png', far())
    kept('fx/ride-bat-great.png', great())
    kept('fx/ride-dark.png', dark())


def fall():
    from pb_rides_brows import brow
    from pb_rides_cover import boards, stones
    from pb_rides_depth import hole, mouth
    from pb_rides_fall_dressing import dressed
    from pb_rides_fall_wall import wall
    from pb_rides_matter import painted

    kept('pb-fall-planks-gone', np.zeros((2, 2, 4)))
    kept('fx/ride-boards.png', boards())
    kept('fx/ride-stones.png', stones())

    matter, marks = wall()
    picture = dressed(painted(matter), marks)
    kept('pb-fall-wall', folded(Image.fromarray(picture), 120))
    kept('pb-fall-brow', brow())
    kept('pb-fall-hole', folded(Image.fromarray(hole(picture, marks['open'])), 28))
    kept('pb-fall-mouth', mouth(picture, marks['open']))


def light():
    from pb_rides_cover import slits
    from pb_rides_depth import glow, rings

    kept('fx/ride-slits.png', slits())
    kept('fx/ride-ring.png', rings())
    kept('fx/ride-cold.png', glow())


PARTS = {'hoist': hoist, 'bats': bats, 'fall': fall, 'light': light}

if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        PARTS[part]()
