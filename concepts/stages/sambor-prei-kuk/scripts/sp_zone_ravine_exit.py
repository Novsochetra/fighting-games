"""The way out of the Ravine, where its scene hands over to the fig ruin's behind one near thing (`cutAt`): the
strangler fig whose roots already lie over the rim there.

    dress/ra-exit-fig.png      its trunk and its curtain of roots, down onto the rim
    dress/ra-exit-crown-*.png  its leaves, out of the top of the screen, in four breaths of the wind
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_west_kit import image, rgba
from sp_zone_ravine_stones import ART

# the last row its leaves reach down to, and the columns between its outer roots
LEAVES, MASS = 104, (66, 143)
# the rows nothing is let through between its roots: from under its leaves to its feet
CURTAIN = (106, 172)
# where the scene changes behind it: nothing may show through these columns at all
CUT = (92, 112)
RED = [(132, 77, 71), (146, 80, 56), (182, 116, 92)]
# its tan bark in the grey-green of the roots that go on from it over the rim
BARK = {
    (217, 201, 165): (214, 206, 168), (198, 182, 149): (190, 186, 152), (173, 155, 127): (162, 160, 134),
    (149, 132, 112): (138, 138, 120), (126, 117, 101): (114, 120, 108), (109, 108, 91): (98, 106, 98),
    (97, 97, 82): (84, 95, 92),
}
DEEP = np.array([(32, 42, 46), (38, 50, 54), (46, 60, 64)], float)


def recoloured(values):
    """no red in its leaves nor between its roots: each such pixel takes the colour beside it"""
    solid = values[..., 3] == 255
    red = np.zeros(solid.shape, bool)
    for colour in RED:
        red |= (values[..., :3] == colour).all(axis=2)

    _, (rows, columns) = ndimage.distance_transform_edt(~(solid & ~red), return_indices=True)
    values[red] = values[rows, columns][red]
    for old, new in BARK.items():
        values[(values[..., :3] == old).all(axis=2), :3] = new

    return values


def leafy(values):
    """leaves and the dark among them, none of the wood"""
    red, green, _ = (values[..., i] for i in range(3))
    rows, columns = np.indices(red.shape)
    wood = (red > green + 6) | ((red > 80) & (np.abs(red - green) < 10))
    # a brown rim of a leaf is no bough
    labels, _ = ndimage.label(wood, np.ones((3, 3)))
    wood = np.bincount(labels.ravel())[labels] * wood > 60
    trunk = (rows > 96) & (columns >= MASS[0]) & (columns < MASS[1])

    return (values[..., 3] > 0) & ~wood & ~trunk & (rows < LEAVES)


def closed(values):
    """the dark behind its roots shut, so no far thing is seen in slits between them"""
    solid = values[..., 3] > 0
    rows, columns = np.indices(solid.shape)
    inside = np.logical_or.accumulate(solid, axis=1) & np.logical_or.accumulate(solid[:, ::-1], axis=1)[:, ::-1]
    gaps = ndimage.binary_closing(np.pad(solid, 8), np.ones((3, 11)))[8:-8, 8:-8] & ~solid

    in_curtain = (rows >= CURTAIN[0]) & (rows < CURTAIN[1]) & (columns >= MASS[0]) & (columns < MASS[1])
    gaps = (gaps | (inside & (columns >= CUT[0]) & (columns < CUT[1]))) & in_curtain & ~solid
    lit = (columns < 88).astype(int) + (rows > 140).astype(int)
    dark = np.dstack([DEEP[np.clip(lit, 0, 2)], np.full(solid.shape, 255.0)])

    # and the leaves its painter saw through them
    red, green, blue = (values[..., i] for i in range(3))
    seen = solid & in_curtain & (rows > LEAVES) & (green > red + 6) & (green > blue + 6)
    values[gaps | seen] = dark[gaps | seen]

    return values


def crown(values, leaves, breath):
    """clusters of its leaves move a pixel with each breath; its boughs stay"""
    rows, columns = np.indices(leaves.shape)
    turn = breath * np.pi / 2
    wave = np.sin(columns / 10 + rows / 15 + turn) + np.sin(rows / 7 - columns / 18 + turn)
    source = np.clip(columns - (wave > 0.7), 0, leaves.shape[1] - 1)
    down = np.clip(rows - (wave < -1.3), 0, leaves.shape[0] - 1)
    moved = np.zeros_like(values)
    shown = leaves[down, source]
    moved[shown] = values[down, source][shown]

    return image(moved[:LEAVES])


def build():
    values = closed(recoloured(rgba(Image.open(ART / 'dress/tree-fig.png'))))
    leaves = leafy(values)
    # under its moving leaves the still ones stand two pixels in from every edge
    solid = values[..., 3] > 0
    edge = leaves & ~ndimage.binary_erosion(solid, np.ones((3, 3)), iterations=2)
    still = values.copy()
    still[edge] = 0
    made = {f'ra-exit-crown-{breath}': crown(values, leaves, breath) for breath in range(4)}

    return {'ra-exit-fig': image(still), **made}
