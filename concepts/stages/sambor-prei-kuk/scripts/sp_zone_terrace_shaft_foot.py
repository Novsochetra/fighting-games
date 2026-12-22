"""The foot of the wall the last hoist rises along (sp_zone_terrace_shaft.py): the Gallery's own brick
(sp_layers_east_gallery.py) going on up, its fig's great trunk and roots, and the last lamp the raiders left;
and how the whole wall is brought to its colours.
"""
import numpy as np
from PIL import Image

import sp_art as art
import sp_layers_east_walls as east
import sp_ride_walls as walls
from sp_layers_east import glowing, toned
from sp_layers_east_gallery import drift
from sp_zone_terrace_shaft_bond import RAMPS
from sp_zone_terrace_shaft_door import FLAME

ROWS = 684
# the Gallery's brick is rows of one tile, each this far along from the one above it
TILE_ROWS, TILE_WIDE, SHIFT = 37, 48, 23
# where the wall over it stands on it
TOP = 470
LAMP_ROOM_AT, LAMP = (24, 526), (59, 557)
GALLERY_SHADE, DAY = (34, 42, 46), (168, 212, 232)
COLOURS = 150


def tiles(height):
    rows = height // TILE_ROWS + 1
    laid = east.wall('brick', walls.WIDTH, rows * TILE_ROWS, -SHIFT * rows % TILE_WIDE)

    return np.asarray(laid.convert('RGB'))[rows * TILE_ROWS - height:].astype(float)


def gallery_brick():
    """the Gallery's rows as its own light has them, a little more of it row by row on up"""
    values = tiles(ROWS)
    grey = values.mean(axis=2, keepdims=True)
    up = np.linspace(1, 0, ROWS)[:, None, None]
    away = np.clip(np.abs(np.arange(walls.WIDTH) - 230) / 250, 0, 1)[None, :, None]
    light = (0.45 + 0.4 * up ** 1.3) * (1 - 0.22 * away ** 1.5)
    haze = 0.12 * (1 - up)
    lit = (grey + (values - grey) * 0.66) * light
    # the day over the Gallery is on its brick from where it comes in under the laterite
    day = glowing(walls.opaque(lit * (1 - haze) + np.array(GALLERY_SHADE) * haze), [(178, ROWS, 128, 300)], DAY, 1.15, 0.24, 8)
    out = walls.opaque(np.asarray(day)[..., :3])

    out.alpha_composite(drift(70, 58), LAMP_ROOM_AT)
    long = ROWS - TOP
    trunk = toned(east.column(long + 216).crop((0, 0, 200, long)), 0.6, 0.7)
    out.alpha_composite(trunk, (238, TOP))
    walls.trunks(out, [(121, TOP, long), (337, TOP, long)], 0.62)

    return glowing(walls.opaque(np.asarray(out)[..., :3]), [(*LAMP, 74, 46)], (255, 176, 84), 0.8, 0.1)


def stored(image):
    """the wall in a palette of its own, its greatest part and the Gallery's day at its foot each kept true"""
    lit = np.zeros((image.height, walls.WIDTH), bool)
    lit[-250:] = True
    values = np.asarray(image)
    upper, foot = values.copy(), values.copy()
    upper[lit], foot[~lit] = 0, 0

    # what is small and of its own colour is lost to a palette picked by how much there is of each
    small = [*RAMPS['moss'], *(tone for *_, tone in FLAME)]
    picked = art.palette_of([Image.fromarray(upper, 'RGBA')], COLOURS - 48 - len(small))
    whole = art.onto(Image.fromarray(upper, 'RGBA'), np.vstack([picked, small]))
    whole.alpha_composite(walls.folded(Image.fromarray(foot, 'RGBA'), 48))

    return whole
