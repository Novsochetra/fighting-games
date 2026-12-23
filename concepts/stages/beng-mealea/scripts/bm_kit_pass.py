"""The Passages: the inside of a gallery under its fallen roofs. Big worn blocks of slate-blue, jade and
warm grey stone, darker than the painted wall behind them, under slabs that take the pale light; the
wall and what hangs from it are painted for the zone's own road (bm_kit_road.py), so nothing in them
comes round twice."""
import numpy as np

from bm_inks import ROOT, in_light
from bm_kit_atlas import lay
from bm_kit_matter import paint
from bm_kit_pass_ground import tufts
from bm_kit_pass_hung import strip
from bm_kit_pass_inks import JADE, MOSS, SAND, SHADE, SLATE  # noqa: F401
from bm_kit_pass_plan import PLAN
from bm_kit_pass_rims import rims
from bm_kit_pass_roots import roots
from bm_kit_pass_wall import wall
from bm_kit_road import Road

WET_ROOT = in_light(ROOT, 'pass')
# the road, and a stretch of plain wall past it for whatever is built of this stone elsewhere
WIDTH = 1696
SEED = 5
HANGS = dict(
    inks=SLATE,
    stone=dict(
        base=2.7, own=0.3, damp=0, patch=0.6, light=1.5, low=0.9, joint=0.3, tight=0.2, kinds=(0.7, 0.1, 0.1, 0.1, 0, 0), most=4.4,
    ),
    set_back=1.5, cast=0, apart=(62, 104),
    # the heap that slid and the raiders' beam under it (bm_scene_pass_vault.py)
    held_up=((880, 1008),),
)


def layered(tones, band, ramps):
    """Tones on the ramp each pixel is on."""
    layers = np.stack([paint(tones, colours) for colours in ramps])

    return np.take_along_axis(layers, np.broadcast_to(band, tones.shape)[None, ..., None], 0)[0]


def kit():
    road = Road('pass', WIDTH)
    tones, band, green = wall(road, PLAN, SEED)
    fill = lay(layered(tones, band, (SLATE, JADE, SAND)), paint(green, MOSS))
    fill = lay(fill, paint(tufts((WIDTH, len(fill)), PLAN['tufts'], SEED + 60), WET_ROOT))
    hung = strip(road, fill, HANGS, SEED + 40)
    hung = lay(hung, paint(roots((WIDTH, len(hung)), PLAN['roots'], SEED + 50), WET_ROOT))

    return dict(rims(lambda tones, _: paint(tones, SLATE)), fill=road.laid(fill), fringe=road.laid(hung))
