"""The raiders' old cargo crates, three that are none like the other, from ../chatgpt/rework/cw-crates-b.png:
the roped one and the one broken open with a temple stone in it stand on the road to be smashed
(`np_small_breakables.py` lays them on its sheet), and what a blow leaves of the two is ../chatgpt/rework/cw-crates-wreck.png;
the one with straw under its lid holds food (`dress/ed-crate`).

    ~/flux3-env/bin/python np_crates.py
"""
import numpy as np

from np_art import MISSION, painting, pieces, save
from np_layers_temple_kit import image, pixels, ramped

PAINTING, WRECKED = (str(MISSION / f'chatgpt/rework/cw-crates-{name}.png') for name in ('b', 'wreck'))
# how many columns the whole painting gets: the painter's own pixels to one of the game's, and a size smaller
OWN, SMALL = 90, 84
# and the wrecks', each as wide as its crate was
BROKEN = 78
# old brown wood, browner than any stone it stands on, dry rope and straw, and the temples' sandstone, a tone for each light
WOOD = [(0, (47, 34, 24)), (48, (58, 42, 29)), (62, (72, 52, 34)), (78, (87, 64, 41)), (92, (103, 76, 48)),
        (108, (116, 86, 55)), (124, (130, 98, 63)), (140, (144, 110, 71)), (156, (158, 123, 82)), (176, (173, 138, 92)),
        (196, (186, 152, 103))]
STRAW = [(0, (92, 74, 52)), (110, (118, 98, 68)), (140, (146, 124, 86)), (165, (172, 149, 104)), (190, (190, 168, 121)), (205, (204, 184, 138))]
STONE = [(0, (74, 68, 58)), (100, (112, 101, 82)), (130, (142, 129, 103)), (160, (166, 151, 120)), (190, (186, 170, 133)), (210, (202, 186, 144))]
# where the temple stone lies in the open crate
IN_IT = (slice(8, None), slice(0, 14))
# left of this column of the roped one's wreck all that is pale is wood
ROPED = 7


def aged(crate, matter, mask):
    wood = pixels(ramped(crate, WOOD, ~mask))

    return image(np.where(mask[..., None], pixels(ramped(crate, matter, mask)), wood))


def crates(wide=OWN):
    """The roped one, the one with straw, the open one."""
    found = pieces(painting(PAINTING, width=wide, colours=36), gap=2, smallest=60)
    red, blue = ([pixels(one)[..., part].astype(int) for one in found] for part in (0, 2))
    pale = [(reds - blues > 100) & (reds > 200) for reds, blues in zip(red, blue)]
    stone = np.zeros(red[2].shape, bool)
    stone[IN_IT] = ((red[2] - blue[2] < 95) & (red[2] > 170))[IN_IT]

    return aged(found[0], STRAW, pale[0]), aged(found[1], STRAW, pale[1]), aged(found[2], STONE, stone)


def wrecks():
    """What is left of the roped one and of the open one."""
    roped, opened = pieces(painting(WRECKED, width=BROKEN, colours=36), gap=2, smallest=60)
    straw = pixels(roped)[..., 1] > 165
    straw[:, :ROPED] = False

    return aged(roped, STRAW, straw), ramped(opened, WOOD)


if __name__ == '__main__':
    print(save(crates(SMALL)[1], 'dress/ed-crate.png').name)
