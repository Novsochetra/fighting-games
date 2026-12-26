"""The near water before the feet of the columns: the finished screen's own dark water and its gold glints, and
the road upside down in it, a little further along the ripple in each of its four frames."""
import numpy as np
from PIL import Image
from scipy import ndimage

from bm_new_far import OPEN
from bm_new_sheet import picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
TOP, LINE = 195, 199
FRAMES = 4
DEEP = 11
RIPPLE = [0, 1, 1, 0, -1, -1, 0]


def shine(rows):
    # only what the sun lays on the water: warm and lighter than its row
    return (rows[..., 0] > rows[..., 2] + 55) & (rows[..., 0] > 140)


def tone(rows):
    gold = np.repeat(shine(rows)[..., None], 3, axis=2)
    middle = np.ma.median(np.ma.masked_array(rows, gold), axis=1).filled(np.nan)
    known = ~np.isnan(middle[:, 0])
    at = np.arange(len(rows))
    middle = np.stack([np.interp(at, at[known], middle[known, i]) for i in range(3)], axis=1)

    return ndimage.uniform_filter1d(middle, 5, axis=0)


def under(road, width):
    # dark before the stones, clear where the moat is open
    stones = (road[LINE - 12 : LINE, :width, 3] > 0).any(axis=0)

    return ndimage.uniform_filter1d(ndimage.binary_closing(stones, iterations=9).astype(float), 21)


def frame(road, width, index):
    screen = picture('causeway-c')[LINE:]
    dark, clear = tone(screen[:, 100:285]), tone(screen[:, slice(*OPEN)])
    share = under(road, width)[:, None]
    gold = np.where(shine(screen)[..., None], screen, -1)

    water = np.zeros((216 - TOP, width, 4), int)
    for i in range(216 - LINE):
        # the open water too goes dark towards him
        light = (1 - share) * max(0, 1 - i / DEEP)
        row = dark[i] * (1 - light) + clear[i] * light
        source = np.roll(road[LINE - 1 - i], RIPPLE[(i + index) % 7], axis=0)[:width]
        solid = source[:, 3] > 0
        depth = 0.4 - 0.016 * i
        row[solid] = row[solid] * (1 - depth) + source[solid, :3] * depth

        sun = np.roll(np.tile(gold[i], (width // 384 + 1, 1))[:width], RIPPLE[(i + 2 * index) % 7], axis=0)
        row[sun[:, 0] >= 0] = sun[sun[:, 0] >= 0]
        water[LINE - TOP + i, :, :3] = row
        water[LINE - TOP + i, :, 3] = 255

    return water


def main():
    # both pictures start at the same spot of the zone
    road = np.asarray(Image.open(f'{GAME}/dress/moat-road.png').convert('RGBA')).astype(int)
    for index in range(FRAMES):
        path = f'{GAME}/fx/moat-near-{index}.png'
        saved(frame(road, Image.open(path).width, index), path)


if __name__ == '__main__':
    main()
