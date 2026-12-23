"""The giants of the Gallery Roofs' forest, each drawn as itself: one that leans with the wind,
twins on one root, a low wide one, a tall pale one. A tree is its limbs, lines that thicken to its foot, and its leaves, clumps that lie one over another, lit from the upper left."""
import numpy as np
from PIL import Image

import bm_scene_roofs_tones as ramps
from bm_kit_matter import noise

# every place is in a picture 100 rows high: limbs [thick at the foot, at the tip, its way up], leaves
# [middle, row, half as wide, half as high] from the back to the front, and how wide the picture is
TREES = dict(
    lean=dict(wide=112, limbs=(
        (10, 6, ((24, 101), (29, 84), (40, 66), (54, 50))), (6, 2, ((52, 55), (64, 44), (78, 34))), (3, 1, ((40, 66), (34, 54), (32, 44))),
        (4, 2, ((48, 59), (52, 44), (50, 30))), (3, 1.4, ((60, 48), (76, 46), (92, 42))),
        (5, 1, ((25, 90), (19, 97), (8, 101))), (5, 1, ((30, 88), (36, 96), (46, 101))),
    ), leaves=((32, 38, 11, 8), (88, 43, 17, 11), (50, 30, 18, 13), (98, 34, 12, 9), (74, 34, 23, 15), (60, 18, 21, 13), (84, 22, 17, 11))),
    twin=dict(wide=108, limbs=(
        (9, 5, ((48, 101), (42, 82), (34, 62), (30, 40))), (9, 5, ((58, 101), (62, 80), (71, 60), (74, 34))),
        (4, 1.4, ((36, 66), (46, 54), (50, 44))), (4, 1.4, ((33, 58), (22, 50), (14, 46))), (4, 1.4, ((71, 56), (86, 46))),
        (5, 1, ((48, 90), (38, 98), (26, 101))), (5, 1, ((60, 90), (70, 98), (82, 101))),
    ), leaves=((13, 43, 13, 10), (49, 42, 13, 10), (90, 41, 15, 11), (30, 36, 20, 13), (24, 23, 17, 12), (74, 33, 22, 14), (62, 18, 17, 12), (84, 20, 17, 12))),
    low=dict(wide=136, limbs=(
        (13, 9, ((66, 101), (66, 84), (64, 68))), (6, 2, ((64, 74), (46, 60), (26, 52))), (6, 2, ((65, 73), (84, 60), (106, 52))),
        (5, 2, ((64, 72), (62, 56), (58, 44))), (3, 1.4, ((82, 62), (92, 48), (94, 40))), (3, 1.4, ((48, 62), (38, 48))),
        (6, 1, ((61, 88), (50, 98), (34, 101))), (6, 1, ((71, 88), (82, 98), (98, 101))),
    ), leaves=((16, 57, 15, 9), (120, 54, 15, 10), (34, 48, 22, 13), (98, 45, 24, 13), (62, 44, 26, 13), (46, 32, 20, 13), (106, 34, 16, 10), (80, 30, 27, 15))),
    tall=dict(wide=82, limbs=(
        (11, 6, ((40, 101), (40, 70), (42, 32))), (4, 1.4, ((42, 46), (54, 34), (64, 28))), (4, 1.4, ((41, 52), (28, 40), (18, 34))),
        (6, 1, ((36, 86), (28, 97), (14, 101))), (6, 1, ((44, 86), (52, 97), (66, 101))),
    ), leaves=((17, 34, 14, 10), (64, 29, 15, 10), (30, 26, 19, 12), (52, 18, 20, 13), (36, 11, 17, 10))),
)


# a limb thinner than this has no side in the sun: pale as the evening behind it, the leaves it bears would hang in the air
THIN, TWIG = 1.05, 0.2


def limb(tone, limbs, scale):
    """Each limb along its way, pale on its left, its bark in long streaks."""
    y, x = np.mgrid[0:tone.shape[0], 0:tone.shape[1]]
    grain = noise(tone.shape[::-1], (1.7, 9), 5)
    for foot, tip, way in limbs:
        way = np.array(way, float) * scale
        steps = np.arange(0, len(way) - 1 + 1e-6, 0.02)
        first = np.minimum(steps.astype(int), len(way) - 2)
        part = (steps - first)[:, None]
        points = way[first] * (1 - part) + way[first + 1] * part
        thick = np.maximum(foot + (tip - foot) * steps / steps[-1], 1 / scale) * scale / 2
        for (middle, row), half in zip(points, thick):
            near = np.hypot(x + 0.5 - middle, y + 0.5 - row) <= max(half, 0.62)
            side = np.clip((x + 0.5 - middle) / max(half, 0.8), -1, 1)
            tone[near] = ((TWIG if half < THIN else 0.64) - side * 0.36 + grain * 0.16)[near]


def clump(size, spot, seed, scale):
    """One clump of leaves: where it is, ragged all round, and how light, its own small tufts on a round."""
    tall, wide = size
    middle, row, across, down = (value * scale for value in spot)
    y, x = np.mgrid[0:tall, 0:wide]
    aside, below = (x + 0.5 - middle) / across, (y + 0.5 - row) / down
    edge = noise((wide, tall), (3.4, 2.6), seed) * 0.2 + noise((wide, tall), (1.6, 1.4), seed + 1) * 0.16
    far = np.hypot(aside, below * np.where(below > 0, 1.25, 1))
    there = far + edge < 0.98
    tufts = noise((wide, tall), (3.6, 3.2), seed + 2) * 0.26 + noise((wide, tall), (1.9, 1.7), seed + 3) * 0.16
    light = 0.54 - aside * 0.2 - below * 0.34 + np.where(tufts > 0.08, 0.13, np.where(tufts < -0.1, -0.15, 0)) + tufts * 0.3

    return there, light


def grown(name, height, leaf, wood, seed=1, wind=None, parts=('limbs', 'leaves')):
    """A tree of TREES `height` rows high, in two ramps given by their names in bm_scene_roofs_tones.
    `wind`: how far each clump of leaves goes over, by its middle in the picture of 100 rows."""
    spec = TREES[name]
    scale = height / 100
    size = height + 2, round(spec['wide'] * scale) + 4
    leaf, wood = getattr(ramps, leaf), getattr(ramps, wood)
    out = np.zeros((*size, 4), np.uint8)
    leaves = spec['leaves'] if 'leaves' in parts else ()
    for number, (middle, row, across, down) in enumerate(leaves):
        # the leaves on its far side, in the shade, which its boughs stand out from
        there, light = clump(size, (middle + 1, row + 3, across * 0.96, down), seed * 40 + number * 5 + 90, scale)
        lay(out, there, leaf, light * 0.45 - 0.06)

    if 'limbs' in parts:
        bark = np.full(size, np.nan)
        limb(bark, spec['limbs'], scale)
        lay(out, ~np.isnan(bark), wood, np.nan_to_num(bark))

    for number, spot in enumerate(leaves):
        there, light = clump(size, spot, seed * 40 + number * 5, scale)
        over = wind(spot[0], spot[1]) if wind else 0
        there, light = np.roll(there, over, 1), np.roll(light, over, 1)
        # the clump in front lays its shade on what is behind it
        lay(out, np.roll(there, (2, 1), (0, 1)) & ~there & (out[..., 3] > 0), leaf, np.zeros(size))
        lay(out, there, leaf, light)

    return Image.fromarray(out)


def lay(out, there, colours, light):
    out[there, :3] = colours[np.clip((light * (len(colours) - 1)).round(), 0, len(colours) - 1).astype(int)][there]
    out[there, 3] = 255
