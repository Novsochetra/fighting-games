"""The bowl of fallen stones round the Fallen Sanctuary, one ring behind another: heaps packed block by
block, as the court's own ground is (bm_kit_heap.py), each to a skyline given in points."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, toward
from bm_inks import MOSS, STONE
from bm_kit_heap_light import moss_caps, shaded
from bm_kit_heap_faces import planes
from bm_kit_heap_pack import Field, fill_with
from bm_kit_heap_shapes import block
from bm_kit_matter import calmed, paint

TALL = 216
ANY = (0, -14, 18, 32, -35, 62, -70, 90)
FACE = dict(base=2.7, own=0.32, round=0.25, rough=0.1, fine=0, edge=2.2, low=0.9, gap=0.4, sunk=0.5)
# (count, wide, tall, angles): great blocks along a heap's back, then what jams between them
NEAR = ((22, (32, 52), (20, 29), (0, 12, -18, 26, -30)), (70, (15, 23), (10, 15), ANY), (190, (8, 13), (6, 10), ANY), (420, (4, 7), (4, 5), ANY))
# what has rolled down to the feet of the great ones
LOW = ((14, (18, 28), (11, 17), (0, 10, -14, 22, -26)), (90, (11, 18), (8, 12), ANY), (220, (7, 11), (5, 8), ANY), (420, (3, 6), (3, 5), ANY))
MID = ((34, (15, 24), (10, 15), (0, 12, -18, 24, -28)), (120, (9, 14), (7, 10), ANY), (320, (5, 8), (4, 6), ANY), (300, (3, 4), (3, 4), (0, 45)))


def skyline(width, points):
    """The heap's upper line, a row for every column, from (column, row) points; NaN where it is none."""
    at, rows = np.array(points, float).T
    x = np.arange(width)

    return np.where((x >= at[0]) & (x <= at[-1]), np.interp(x, at, rows), TALL + 40)


def enclosed(labels):
    """The dark between stones that have a stone over them; the air over a heap's back stays air."""
    solid = labels >= 0
    over = np.maximum.accumulate(solid, 0)
    beside = np.roll(solid, 2, 1) & np.roll(solid, -2, 1)

    return over & (beside | np.roll(over, 3, 0))


def heap(width, points, kinds, seed, face=None, foot=TALL):
    line = skyline(width, points)
    rows = np.arange(TALL)[:, None]
    field = Field((width, TALL))
    random = np.random.default_rng(seed)
    # the biggest lie along its back, where they make the heap's shape
    near_back = np.clip(1 - np.abs(rows - line[None] - 12) / 40, 0, 1) * 0.6
    for i, (count, wides, talls, angles) in enumerate(kinds):
        made = [block(random.uniform(*wides), random.uniform(*talls), random.choice(angles) + random.uniform(-6, 6), random)
                for _ in range(16)]
        fill_with(field, made, count, seed + i, 1, 'small' if i == 3 else '', blocked=(rows < line[None]) | (rows > foot), pull=near_back)

    spec = {**FACE, **(face or {})}
    tones = shaded(field, spec, seed + 9) + np.where(field.labels >= 0, planes(field.labels, field.count, seed + 40) * 0.8, 0)
    tones = calmed(np.where(enclosed(field.labels) | (field.labels >= 0), tones, np.nan))
    picture = paint(tones, STONE['heap'])
    green = paint(np.where(field.labels >= 0, moss_caps(field, spec.get('moss', 0.3), seed + 5, light=2.6), np.nan), MOSS['heap'])
    out = Image.fromarray(picture)
    out.alpha_composite(Image.fromarray(green))

    return out


def misted(image, colour, base, rows, extra, colours=14):
    """Air before it: `base` of the way to `colour`, and `extra` more from the first of `rows` to the last."""
    aired = toward(image, colour, base, (*rows, extra))

    return onto(aired, palette_of([aired], colours))
