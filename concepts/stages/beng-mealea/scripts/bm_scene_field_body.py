"""The ground's body under the road of the Rubble Field, laid over the kit's stone by stone (bm_scene_field_laid.py): the
temple's own blocks where they fell, from the walk line down to the screen's foot, moss, roots and water between them."""
import numpy as np
from scipy.ndimage import minimum_filter1d

from bm_scene_field_bed import CLEAR, MATS, Bed, bedded, drowned
from bm_scene_field_ferns import fern
from bm_scene_field_laid import STRETCHES
from bm_scene_field_lip import lipped
from bm_scene_field_moss import cushion, sheet, threads, tongues
from bm_scene_field_roots import limb
from bm_scene_field_tumble import stone

FOOT = 216
# how far a stone may stand out past a step of the road
OUT = 3


def walk_line(bed, line):
    """The row a foot stands on over every column of a bed, `line` as (column, row) from there on."""
    froms, rows = zip(*line)
    column = np.arange(bed.size[0]) + bed.at[0]

    return np.asarray(rows)[np.maximum(np.searchsorted(froms, column, side='right') - 1, 0)]


def lay(bed, stones, seed):
    """Each as (left, top, width, height, lean, mark, what it is of)."""
    for i, (left, top, wide, tall, lean, *more) in enumerate(stones):
        mark, mat = [*more, '', 'stone'][:1][0] if more else '', more[1] if len(more) > 1 else 'stone'
        stone(bed, left + wide / 2, top + tall / 2, wide, tall, lean, seed * 100 + i, mark, mat)


def grow(bed, stretch):
    """Its roots, then its moss and ferns over them."""
    left, top = bed.at
    spot = lambda points: [(x - left, y - top, *more) for x, y, *more in points]
    for i, points in enumerate(stretch.get('roots', ())):
        bed.light(limb(np.full(bed.tone.shape, np.nan), spot(points), 60 + i, 0.5, contrast=0.4, ink=0.04, flow=True), 'root')

    green = np.full(bed.tone.shape, np.nan)
    for i, (x, y, wide, tall) in enumerate(stretch.get('sheets', ())):
        sheet(green, x - left, y - top, wide, tall, 80 + i)

    tongues(green, spot(stretch.get('beards', ())), stretch['seed'])
    threads(green, spot(stretch.get('threads', ())), stretch['seed'] + 1)
    for i, (deep, *points) in enumerate(stretch.get('cushions', ())):
        cushion(green, spot(points), deep, stretch['seed'] * 10 + i)

    for i, (x, foot, size) in enumerate(stretch.get('ferns', ())):
        fern(green, x - left, foot - top, size, 90 + i, 0.6)

    bed.light(green, 'leaf')


def body(name):
    stretch = STRETCHES[name]
    start, end, top = stretch['box']
    bed = Bed((start, top), (end - start, FOOT - top))
    seed = stretch['seed']
    bedded(bed, stretch['bed'], seed)
    lay(bed, stretch.get('under', ()), seed)
    clear_over(bed, stretch['line'])
    for basin in stretch.get('water', ()):
        drowned(bed, *basin)

    water = bed.of('water')
    lay(bed, stretch['stones'], seed + 50)
    held = clear_over(bed, stretch['line'], water)
    # what the water could not cover: he wades before these
    lay(held, stretch.get('awash', ()), seed + 90)
    rows = walk_line(held, stretch['line'])
    dry = np.isin(held.mat[rows - top, np.arange(end - start)], [MATS.index(mat) for mat in ('stone', 'ochre')])
    lipped(held, rows, dry, stretch['gold'], seed)
    grow(held, stretch)

    return held


def clear_over(bed, line, water=None):
    """No stone stands over the road; one may lean out past a step by as much as `OUT`. Water that lay there is seen
    again."""
    row = np.arange(bed.size[1])[:, None] + bed.at[1]
    level = minimum_filter1d(walk_line(bed, line), 2 * OUT + 1)
    over = row < level[None]
    bed.mat[over] = CLEAR
    if water is not None:
        bed.put(over & water, 1.2, 'water')

    return bed


BODY = {f'field-body-{name}': lambda name=name: body(name).picture() for name in STRETCHES}
