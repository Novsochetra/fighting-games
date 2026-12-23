"""The causeway: big squared sandstone, washed blue-grey, on round columns over deep water. One picture of the
road itself: a moulded kerb whose slabs have sunk, lost their lip or grown moss, long blocks under it, brackets
that step out from every column, and clear water between them."""
import numpy as np

from bm_inks import LATERITE, LEAF, MOSS, ODD_STONE, SHADE as SHADES, STONE, WATER
from bm_kit_ashlar import wall_of
from bm_kit_ashlar_courses import courses
from bm_kit_atlas import stacked
from bm_kit_cause_columns import columns
from bm_kit_cause_green import OCHRE, algae, creepers, crumbs, moss
from bm_kit_cause_kerb import beams, kerb
from bm_kit_cause_under import undersides
from bm_kit_grounds import Ground
from bm_kit_grounds_rims import rims
from bm_kit_matter import calmed, paint

ZONE = 'moat'
STONES, ODD, GREEN, VINE, SHADE = STONE[ZONE], ODD_STONE[ZONE], MOSS[ZONE], LEAF[ZONE], SHADES[ZONE]
RED, POOL = LATERITE, WATER['moat']
SKIP = 112

HEIGHTS = (17, 13, 21, 15, 18, 12, 20, 16, 12)
WALL = dict(base=3.1, own=0.45, proud=0.33, light=2.4, wear=0.5)
RIMS = dict(
    top=dict(rows=(6.1, 5), rough=0.9, seed=5, grain=(11, 5)), top_ramp=STONES, stone=STONES,
    stones=((0, 13, 0), (13, 1, 1), (14, 9, 0), (23, 1, 1), (24, 8, 0)),
    tones=dict(l=(5.2, 5, 4.9, 4.7), r=(0.7, 1.2, 1.7, 2)),
    thick=6, cap=dict(l=(5.4, 5, 4.8, 4.6), r=(1.4, 2, 2.6, 3)), cap_ramp=STONES,
)


def picture(ground):
    wall = wall_of(ground.size, 31)
    courses(wall, HEIGHTS, (16, 34), WALL)
    beams(wall, ground, WALL)
    kerb(wall, ground)
    seen, glow = undersides(wall, ground)
    columns(wall, ground)
    tones = calmed(wall.tones)

    odd = crumbs(ground)
    art = paint(tones, STONES)
    ochre = np.isin(wall.names, [wall.names[y - SKIP, ground.at(x)] for x, y in OCHRE])
    art[ochre] = paint(tones + 0.2, ODD)[ochre]
    art = stacked(
        art, paint(glow, POOL), paint(odd['laterite'], RED), paint(odd['earth'], RED), paint(moss(ground, 6), GREEN), paint(algae(ground, seen, 7), GREEN),
        paint(creepers(ground, seen), VINE),
    )

    return art, seen


def kit():
    ground = Ground('cause', SKIP)
    art, seen = picture(ground)

    return dict(rims(RIMS), fill=ground.fill(art), fringe=ground.fringe(art, seen))
