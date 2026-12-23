"""The old river bank: lumps of rust-red laterite sunk in packed earth, a kerb of whole blocks under thin wet
turf. One picture of the bank itself, from the temple's gate to the first step of the causeway: here the turf is
worn to the stone, there it hangs long, and a footpath crosses it."""
import numpy as np

from bm_inks import EARTH, LATERITE, MOSS, ROOT, SHADE as SHADES, in_light
from bm_kit_atlas import stacked
from bm_kit_bank_clods import clods
from bm_kit_bank_earth import earth, hollows
from bm_kit_bank_plan import COURSE, OCHRE, PATHS, ROOTS_AT, TUFTS
from bm_kit_fallen import laid_heap, near_spots
from bm_kit_grounds import Ground
from bm_kit_grounds_rims import rims
from bm_kit_matter import calmed, paint
from bm_kit_rubble_blocks import block_tones
from bm_kit_rubble_great import great_tones
from bm_kit_rubble_marks import weathered
from bm_kit_rubble_strewn import roots
from bm_kit_turf import mat, mats, shade_under

ZONE = 'moat'
STONES, GREEN, WOOD, SHADE = in_light(LATERITE, ZONE), MOSS[ZONE], in_light(ROOT, ZONE), SHADES[ZONE]
# the soil is what the laterite crumbles into: its darks are the stone's
SOIL = np.vstack([STONES[:2], EARTH[2:6]])
SAND = in_light(EARTH, ZONE)
SKIP = 112

HEAP = dict(
    slabs=dict(wide=(14, 24), tall=(10, 15), lean=0.05, open=0.25, gap=(3, 7)), hung={},
    great=(18, (9, 16), (6, 10), np.radians((3, 8, 14, 22))),
    behind=(34, (6, 10), (4.5, 7), np.radians((0, 8, 17, 28))),
    small=((130, (3.4, 5.2), (2.8, 4), np.radians((0, 14, 30))), (90, (1.8, 2.6), (1.5, 2.1), np.radians((0, 30)))),
)
GRAVEL = dict(base=2.7, own=0.45, round=1.0, rough=0.15, broad=0.3, edge=1.3, joint=0.5, joint_tone=0.7)
FACE = dict(base=3.35, rim=5.6, own=(-0.6, 0.55), back=0.5)
MARKS = dict(fates=('crack', '', 'strokes', '', '', 'crack', ''), stains=0.2, pits=0)
MATS = dict(wide=(11, 38), bare=(7, 23), deep=(0.5, 3.4), light=4.5, falls=2.7)

RIMS = dict(
    top=dict(rows=(5.2, 4.3), rough=0.9, seed=4, stands=(
        (1, 1), (2, 2), (3, 1), (8, 1), (13, 2), (14, 1), (15, 1), (22, 1), (23, 1), (29, 1), (30, 2), (31, 2), (32, 1), (40, 1), (44, 1), (45, 2),
        (46, 1), (53, 1), (59, 1), (60, 1),
    )),
    top_ramp=GREEN, stone=STONES, stones=((0, 5, 2), (6, 7, 1), (14, 3, 3), (17, 8, 2), (26, 5, 1)),
    tones=dict(l=(4.8, 4.7, 4.2, 3.8), r=(0.8, 0.9, 1.3, 1.8)), thick=5, cap=dict(l=(3.4, 3.2, 3, 2.6), r=(1.4, 1.8, 2.2, 2.4)), cap_ramp=GREEN,
)


def stone_tones(heap, seed):
    """The lumps, clear where nothing but earth lies."""
    field = heap.field
    faces = great_tones(field, {**FACE, 'behind': len(heap.names['behind'])}, seed)
    tones = weathered(np.where(np.isnan(faces), block_tones(field, GRAVEL, seed + 1), faces), field, MARKS, seed + 2)
    kinds = [one for kind in ('great', 'placed', 'behind', 'walk') for one in heap.names[kind]]
    hollows(tones, field, kinds[::3], np.random.default_rng(seed + 3))
    lies = (field['stone'] >= 0) & ((field['stone'] >= field['first']) | (field['near'] > 0.4))

    return np.where(lies, tones, np.nan)


def grass(ground, seed):
    """The turf, but for the footpaths, which are worn to the sand; then its longest tussocks."""
    random = np.random.default_rng(seed)
    turf, path = mats(ground, MATS, seed), np.full(ground.solid.shape, np.nan)
    top = ground.tops[0].y
    for x, wide in PATHS:
        turf[top:top + 6, ground.at(x):ground.at(x) + wide] = np.nan
        mat(path, (ground.at(x), top), wide, dict(deep=(0.4, 2.2), light=4.8, falls=2.4), random)

    for x, wide, deep in TUFTS:
        mat(turf, (ground.at(x), top), wide, dict(deep=(deep * 0.5, deep), light=4.7, falls=3.2), random)

    return turf, path


def picture(ground):
    placed = [(ground.at(x), y - ground.skip, *rest) for x, y, *rest in COURSE]
    heap = laid_heap(ground, {**HEAP, 'placed': placed}, 6)
    turf, path = grass(ground, 21)
    wood, _, cast = roots(ground, heap.field, ROOTS_AT, 12)
    lumps = stone_tones(heap, 8)
    under = cast + shade_under(turf, 2, 1.5) + shade_under(path, 1, 1)

    shadow = np.roll(~np.isnan(lumps), (1, 1), (0, 1)) & np.isnan(lumps)
    soil = earth(ground, 3) - shadow * 1.1
    lumps = calmed(np.maximum(lumps - under, 0.4))
    art = stacked(paint(np.maximum(soil - under, 0), SOIL), paint(lumps, STONES))
    ochre = near_spots(heap, [(ground.at(x), y - ground.skip, far) for x, y, far in OCHRE]) & ~np.isnan(lumps)
    art[ochre] = paint(lumps, SAND)[ochre]

    return stacked(art, paint(wood, WOOD), paint(path, SAND), paint(turf, GREEN))


def kit():
    ground = Ground('bank', SKIP)
    art = picture(ground)

    return dict(rims(RIMS), fill=ground.fill(art), fringe=clods(art, WOOD, 9))
