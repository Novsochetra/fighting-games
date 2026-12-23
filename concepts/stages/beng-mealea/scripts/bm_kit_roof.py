"""The Gallery Roofs: a stone vault carved like a tiled roof. Long courses of ribs run down from a ridge
of capping stones to an eave of lotus buds, amber where the sun rakes the top, grey-brown and then blue
down the slope; corbels and dry roots hang under it. All of it is painted for the zone's own road
(bm_kit_road.py): no stone of it comes round twice, and no opening cuts one."""
import numpy as np

import bm_kit_roof_plan as plan
from bm_inks import LEAF, ROOT, in_light
from bm_kit_atlas import lay
from bm_kit_matter import paint
from bm_kit_pass_hung import strip
from bm_kit_pass_rims import END, rims
from bm_kit_pass_roots import roots
from bm_kit_road import Road
from bm_kit_roof_blocks import with_ends
from bm_kit_roof_growth import dry_grass
from bm_kit_roof_light import BLUE, BROWN, COOL, GOLD, SHADE, SUNNY, WARM, painted  # noqa: F401
from bm_kit_roof_wall import wall

DRY_ROOT, DRY_GRASS = in_light(ROOT, 'roof'), LEAF['roof']
WIDTH = 1536
SEED = 3
HANGS = dict(
    inks=BLUE,
    stone=dict(
        base=2.6, own=0.3, damp=0, patch=0.6, light=1.5, low=0.9, joint=0.3, tight=0.2, kinds=(0.7, 0.1, 0.1, 0.1, 0, 0), most=4.2,
    ),
    set_back=1.4, cast=2, apart=(58, 96),
)


def lit(tones, part):
    """A rim on the ramps the wall behind it is on: gold along the ridge, brown on an arris the sun finds."""
    rows, columns = np.indices(tones.shape)
    band = dict(
        light=np.full(tones.shape, SUNNY), soffit=np.full(tones.shape, COOL), ledge=np.where(rows < 5, SUNNY, WARM),
        side=np.where(columns == 0, WARM, COOL), corner=np.where(rows < END - 3, SUNNY, WARM),
    )

    return painted(tones, band[part])


def kit():
    road = Road('roof', WIDTH)
    fill = lay(painted(*wall(road, SEED)), paint(dry_grass((WIDTH, 256), plan.GRASS, SEED + 40), DRY_GRASS))
    hung = strip(road, fill, HANGS, SEED + 50)
    hung = lay(hung, paint(roots((WIDTH, len(hung)), plan.ROOTS, SEED + 60), DRY_ROOT))

    return dict(with_ends(rims(lit), lit), fill=road.laid(fill), fringe=road.laid(hung))
