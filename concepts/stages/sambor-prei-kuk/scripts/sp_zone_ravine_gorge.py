"""The gorge behind the Ravine: one painting laid on past both its ends without turning it round, so nothing
faces its own double, with one whole tree on each joint.
"""
from functools import cache

import numpy as np
from scipy import ndimage

from sp_art import snapped
from sp_layers_west_kit import folded, image, rgba
from sp_zone_ravine_gorge_light import broad, sun_on_its_left
from sp_zone_ravine_gorge_rock import cleft, warmed
from sp_zone_ravine_gorge_tone import settled
from sp_zone_ravine_gorge_wall import rocky_end
from sp_zone_ravine_mesa import laid_in, run_on
from sp_zone_ravine_walls import rocky

SCENE = 'sp-scene-ravine'
SKY = np.array([236, 236, 220], float)
SHADE = np.array([34, 62, 78], float)
HAZE = np.array([232, 220, 196], float)
# the row over which nothing but sky stands behind the trees, and where the far plain begins
HORIZON, PLAIN = 46, 38
# (left, top, right, bottom) in the painting's own pixels
LEFT_TREE, RIGHT_TREE = (0, 28, 23, 79), (358, 20, 394, 74)
LEFT_TRUNK, RIGHT_TRUNK = 8, 385
CONE, SHRUB, FACE = (62, 36, 82, 60), (19, 65, 49, 88), (72, 24, 88, 44)
MAUVE = np.array([148, 122, 128], float)
# a dry bush among its scrub, from its shade to its lit twigs
SCRUB = np.array([(84, 80, 84), (116, 112, 104), (148, 140, 120), (186, 172, 138)], float)
# the spire at the first length's mouth: with the tower down it stood right on the stump, as if put there
SPIRE = (349, 74, 380, 113)
# columns painted on before the zone's own first one, and the whole length
BEFORE, LENGTH = 130, 780
# the band of haze over the far plain, and how few pixels with nothing but it round them are no part of the scene
AQUA, LOOSE = np.array([169, 208, 211], float), 120


def box_of(shape, box):
    inside = np.zeros(shape, bool)
    inside[box[1]:box[3], box[0]:box[2]] = True

    return inside


def nearest(values, gone):
    """The pixels of `gone` take the colour of the closest one that stays."""
    _, (rows, columns) = ndimage.distance_transform_edt(gone, return_indices=True)
    values[gone] = values[rows, columns][gone]


def boughs_in(values, box):
    """The dark wood of a tree in its box, without the grey scrub it stands in."""
    light = values[..., :3].mean(axis=2)
    dark = (light < 78) & box_of(light.shape, box)
    labels, _ = ndimage.label(dark, np.ones((3, 3)))
    sizes = np.bincount(labels[labels > 0])

    return labels == sizes.argmax() if len(sizes) else dark


def open_sky(values):
    """What lies over the first painted thing of each column, and what shows between two trees' boughs."""
    pale = np.sqrt(((values - SKY) ** 2).sum(axis=2)) < 46
    over = np.logical_and.accumulate(pale, axis=0)
    over[HORIZON + 2:] = False
    between = pale & (box_of(pale.shape, LEFT_TREE) | box_of(pale.shape, RIGHT_TREE))
    between[HORIZON:] = False
    # over the far plain there is nothing at the left end but that tree
    between[:PLAIN, :LEFT_TREE[2]] = True

    return over | between


def without(values, box, choose):
    """What `choose` picks in the box goes, and the scene beside it closes over the place."""
    gone = choose(values) & box_of(values.shape[:2], box)
    nearest(values, ndimage.binary_dilation(gone, iterations=1) & box_of(values.shape[:2], box))


@cache
def tile():
    """One length of the gorge that meets itself: the left tree gone, its right half grown onto the trunk that
    stands at the right end."""
    values = snapped(SCENE)[0].astype(float)
    sky = open_sky(values)
    left = boughs_in(values, LEFT_TREE)
    half = np.argwhere(left & (np.arange(left.shape[1])[None] >= LEFT_TRUNK))
    bark = values[left].mean(axis=0)
    nearest(values, left | sky)

    # a flat mauve face on the mesa turns to a grey patch in the scene's few colours
    without(values, FACE, lambda all_: np.abs(all_ - MAUVE).sum(axis=2) < 45)
    rocky(values)
    laid_in(values, sky)
    sun_on_its_left(values, sky)

    return np.dstack([values, np.where(sky, 0, 255)]), half, bark


def plain_end():
    """The length that comes after the first: without the brick cone, and its red shrub a grey one, or they
    would answer the first one's across the tree between them."""
    values = tile()[0].copy()
    without(values, CONE, lambda all_: (all_[..., 0] > all_[..., 2] + 60) | (all_[..., :3].mean(axis=2) < 100))
    light = values[..., :3].mean(axis=2)
    red = (values[..., 0] > values[..., 1] + 78) | (light < 100)
    red = ndimage.binary_opening(ndimage.binary_closing(red & box_of(light.shape, SHRUB), np.ones((3, 3))), np.ones((2, 2)))
    steps = np.digitize(light, np.percentile(light[red], (22, 48, 74)))
    values[red, :3] = SCRUB[steps[red]]

    return values


def panorama():
    values, half, bark = tile()
    period = values.shape[1]
    parts = [values[:, -BEFORE:], values, plain_end()]
    whole = np.concatenate([*parts, values], axis=1)[:, :LENGTH]
    for joint in (BEFORE, BEFORE + period):
        for y, x in half:
            at = joint - (period - RIGHT_TRUNK) + x - LEFT_TRUNK
            whole[y - 5, at] = (*bark, 255)

        cleft(whole, joint, joint)

    run_on(whole, SPIRE, BEFORE)

    return whole


def without_loose(values):
    """a twig whose bough went with the sky behind it hung in the air on its own"""
    air = (values[..., 3] == 0) | (np.abs(values[..., :3] - AQUA).max(axis=2) < 6)
    labels, _ = ndimage.label(~air, np.ones((3, 3)))
    loose = (np.bincount(labels.ravel())[labels] < LOOSE) & ~air
    _, (rows, columns) = ndimage.distance_transform_edt(~air, return_indices=True)
    values[loose] = values[rows, columns][loose]


def gorge():
    # the deeper a row lies the more it is in the walls' shade; the farthest walls stay in the haze
    values = panorama()
    warmed(values)

    rows = np.linspace(0, 1, values.shape[0])[:, None, None]
    down = np.clip((rows - 0.5) / 0.5, 0, 1) ** 1.3 * 0.4
    values[..., :3] = values[..., :3] * (1 - down) + SHADE * down
    values[..., :3] = values[..., :3] * 0.94 + HAZE * 0.06
    values = rgba(folded(image(values)))

    broad(values)
    without_loose(values)
    rocky_end(values, tile()[0].shape[1])
    settled(values)

    return image(values)
