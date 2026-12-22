"""The zones' walls as their tile kits lay them (`pd_kit_<zone>.py`), stone by stone: what a ride's
shaft shares with the ground it leaves and the ground it reaches. Each is (field, tones, ramp, the
odd stones: whose, their tones, their ramp). Run it to see that they still are the kits' own:

    ~/flux3-env/bin/python pd_rides_fields.py
"""
import numpy as np
from PIL import Image

import pd_kit_cave as cave
import pd_kit_court as court
import pd_kit_cut as cut
import pd_kit_terrace as brick
from pd_art import BACKDROPS
from pd_kit_atlas import SCREEN
from pd_kit_blocks import pitted
from pd_kit_masonry import courses
from pd_kit_matter import calmed, cells, shaded
from pd_kit_strewn import apart


def cave_rock():
    field = cells((SCREEN, 128), (19, 13), 12, sizes=0.45, warp=2.2)
    tones = calmed(shaded(field, cave.FILL))

    return field, tones, cave.ROCK, (apart(field, 0.22, 3), tones, cave.WARM)


def cut_stone():
    field = cells((SCREEN, 128), (13, 10), 3, sizes=0.36, warp=1.8)
    tones = calmed(shaded(field, cut.FILL))

    return field, tones, cut.STONE, (apart(field, 0.13, 8), tones - 0.45, cut.OCHRE)


def terrace_brick():
    field = courses((SCREEN, 128), brick.TALLS, (10, 15), 14, start=8)
    tones = calmed(shaded(field, brick.FILL))

    return field, tones, brick.BRICK, (apart(field, 0.22, 5), tones, brick.PALE)


def court_block():
    field = courses((SCREEN, 96), court.TALLS, (17, 29), 33, start=8, worn=0.8)
    tones = calmed(pitted(shaded(field, court.FILL), dict(count=630), 7))

    return field, tones, court.LATERITE, (apart(field, 0.25, 5), tones, court.WARM)


KITS = {'cave': cave_rock, 'cut': cut_stone, 'terrace': terrace_brick, 'court': court_block}


def likeness(name):
    """The share of a kit's own fill these stones draw to the pixel."""
    field, tones, colours, (odd, odd_tones, odd_colours) = KITS[name]()
    picture = colours[np.clip(tones.round().astype(int), 0, len(colours) - 1)]
    mine = odd[field['stone']]
    picture[mine] = odd_colours[np.clip(odd_tones.round().astype(int), 0, len(odd_colours) - 1)][mine]
    fill = np.asarray(Image.open(BACKDROPS / f'fill-pd-{name}.png').convert('RGB'))

    return (np.abs(picture - fill).sum(-1) < 6).mean() if fill.shape == picture.shape else 0


if __name__ == '__main__':
    for kit in KITS:
        print(kit, f'{likeness(kit):.0%}')
