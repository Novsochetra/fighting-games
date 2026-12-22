"""What breaks the first bund's level line, which the hero walks dead level: tussocks grown over its
edge and the sugar palm's roots. In each picture the walk line is row `LINE`."""
import numpy as np

from pd_kit_atlas import WALK, lay
from pd_kit_fields import CLAY, GRASS
from pd_kit_grass import tufts
from pd_kit_matter import noise, paint, ramp
from pd_zone_fields_clay import body_tones, ringed_dark
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_under import strand

LINE = 12
STONE = ramp('#3a2e2a', '#5c463e', '#7d6355', '#9c7f6c', '#b89a84', '#d2b8a0')


def waves(width, lattice, seed):
    return noise((max(width, 32), 16), (lattice, 3), seed)[0, :width]


def mound(width, seed, high, deep):
    """Earth heaped over the bund's edge: `high` rows over the walk line in its middle, let down
    `deep` rows under it, its own grass on it, both ends lost in the bund's."""
    x = np.linspace(-1, 1, width)
    dome = np.clip(1 - np.abs(x) ** 1.8, 0, 1)
    crest = np.round(LINE - high * dome ** 0.7 + waves(width, 5, seed) * 0.8).astype(int)
    foot = LINE + 1 + deep * dome ** 0.6 + waves(width, 4, seed + 1) * 1.8 * dome
    rows = np.arange(LINE + deep + 5)[:, None]
    earth = (rows >= crest[None] + 2) & (rows < foot[None])
    tones = body_tones(width, len(rows), seed + 2) - (rows > foot[None] - 2) * 0.8 + (x[None] < -0.6) * 0.6
    out = ringed_dark(paint(np.where(earth, tones, np.nan), CLAY), LINE + 1)

    return out, crest


def tussock(width, seed, high, deep, tall, bend=0):
    """One tussock: a mat of old grass over the edge, the year's blades standing in it, bent right by
    `bend` at their tips."""
    out, crest = mound(width, seed, high, deep)
    random = np.random.default_rng(seed + 3)
    tones = np.full(out.shape[:2], np.nan)
    for column in range(1, width - 1):
        edge = min(column, width - 1 - column)
        long = int(random.choice((3, 4, 4, 5, 7))) - (edge < 4) * 2
        for step in range(-1, long):
            tones[crest[column] + step, column] = 4.7 - step * 0.62 + random.normal(0, 0.4)
    mat = paint(tones, GRASS)
    out = np.where(mat[..., 3:] > 0, mat, out)

    return bladed(out, crest, random, (tall, bend))


def bladed(out, crest, random, how):
    """Blades fanned from three or four roots of the tussock, the tallest never in its middle."""
    tall, bend = how
    height, width = out.shape[:2]
    canvas = np.concatenate([blank(width, 14), out])
    for root in np.sort(random.uniform(0.15, 0.85, 4)) * width:
        count, reach = int(random.integers(4, 7)), tall * random.uniform(0.55, 1)
        for i in range(count):
            side = (i / (count - 1) - 0.5) * 2
            long = int(reach * (1 - 0.35 * abs(side)))
            for step in range(long):
                share = step / max(1, long - 1)
                x = round(root + side * 1.4 + side * share ** 1.6 * long * 0.45 + bend * share ** 2)
                y = 14 + crest[int(np.clip(root, 0, width - 1))] + 1 - step
                if 0 <= x < width and 0 <= y < height + 14:
                    canvas[y, x] = (*GRASS[int(np.clip(round(1.6 + share * (4.6 if i % 2 else 2.4)), 1, 6))].astype(int), 255)

    return canvas


def palm_foot(width=46, height=30):
    """The sugar palm's roots: a skirt of them spread from the trunk, some over the bund's edge and
    down into the water, one risen out of the path in a low arch. The trunk's middle is column 21."""
    out, _ = mound(width, 51, 4, 8)
    out = np.concatenate([out, blank(width, max(0, height - out.shape[0]))])[:height]
    for start, bend, end, thick in (((20, 5), (12, 8), (3, 15), 2.6), ((22, 5), (32, 8), (43, 14), 2.6), ((19, 7), (14, 14), (12, 27), 2.2),
                                    ((23, 7), (28, 14), (27, 29), 2.4), ((21, 6), (20, 16), (19, 24), 1.8), ((25, 8), (36, 13), (37, 24), 1.4),
                                    ((24, 7), (34, 3), (44, 15), 3.2)):
        strand(out, start, bend, end, thick)
    grass = tufts(np.full((32, width), np.nan), dict(blades=(3, 6), tall=(3, 7), spread=1.8, tip=5, root=1), 52, False, (6, 34, 40))

    return picture(lay(np.concatenate([out, blank(width, 32 - height)]), np.roll(paint(grass, GRASS), LINE - WALK, 0))[:height])


# each tussock: how wide, its seed, how high over the line and deep under it, how long its blades
TUSSOCKS = {'a': (34, 11, 2, 6, 5), 'c': (42, 27, 2, 7, 7)}


def bund_pieces():
    out = {f'fields-tussock-{name}-{i}': picture(tussock(*spec, bend))
           for name, spec in TUSSOCKS.items() for i, bend in enumerate((0, 1.4, 2.8))}

    return {**out, 'fields-palm-foot': palm_foot()}
