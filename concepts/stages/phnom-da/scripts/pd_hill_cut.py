"""The Laterite Cut: the drowned village far off, the tower's hill, the quarry's benches."""
import random

import numpy as np
from PIL import Image

from pd_art import graded, painting, pieces, trimmed
from pd_hill_kit import (canvas, fewer_colours, filled, flipped, hazed, stand, toned,
                         without_specks)
from pd_hill_pieces import piece
from pd_hill_stone import grass_strip
from pd_hill_spill import spill
from pd_hill_water import RAIN_WATER, drowned, water

AIR = (150, 170, 176)
PALE_TREES = [(150, 172, 174), (158, 179, 180), (168, 188, 187)]
FAR_TREES = [(112, 138, 141), (122, 147, 149), (133, 157, 157)]
NEARER_TREES = [(72, 96, 104), (84, 109, 115), (98, 123, 126)]
HOUSES = ('house-long', 'house-tall', 'house-small')
GLINT = (208, 217, 214)
# the far country at the height of the storm, and the air before its tower
STORM, STORM_AIR = (0.72, 0.77, 0.8), (98, 118, 127)


def far_shore(width=504):
    """The far shore of `foot-far` taken apart by its three paints: the pale tree line, the green
    islands with their palms, and the nearest palms, each palm by itself."""
    pixels = np.asarray(painting('foot-far', width)).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    light = (red + green + blue) / 3
    rows = np.arange(pixels.shape[0])[:, None] * 672 / pixels.shape[0]
    paints = {
        'trees': (light > 175) & (light < 212) & (rows > 196) & (rows < 294),
        'islands': (light < 175) & (green >= blue) & (rows > 196) & (rows < 366),
        'palms': (blue > green) & (rows > 336) & (rows < 497),
    }
    found = {}
    for name, mask in paints.items():
        part = pixels.copy()
        part[~mask] = 0
        found[name] = trimmed(without_specks(Image.fromarray(part)))
    found['trees'] = filled(found['trees'], found['trees'].height - 9, 60)
    found['islands'] = filled(found['islands'], found['islands'].height - 9, 16)

    return found


def far_houses(width, air=0.42):
    return [hazed(graded(each, saturation=0.55), AIR, air)
            for each in (piece(name, width, rest=4) for name in HOUSES)]


def cut_far(width=560):
    """0.09. The village he left stands to its eaves in the flood, on the left; the water runs to a
    pale shore. The right half is quiet: the hill stands there."""
    rng = random.Random(4)
    scene = canvas(width)
    line = 92
    glints = [(GLINT, 60, (line + 2, 128), (0, width)), (GLINT, 16, (100, 150), (0, 150))]
    scene.alpha_composite(water(width, line, RAIN_WATER, rng, glints))

    shore = far_shore()
    trees = toned(shore['trees'], PALE_TREES)
    stand(scene, trees, -30, line + 1)
    stand(scene, trees, 452, line + 1, True)
    # the pale line behind lies level where it has no crowns: a paler wood closes both its gaps
    pale = toned(shore['islands'], PALE_TREES)
    for x, flip in ((128, False), (262, True)):
        stand(scene, pale.crop((0, 0, 110, pale.height)), x, line + 3, flip)
    islands = toned(shore['islands'], FAR_TREES)
    drowned(scene, islands, -22, line + 8, rng, depth=7)
    drowned(scene, flipped(islands).crop((0, 0, 100, islands.height)), 460, line + 8, rng, depth=7)

    palms = [toned(each, NEARER_TREES) for each in pieces(shore['palms'], gap=0, smallest=60)]
    long, tall, small = far_houses(84)
    for thing, x, foot, sink in (
        (palms[1], 74, 108, 0), (long, 86, 109, 11), (palms[3], 124, 109, 4),
        (tall, 142, 110, 12), (small, 168, 109, 6), (palms[5], 172, 108, 0), (palms[1], 200, 108, 3),
        (flipped(tall), 224, 111, 13), (palms[9], 240, 109, 2), (long, 262, 110, 12),
        (palms[10], 304, 109, 0), (small, 326, 111, 8)):
        drowned(scene, thing, x, foot, rng, sink)

    long, tall, small = far_houses(108, 0.3)
    for thing, x, foot, sink in ((palms[4], 16, 119, 0), (long, 34, 121, 16),
                                 (flipped(small), 108, 122, 8), (palms[2], 132, 121, 0)):
        drowned(scene, thing, x, foot, rng, sink)

    return fewer_colours(graded(scene, STORM), 40)


def hill(width, top=0, seed='tower-mid', flip=True):
    """The painted hill, lit from the left (the painting's light falls from the right); from raw
    row `top` down, so the slopes serve without their tower."""
    whole = painting(seed, width)
    pixels = np.asarray(whole).copy()
    pixels[:round(top * width / 1368)] = 0
    slopes = trimmed(without_specks(Image.fromarray(pixels), 20))

    return flipped(slopes) if flip else slopes


# the tower's doorway in the hill's picture, 250 wide: `(left, top, right, foot)`
DOORWAY = (95, 51, 99, 64)


def doored(painted, misty):
    """The mist lies thinner in the tower's own doorway: the one dark it keeps, so it is still a door."""
    source, out = np.asarray(painted).astype(int), np.asarray(misty).copy()
    left, top, right, foot = DOORWAY
    dark = source[top:foot, left:right, :3].sum(-1) < 170
    out[top:foot, left:right, :3][dark] = (60, 72, 82)

    return Image.fromarray(out)


def tower_mid():
    """0.2, once. The tower over the quarry, through the rain."""
    scene = canvas(208)
    painted = hill(250)
    tower = doored(painted, hazed(graded(painted, (0.8, 0.86, 0.92), 0.6), STORM_AIR, 0.52, 0.84, (34, 104)))
    stand(scene, tower, 2, 148)

    return fewer_colours(scene, 40)


def bare_hill(width, seed='tower-mid', flip=True, crown=9):
    """The slopes alone, their top rounded and grown over where the tower stood."""
    slopes = hill(width, 452, seed, flip)
    pixels = np.asarray(slopes).copy()
    columns = np.arange(slopes.width)
    on_top = np.flatnonzero(pixels[0, :, 3] > 0)
    middle, half = on_top.mean(), max(np.ptp(on_top) / 2, 1)
    cut = np.round(np.clip((columns - middle) / half, -1, 1) ** 2 * crown).astype(int)
    pixels[np.arange(slopes.height)[:, None] < cut] = 0

    out = canvas(slopes.width, slopes.height + 3)
    out.alpha_composite(Image.fromarray(pixels), (0, 3))
    strip = grass_strip(210)
    for x in range(on_top[0], on_top[-1] + 1):
        blade = strip.crop((x * 7 % strip.width, 0, x * 7 % strip.width + 1, 7))
        out.alpha_composite(blade, (x, int(cut[x])))

    return out


def cut_mid(width=720):
    """0.25. The hill's skirts: a drowned rock with its palm on the left, then slopes, boulders and
    a small brick shrine that climb to the right."""
    scene = canvas(width)
    for seed, across, x, foot, flip in (('tower-mid', 300, 250, 172, True),
                                        ('tower-mid-b', 360, 380, 166, True),
                                        ('tower-mid', 380, 530, 174, False)):
        stand(scene, bare_hill(across, seed, flip), x, foot)
    for name, across, x, foot, flip in (
        ('palm', 200, 386, 112, False),
        ('shrine-tree', 205, 446, 104, True), ('bamboo', 185, 492, 110, False),
        ('frangipani-bare', 190, 640, 102, False), ('palm-rock', 190, 680, 100, True)):
        stand(scene, piece(name, across), x, foot, flip)

    for seed, across, x, foot, flip in (('tower-mid', 420, 92, 222, True),
                                        ('tower-mid-b', 460, 330, 224, False),
                                        ('tower-mid', 460, 560, 222, True)):
        stand(scene, bare_hill(across, seed, flip), x, foot)
    for name, across, x, foot, flip in (
        ('palm-rock', 200, 160, 152, False), ('egg-rocks', 200, 206, 156, False),
        ('bamboo', 220, 276, 150, False), ('egg-rocks', 220, 470, 142, True)):
        stand(scene, piece(name, across), x, foot, flip)

    misty = hazed(graded(scene, (0.84, 0.89, 0.94), 0.66), STORM_AIR, 0.34, 0.54, (70, 180))

    return fewer_colours(misty, 48)


def cut_spill():
    """The run-off that leaves the cut face's lip and breaks on the shear legs' bench: a `flow` of
    `cut-near`, laid at 586, 62."""
    return spill((22, 66), ((5, 5, 3), (2, 2, 6), (12, 2, 4)), 9, 64)


SILHOUETTE = ((20, 30, 34), (28, 42, 46), (38, 56, 58), (52, 74, 72))


def cut_front(width=2080):
    """1.3. Leaves at the picture's foot, nearly shadows; low where
    the fights are, and wide rests between."""
    scene = canvas(width)
    for name, across, x, foot, flip in (
        ('front-fern', 300, 40, 236, False), ('front-leaves', 260, 118, 232, False),
        ('front-leaves', 300, 500, 238, True), ('front-fern', 250, 540, 234, True),
        ('front-leaves', 380, 668, 250, True), ('front-fern', 230, 742, 236, False),
        ('front-fern', 300, 1086, 240, True), ('front-leaves', 210, 1160, 230, False),
        ('front-leaves', 340, 1446, 246, False), ('front-fern', 240, 1500, 234, True),
        ('front-fern', 200, 1716, 230, False),
        ('front-fern', 370, 1982, 242, True), ('front-leaves', 300, 1940, 240, False)):
        stand(scene, toned(piece(name, across), SILHOUETTE), x, foot, flip)

    return scene
