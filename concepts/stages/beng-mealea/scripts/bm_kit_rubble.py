"""The Rubble Field: a sea of fallen temple blocks, grey-green to ochre, leaf gold on every edge that looks up,
under moss. It is one picture of the field's own road: slabs that came to rest level make its floors, whole
blocks hang through its ceilings, and every fern, drift of leaves and root is in it once."""
import numpy as np

from bm_inks import LATERITE, MOSS, ODD_STONE, ROOT, SHADE as SHADES, STONE, in_light
from bm_kit_atlas import stacked
from bm_kit_fallen import laid_heap, near_spots, shown, subdued
from bm_kit_grounds import Ground
from bm_kit_grounds_rims import rims
from bm_kit_matter import calmed, paint
from bm_kit_rubble_blocks import block_tones
from bm_kit_rubble_great import great_tones, thrown
from bm_kit_rubble_life import lichen
from bm_kit_rubble_marks import weathered
from bm_kit_rubble_moss import in_gaps
from bm_kit_rubble_plan import DRIFTS, FERNS_AT, OCHRE, ROOTS_AT
from bm_kit_rubble_strewn import drifts, ferns, roots
from bm_kit_turf import mats, shade_under, sheets

ZONE = 'field'
STONES, ODD, GREEN, SHADE = STONE[ZONE], ODD_STONE[ZONE], MOSS[ZONE], SHADES[ZONE]
WOOD, FALLEN = in_light(ROOT, ZONE), in_light(LATERITE, ZONE)[1:7]
# the first row painted: nothing of the kit's road stands higher
SKIP = 112

HEAP = dict(
    slabs=dict(wide=(15, 37), tall=(9, 19), lean=0.035, open=0.45, gap=(3, 9)),
    hung=dict(wide=(12, 25), tall=(12, 18), deep=(3, 10), leans=np.radians((0, 5, 9, 14))),
    great=(74, (12, 24), (8, 14.5), np.radians((2, 5, 9, 13, 18, 26))),
    behind=(230, (8.5, 15), (6, 10.5), np.radians((0, 6, 10, 16, 24))),
    small=(
        (3000, (6.5, 10), (4.6, 6.6), np.radians((0, 7, 14, 26, 40))), (2600, (4.4, 6), (3.4, 4.6), np.radians((0, 14, 26))),
        (900, (2.4, 3.2), (2.2, 2.6), np.radians((0, 14, 45))),
    ),
)
GRAVEL = dict(base=2.0, own=0.35, round=0.9, rough=0.1, broad=0.5, edge=1.1, joint=0.6, joint_tone=0.2)
FACE = dict(base=3.6, rim=6, own=(-0.55, 0.65), back=0.75)
FATES = ('crack', '', 'holes', 'strokes', 'moulding', '', 'crack', 'strokes', '', 'holes')
MARKS = dict(fates=FATES, stains=0.35, pits=90)
SHEET = dict(patch=(70, 40), dry=0.16, light=3.7, runs=(4, 11))
MATS = dict(wide=(12, 44), bare=(4, 17), deep=(1.5, 7), light=4.6, falls=2.6)
GAPS = dict(patch=(60, 44), dry=0.05)

RIMS = dict(
    top=dict(rows=(5.1, 4.2), rough=0.8, seed=3, stands=((2, 1), (3, 1), (4, 1), (11, 1), (19, 1), (20, 1), (31, 1), (32, 1), (33, 1), (37, 1), (45, 1), (46, 1), (55, 1), (61, 1))),
    top_ramp=GREEN, stone=STONES, stones=((0, 5, 3), (7, 3, 2), (10, 4, 3), (16, 6, 2), (22, 3, 1), (27, 4, 3)),
    tones=dict(l=(4.6, 4.4, 4.2, 3.9), r=(0.8, 0.8, 1.1, 1.6)), thick=5, cap=dict(l=(3.4, 3.4, 3, 2.6), r=(1.4, 1.8, 2.2, 2.4)), cap_ramp=GREEN,
)


def stone_tones(heap):
    field = heap.field
    gravel = np.nan_to_num(block_tones(field, GRAVEL, 6)) - thrown(field)
    faces = great_tones(field, {**FACE, 'behind': len(heap.names['behind'])}, 8)
    faces = np.where(heap.mask('hung'), np.minimum(faces - 0.8, 4.6), faces)
    faces = np.where(heap.slivers(), np.minimum(faces, 1.8), faces)
    tones = np.where(np.isnan(faces), np.where(field['near'] < 0.9, 0.2, gravel), faces)

    return subdued(weathered(tones, field, MARKS, 9))


def picture(ground):
    heap = laid_heap(ground, HEAP, 11)
    field = heap.field
    turf, skins = mats(ground, MATS, 21), sheets(heap, SHEET, 22)
    moss = np.where(np.isnan(skins), in_gaps(field, GAPS, 21), skins)
    wood, bark_moss, cast = roots(ground, field, ROOTS_AT, 12)

    tones = stone_tones(heap) + lichen(field, 12, 31) - cast
    tones = calmed(np.maximum(tones - shade_under(turf) - shade_under(skins, 1, 1), 0))
    art = paint(tones, STONES)
    ochre = near_spots(heap, OCHRE)
    art[ochre] = paint(tones + 0.3, ODD)[ochre]
    art = stacked(
        art, paint(calmed(np.maximum(moss - cast, 0)), GREEN), paint(wood, WOOD), paint(bark_moss, GREEN), paint(turf, GREEN),
        paint(ferns(ground, FERNS_AT, 41), GREEN), paint(drifts(ground, DRIFTS), FALLEN),
    )

    return art, shown(ground, heap)


def kit():
    ground = Ground('rubble', SKIP)
    art, seen = picture(ground)

    return dict(rims(RIMS), fill=ground.fill(art), fringe=ground.fringe(art, seen))
