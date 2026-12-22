"""What keeps the Gallery's two sides unlike (sp_layers_east_gallery.py lays them): the raiders dug in on the left, and
the right is the old wall alone, its facing burst by the fig's root, with a pole they drove into it to hang a lantern on.
And two things in its middle: the leaf stone's niche is as deep as a niche, and the root under it grows out of a crack.
"""
import numpy as np

from sp_layers_east import Strip, numbers, picture
from sp_ride_walls import rooted
from sp_zone_dig_draw import log
from sp_zone_dig_masonry import Bond, Masonry

# the brick behind the facing, from the shade under its broken lip to what the lantern reaches
CORE = ['#12191d', '#1a1c1e', '#251f1e', '#342723', '#443129', '#583d30', '#6c4c39', '#805c43']
LIP = (18, 24, 28)
# the niche's inside in the wall's picture (left, right, top, foot), its back from the shade under its head to its sill
NICHE, BACK = (178, 206, 78, 104), [(24, 34, 40), (30, 43, 48), (38, 52, 56), (50, 64, 64)]
CHEEK, SIDE = [(26, 26, 28), (40, 34, 32)], [(110, 82, 60), (84, 64, 52)]


def burst(width, height, seed):
    """Where the facing has come off: whole bricks at a time, the core set in under a dark lip, the course under it lit."""
    core = Masonry(Bond(5, (7, 13), CORE, [(0, 0.66), (0.5, 0.56), (1, 0.34)], 0.8, 0.12, seed), (height, width))
    core.worn(0.14)
    core.kept((height * 0.52, width * 0.5), (height * 0.46, width * 0.44))
    out = core.picture()
    solid = out[..., 3] > 0
    under = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    right_of = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    for down in range(3):
        rows = np.pad(under, ((down, 0), (0, 0)))[:height] & solid
        out[rows, :3] = out[rows, :3] * (0.35 + 0.22 * down) + np.array(LIP) * (0.5 - 0.16 * down)

    out[right_of, :3] = LIP
    # what is under it catches the light on its broken edge
    foot = np.pad(solid, ((1, 0), (0, 0)))[:-1] & ~solid
    out[foot] = (150, 112, 80, 255)

    return picture(out)


def deepened_niche(image):
    """Its inside was one flat dark square: a back that lightens to its sill, a cheek in shade and one the day reaches."""
    values = numbers(image)
    left, right, top, foot = NICHE
    view = values[top:foot, left:right]
    bare = view[..., :3].max(axis=2) < 62
    rows, columns = np.mgrid[:foot - top, :right - left]

    steps = np.clip((rows * len(BACK)) // (foot - top - 2), 0, len(BACK) - 1)
    back = np.array(BACK, float)[steps]
    back[columns < 3] = CHEEK[0]
    back[columns == 3] = CHEEK[1]
    back[columns >= right - left - 3] = SIDE[0]
    back[columns == right - left - 4] = SIDE[1]
    back[rows < 2] = CHEEK[0]
    view[bare, :3] = back[bare]

    return picture(values)


def crept_out(size, root, over=20):
    """One root of the wall's own (`rooted`), thin where it comes out of a crack in it and whole `over` rows lower."""
    strip = Strip(*size)
    rooted(strip.image, [root], 0.62)
    values = numbers(strip.image)
    _, _, top, _ = root
    for i in range(over):
        columns = np.flatnonzero(values[top + i, :, 3])
        middle = (columns[0] + columns[-1]) / 2 + 3 * np.sin(i / 4)
        half = 1 + (columns[-1] - columns[0]) / 2 * (i / over) ** 0.8
        gone = columns[np.abs(columns - middle) > half]
        values[top + i, gone] = 0
        values[top + i, gone[np.abs(gone - middle) < half + 2]] = (*LIP, 255)

    return picture(values)


def pole(long):
    """A pole driven into a joint of the wall and lashed, end on to nothing: the lantern hangs from its middle."""
    values, _ = log(long, 5, 3, np.random.default_rng(17))
    values[..., :3] *= np.array([1.02, 0.98, 0.94])
    for x in (6, 8, long - 9, long - 7):
        rows = np.flatnonzero(values[:, x, 3])
        values[rows, x, :3] = (150, 124, 84)
        values[rows[-1], x, :3] = LIP

    return picture(values)
