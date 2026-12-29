"""The three ways over in the Shrine Cave, each a picture of its own down to its feet: the flowstone
shelf over the low hall with its column and its lit back wall, the natural bridge over the terraces and
the rock arch over the glowing pool."""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded
from pb_layers_cave_kit import placed
from pb_layers_day_kit import LIGHT, mix, rgb
from pb_zone_shrine_ledges import LONG, SHORT, bow, chipped, column, crumbs, is_back, ledge, pale, slab


def lighter(values, share=0.2):
    """The wall under the shelf is lit by the pool: its deep teal comes up toward the mint air."""
    back = is_back(values)
    values[back, :3] = mix(values[back, :3].astype(float), rgb('#7fc2ae'), share).round().astype(np.uint8)

    return values


def torn_side(values, seed, first):
    """The back wall under the shelf ends on a torn edge, not on a ruled one."""
    chance = np.random.default_rng(seed)
    bite = 3
    for row in range(first, values.shape[0]):
        bite = int(np.clip(bite + chance.choice([-1, 0, 0, 1]), 1, 8))
        if row < 44:
            values[row, :bite] = 0

    return values


def shelf():
    source = pale()
    left = ledge((270, 322), 134, 67)
    # the painting's small ledge at the back gives way to the wall it stands before
    for i in range(26, left.shape[1]):
        strip = source[142:176, 270 + i]
        wall = strip[is_back(strip[None])[0] & (strip[:, :3].astype(int).sum(axis=1) < 330)]
        for row in range(21, left.shape[0]):
            if row > 38 or not is_back(left[row:row + 1, i:i + 1])[0, 0]:
                left[row, i] = wall[(row + i * 3) % len(wall)]

    whole = np.concatenate([left, ledge((333, 393), 103, 67)], axis=1)

    return folded(Image.fromarray(crumbs(torn_side(lighter(whole), 4, 9), 5), 'RGBA'), 40)


def under_arch(wide, tall, legs):
    """The legs' inner sides lie in shade."""
    out = np.asarray(placed(wide, legs, tall)).copy()
    for row in range(min(26, tall)):
        shown = out[row, :, 3] > 0
        light = out[row, :, :3].astype(float) @ LIGHT
        dim = shown & (light > 90)
        out[row, dim, :3] = mix(out[row, dim, :3].astype(float), rgb('#5b7f74'), 0.42 * (1 - row / 26)).round()

    return Image.fromarray(out, 'RGBA')


def bridge():
    """96 wide and 96 over the walk line, on one leg in the third basin and one on the last rim."""
    top = slab([SHORT, LONG], bow(96, 20, 9), 11)
    legs = under_arch(96, 84, [(column((22, 68, 62, 128)), 0, 8), (column((150, 56, 184, 132), True), 58, 8)])

    return folded(chipped(placed(96, [(legs, 0, 0), (top, 0, 0)], 84), 5), 32)


def arch():
    """80 wide and 48 over the walk line, a thick low arch from bank to bank."""
    top = slab([((333, 396), 103), ((270, 287), 134)], bow(80, 22, 9), 23)
    legs = under_arch(80, 58, [(column((22, 108, 58, 158)), -11, 8), (column((22, 108, 58, 158), True), 55, 8)])

    out = np.asarray(placed(80, [(legs, 0, 0), (top, 0, 0)], 58)).copy()
    # its right foot stands on the bank, a step over the pool's floor
    out[43:, 64:] = 0

    return folded(chipped(Image.fromarray(out, 'RGBA'), 9), 32)


if __name__ == '__main__':
    save(shelf(), 'decks/zsShelf112.png')
    save(bridge(), 'decks/zsBridge96.png')
    save(arch(), 'decks/zsArch80.png')
