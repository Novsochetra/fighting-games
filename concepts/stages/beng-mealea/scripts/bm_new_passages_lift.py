"""The way up out of the Passages (`ride/hoist-way.png`), out of ChatGPT's three pictures of the fallen temple cut
open (`lift-1` to `lift-3`), one over the other: the buried hall, the crushed storeys and the roots under the court."""
import numpy as np
from PIL import Image

from bm_new_faces import as_wide
from bm_new_sheet import picture, saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
STOREY, TOP = 216, 36
# the open shaft on each picture, and its columns once the picture is as wide as the ride goes across: the wall on
# its right once more on the left of it, and the other way round
SHAFT = (130, 254)
ACROSS = [(284, 384), (0, 384), (0, 130), (118, 124)]
BESIDE = 100
# the shaft's far wall ends on a beam, over the hole in the vault he goes up through: its painted columns and rows,
# and what is left of its light so far back
BEAM, BEAM_SHADE = ((4, 128), (172, 198)), np.array([0.42, 0.46, 0.56])
# the raiders' lamps in the rounds of light painted on the walls: (picture, storey, column, the row under it)
LAMPS = [('bowl', 1, 83, 174), ('block', 2, 322, 120), ('block', 3, 331, 131)]


def storey(index):
    whole = picture(f'lift-{index}')

    return np.concatenate([whole[:, slice(*columns)] for columns in ACROSS], axis=1)


def laid(way, part, x, y):
    spot = way[y : y + part.shape[0], x : x + part.shape[1]]
    shown = part[..., 3] > 0
    spot[shown] = part[shown][:, :3]


def lamps(way):
    for name, index, column, foot in LAMPS:
        lamp = np.asarray(Image.open(f'{ART}/dress/pass-lamp-{name}.png').convert('RGBA')).astype(int)
        rows, columns = lamp.shape[:2]
        laid(way, lamp, BESIDE + column - columns // 2, TOP + (3 - index) * STOREY + foot + 1 - rows)


def beam(way):
    columns, rows = BEAM
    part = picture('lift-1')[slice(*rows), slice(*columns)]
    left, right = (BESIDE + column for column in SHAFT)
    way[-len(part) :, left:right] = as_wide(part, right - left) * BEAM_SHADE


def main():
    first = storey(1)
    way = np.concatenate([first[:TOP], storey(3), storey(2), first])
    beam(way)
    lamps(way)
    saved(np.concatenate([way, np.full((*way.shape[:2], 1), 255)], axis=2), f'{ART}/ride/hoist-way.png')


if __name__ == '__main__':
    main()
