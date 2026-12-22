"""The gorge's shaded walls repainted as rock (`sp_zone_ravine_gorge.py`): the painting has them as flat teal
and mauve under short level strokes, which read as standing water at the game's scale. The cliff takes the
blocks, ledges and cracks of the painting's own sunlit one, in the shade's few tones; the scree under it runs
together into three.
"""
import numpy as np
from scipy import ndimage

FLAT_MAUVE = np.array([97, 82, 95], float)
# where the cliff stands in the painting, and how its foot runs down into the scree
CLIFF = (244, 70, 314, 124)
FOOT, SLOPE = 99, 0.34
# the corner of the sunlit cliff its form is taken from, and that form's steps from a crack to a ledge
FORM = (2, 92)
CUTS = (14, 40, 72, 93)
ROCK = np.array([(34, 40, 54), (50, 62, 76), (70, 80, 90), (98, 92, 98), (138, 124, 118)], float)
# the morning on what juts out of it, from the ledge's lip to the row under it
SUNLIT = np.array([(222, 156, 104), (160, 112, 92)], float)
SCREE = np.array([(38, 62, 74), (52, 78, 88), (74, 96, 100)], float)
LIGHT = np.array([0.3, 0.59, 0.11])


def shaded(values):
    red, green, blue = (values[..., i] for i in range(3))
    teal = (blue > red + 18) & (green > red + 8) & (blue < 150)
    mauve = np.abs(values[..., :3] - FLAT_MAUVE).max(axis=2) < 24
    mauve[:, :CLIFF[0]], mauve[:, CLIFF[2]:] = False, False
    wall = teal | mauve
    wall[:66] = False

    return ndimage.binary_closing(ndimage.binary_opening(wall, np.ones((2, 2))), np.ones((3, 3)))


def cliff(values, inside):
    left, top, right, bottom = CLIFF
    x, y = FORM
    form = values[y:y + bottom - top, x:x + right - left, :3] @ LIGHT
    form = ndimage.median_filter(form, size=2)
    steps = np.digitize(form, np.percentile(form, CUTS))
    # the sky's light still reaches its near end
    steps[:, :14] = np.minimum(steps[:, :14] + (steps[:, :14] == 2), 4)

    here = inside[top:bottom, left:right]
    values[top:bottom, left:right, :3][here] = ROCK[steps[here]]

    for row, tone in zip(ledges(steps, here), SUNLIT):
        values[top:bottom, left:right, :3][row] = tone


def ledges(steps, here):
    """the lips over its cracks and the row under each: runs of a few pixels, none of them over the next"""
    chance = np.random.default_rng(7)
    lip = here & (steps >= 2) & (np.roll(steps, 1, axis=0) < 2)
    labels, count = ndimage.label(lip, np.ones((3, 3)))
    long = np.bincount(labels.ravel(), minlength=count + 1) > 4
    long[0] = False
    lip &= long[labels]
    lip &= ~np.roll(lip, 2, axis=0) & ~np.roll(lip, 3, axis=0)
    under = np.roll(lip, 1, axis=0) & here & (steps >= 1) & (chance.random(lip.shape) < 0.62)

    return lip, under


def scree(values, inside):
    """its strokes run together into patches, each one of three tones"""
    light = values[..., :3].mean(axis=2)
    smooth = ndimage.median_filter(light, size=(3, 7))
    steps = np.digitize(smooth, np.percentile(smooth[inside], (38, 80)))
    values[inside, :3] = SCREE[steps[inside]]


def rocky(values):
    wall = shaded(values)
    rows, columns = np.indices(wall.shape)
    left, top, right, _ = CLIFF
    stands = (columns >= left) & (columns < right) & (rows >= top) & (rows < FOOT + (columns - left) * SLOPE)
    scree(values, wall & ~stands)
    cliff(values, wall & stands)
