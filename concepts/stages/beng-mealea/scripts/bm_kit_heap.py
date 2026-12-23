"""The fallen sanctuary: great blocks and long slabs tumbled at every angle in blue-jade, a quarter of them in
loads of a bluer stone, a few by the lamps warm. One picture of the kit's two roads, the court and the heap he
falls onto: slabs that came to rest level make the floors, dry straw and flat moss lie on them here and there."""
import numpy as np

from bm_inks import MOSS, ODD_STONE, ROOT, SHADE as SHADES, STONE, STRAW, in_light
from bm_kit_atlas import stacked
from bm_kit_fallen import laid_heap, near_spots, shown, subdued
from bm_kit_grounds import Ground
from bm_kit_grounds_rims import rims
from bm_kit_heap_plan import BLUE, PLACED, ROOTS_AT, STRAW_AT, WARM
from bm_kit_blades import straw
from bm_kit_matter import calmed, paint, ramp
from bm_kit_rubble_blocks import block_tones
from bm_kit_rubble_great import great_tones, thrown
from bm_kit_rubble_life import lichen
from bm_kit_rubble_marks import weathered
from bm_kit_rubble_strewn import roots
from bm_kit_turf import mats, shade_under, sheets

ZONE = 'heap'
STONES, ODD, GREEN, SHADE = STONE[ZONE], ODD_STONE[ZONE], MOSS[ZONE], SHADES[ZONE]
WOOD, DRY = in_light(ROOT, ZONE)[:4], in_light(STRAW, ZONE)[:5]
# sandstone that kept its colour, as it looks at the blue hour
SAND = ramp('#122a30', '#253d3d', '#465247', '#6d6c50', '#97885c', '#c2ac76', '#e3d3a0', '#f5edcb')

HEAP = dict(
    slabs=dict(wide=(24, 49), tall=(9, 17), lean=0.03, open=0.6, gap=(4, 11)),
    hung=dict(wide=(17, 30), tall=(13, 20), deep=(3, 12), leans=np.radians((9, 16, 24, -34))),
    great=(100, (14, 30), (8, 15), np.radians((4, 9, 15, 22, 31, 42))),
    behind=(270, (8.5, 15), (6, 10.5), np.radians((0, 8, 16, 27, 40))),
    small=(
        (3000, (6, 10), (4.6, 6.6), np.radians((0, 14, 26, 40))), (3200, (4, 6), (3.2, 4.4), np.radians((0, 14, 26))),
        (1200, (2.4, 3.2), (2.2, 2.6), np.radians((0, 14, 45))),
    ),
)
GRAVEL = dict(base=1.9, own=0.35, round=0.8, rough=0.1, broad=0.4, edge=1.2, joint=0.6, joint_tone=0.2)
FACE = dict(base=3.25, rim=6, own=(-0.65, 0.75), back=0.8)
FATES = ('crack', 'moulding', 'strokes', 'moulding', '', 'crack', 'strokes', '', 'moulding', 'holes')
MARKS = dict(fates=FATES, stains=0.45, pits=70)
SHEET = dict(patch=(80, 46), dry=0.3, light=3.6, runs=(3, 8))
PADS = dict(wide=(9, 26), bare=(30, 52), deep=(0.5, 2.6), light=4.4, falls=1.8)

RIMS = dict(
    top=dict(rows=(6.2, 5.1), rough=0.9, seed=8, grain=(9, 5)), top_ramp=STONES, stone=STONES,
    stones=((0, 6, 3), (7, 4, 2), (12, 7, 3), (20, 5, 2), (27, 3, 3)),
    tones=dict(l=(5, 5, 4.8, 4.3), r=(0.6, 0.6, 0.9, 1.4)), thick=7, cap=dict(l=(4.8, 4.4, 4, 3.6), r=(1, 1.4, 2, 2.4)), cap_ramp=STONES,
)


def stone_tones(heap):
    field = heap.field
    gravel = np.nan_to_num(block_tones(field, GRAVEL, 6)) - thrown(field)
    faces = great_tones(field, {**FACE, 'behind': len(heap.names['behind'])}, 8)
    faces = np.where(heap.mask('hung'), np.minimum(faces - 0.6, 4.6), faces)
    faces = np.where(heap.slivers(), np.minimum(faces, 1.8), faces)
    tones = np.where(np.isnan(faces), np.where(field['near'] < 0.9, 0.2, gravel), faces)

    return subdued(weathered(tones, field, MARKS, 9))


def picture(ground):
    placed = [(ground.at(x), y - ground.skip, *rest) for x, y, *rest in PLACED]
    heap = laid_heap(ground, {**HEAP, 'placed': placed}, 23)
    pads, skins = mats(ground, PADS, 21), sheets(heap, SHEET, 22)
    wood, _, cast = roots(ground, heap.field, ROOTS_AT, 12)
    wood -= 0.6

    tones = stone_tones(heap) + lichen(heap.field, 14, 31) - cast
    tones = calmed(np.maximum(tones - shade_under(pads, 1, 1.2) - shade_under(skins, 1, 1), 0))
    art = paint(tones, STONES)
    for spots, colours in ((BLUE, ODD), (WARM, SAND)):
        mine = near_spots(heap, [(ground.at(x), y - ground.skip, far) for x, y, far in spots])
        art[mine] = paint(tones, colours)[mine]

    art = stacked(
        art, paint(calmed(np.maximum(skins - cast, 0)), GREEN), paint(wood, WOOD), paint(pads, GREEN), paint(straw(ground, STRAW_AT, 5), DRY),
    )

    return art, shown(ground, heap)


def kit():
    ground = Ground('heap')
    art, seen = picture(ground)

    return dict(rims(RIMS), fill=ground.fill(art), fringe=ground.fringe(art, seen))
