"""The gallery's back wall, the whole zone long and standing where the road stands, so its bays, its
broken ends and its light are set to the ground: the hole he fell through, three painted bays, the open
hall, the squeeze, the camp's whole wall, and the hall of the hoist.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_wall.py
"""
import numpy as np

from bm_art import save
from bm_inks import ROOT, in_light
from bm_kit_pass_inks import SLATE, WET
from bm_props_matter import cropped
from bm_scene_pass_air import hazed, sound, topped
from bm_scene_pass_below import standing
from bm_scene_pass_bond import aired_inks, small_stones
from bm_scene_pass_cellar import cellars
from bm_scene_pass_court import AIR
from bm_scene_pass_cracked import cracked
from bm_scene_pass_flooded import undercut
from bm_scene_pass_parts import LEFT, TALL, WIDE, at, broken, canvas, clear, lipped, overscanned, spread
from bm_scene_pass_rained import rained_on
from bm_scene_pass_ring import IN_ZONE, RING_LEFT, RING_TALL, RING_WIDE, hung, ringed
from bm_scene_pass_rubble import slope
from bm_scene_pass_seen import seen_through
from bm_scene_pass_stone import INKS, painted, panel, pilaster, wall

ROAD = 184
SMALL, GREAT = 'pass-back', 'pass-back-b'
FOOT = {SMALL: 180, GREAT: 249}
# (painted wall, what, which, offset, the floor's rise)
BAYS = (
    (GREAT, 'pilaster', 1, 110, 16), (GREAT, 'panel', 'window', 142, 16), (SMALL, 'pilaster', 2, 230, 16),
    (SMALL, 'panel', 'door', 258, 0), (SMALL, 'pilaster', 3, 316, 0), (SMALL, 'panel', 'niche', 342, 0),
    (SMALL, 'pilaster', 2, 398, 0),
    # from the niche to the last lamp the wall is whole and calm, or what stands before it would be lost
    (SMALL, 'pilaster', 3, 684, 0), (SMALL, 'pilaster', 3, 918, 40), (SMALL, 'panel', 'door', 976, 0), (GREAT, 'pilaster', 1, 1032, 0),
)
HALL = (424, 580, 32, 152)
# a root that is as near as the piers, and no paler than they are
VINE = in_light(ROOT, 'pass')[:5]
# where the day falls through both its floors the wall still stands, up to these rows: (from, to, the row)
STANDS = ((458, 472, 150), (472, 489, 141), (489, 505, 147), (505, 522, 151))


def bays(out):
    walls = {name: wall(name) for name in (SMALL, GREAT)}
    for name, kind, which, x, rise in BAYS:
        part = pilaster(walls[name], name, which) if kind == 'pilaster' else panel(walls[name], name, which)
        clean = cropped(part, (0, 0, part.width, FOOT[name]))
        top = ROAD - rise - FOOT[name]
        # a bay's openings are open right through the stones behind it, but a niche's has a back of its own
        clear(out, window_of(clean, x, top))
        if which == 'niche':
            at(out, recess(clean, x), x, top)

        at(out, clean, x, top)

    return out


def recess(part, x):
    """The back of a niche: the wall's own stones in the shade of its frame, darkest under its top."""
    back = spread(small_stones(base=0.3, bite=0.7), part.width, part.height, x, 40)
    open_rows = np.flatnonzero(np.isnan(part.light).any(1))
    down = np.arange(part.height)[:, None] - open_rows[0]
    back.light = np.clip(back.light - 0.14 * (down < 5) - 0.08 * (down < 12), 0, 1)

    return clear(back, ~np.isnan(part.light))


def window_of(part, x, top):
    mask = np.zeros((TALL, WIDE), bool)
    rows = np.arange(part.height) + top
    seen = (rows >= 0) & (rows < TALL)
    mask[rows[seen], x - LEFT:x - LEFT + part.width] = True

    return mask


def heaps():
    """The slope he fell on, and the one behind the hoist."""
    x = np.arange(WIDE) + LEFT
    first = np.interp(x, [-150, -60, 0, 60, 116, 150], [30, 62, 96, 138, 178, 300])
    last = np.interp(x, [1050, 1090, 1130, 1180, 1250], [300, 176, 128, 84, 40])

    return np.minimum(first, last)


def back_wall():
    masonry = small_stones(base=0.42, bite=0.7)
    out = at(canvas(), spread(masonry, 1300, TALL, 40, 0), 0, 0)
    cracked(hazed(sound(bays(out))))

    x, y = np.arange(WIDE)[None] + LEFT, np.arange(TALL)[:, None]
    left, right, top, foot = HALL
    clear(out, (x >= left) & (x < right) & (y >= top) & (y < foot))
    broken(out, lambda row: 122 - row * 0.32, 3, worn=True)
    broken(out, lambda row: 1052 + row * 0.1, 8, side='right')

    for first, last, row in STANDS:
        part = np.s_[row:HALL[3], first - LEFT:last - LEFT]
        out.light[part], out.ink[part] = spread(masonry, last - first, HALL[3] - row, first, 9).light, 'slate'

    lipped(out)
    undercut(cellars(out))
    standing(seen_through(out, spread(masonry, 1300, TALL, 40, 0)))
    at(out, slope(heaps(), 5), LEFT, 0)

    rained_on(out)

    # the string course round the hoist's shaft: its upper half is the ride's, and under it what has let go
    at(out, hung(), IN_ZONE + RING_LEFT, RING_TALL // 2)

    return at(out, cropped(ringed(), (0, RING_TALL // 2, RING_WIDE, RING_TALL)), IN_ZONE + RING_LEFT, 0)


if __name__ == '__main__':
    inks = {**aired_inks(INKS), 'wet': WET, 'air': AIR, 'near': SLATE, 'vine': VINE}
    wall_picture = topped(overscanned(painted(back_wall(), inks)))
    print(save(wall_picture, 'backdrops/beng-mealea/pass-wall.png', most=68))
