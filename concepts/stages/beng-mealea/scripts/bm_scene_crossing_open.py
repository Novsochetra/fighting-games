"""The open water between the far shore and the raft, two strips of it: `mid`, where the sampan lies and
lotus grows, and `near`, with the low islets. The drowned avenue goes over both. From the dead tree to the
raft's last berth the water is left clear: whoever fights on it is seen against that."""
import numpy as np
from PIL import Image

from bm_scene_crossing_avenue import pair, place
from bm_scene_crossing_islets import islets
from bm_scene_crossing_lotus import lotus_island
from bm_scene_crossing_pads import island
from bm_scene_crossing_parts import aired, clear, lay, strokes
from bm_scene_crossing_sampan import craft
from bm_scene_crossing_things import afloat, reeds, slab
from bm_scene_crossing_water import FINE

MID, NEAR = 1016, 1256
# how each strip lies on the screen: its drift and its shift, as the scene has them
MID_DRIFT, NEAR_DRIFT = (0.58, -200), (0.8, -276)
# the sampan lies here on `mid`, its flow's box this much wider and taller than it
SAMPAN, ROOM = (98, 165), (6, 14)


def ripples(wide, rows, seed, tones, gap, long=(10, 30)):
    """A few level strokes, half a step from the water they lie on, with that seen through between."""
    out = np.zeros((216, wide, 4), np.uint8)
    for i, tone in enumerate(tones):
        for row, start, end in strokes(wide, rows, seed + i * 11, long=long, gap=gap):
            out[row, max(0, start):max(0, end)] = (*FINE[round(tone * 2)], 255)

    return Image.fromarray(out)


def mid():
    out = clear(MID)
    out.alpha_composite(ripples(MID, (158, 178), 31, (3.5, 2.5), (420, 1300)))
    island(out, (196, 160, 262, 169), 4, (4, 7), (0.36, 0.2), 3)
    middle = place(*MID_DRIFT)
    pair(out, middle - 2, 19, 158, (4, 11, 15, False), (1, 11, 11, True), 0.36)
    pair(out, middle, 28, 169, (6, 16, 25, False), (4, 16, 23, False), 0.26)
    island(out, (690, 159, 772, 168), 5, (4, 7), (0.5, 0.36), 2)
    island(out, (850, 160, 990, 174), 6, (4, 9), (0.3, 0.12), 4)
    for x, row in ((872, 168), (900, 172), (948, 170), (984, 174)):
        afloat(out, reeds(1.0, x % 3 == 0), x, row, 0.12, x)

    return out


def near():
    out = clear(NEAR)
    out.alpha_composite(ripples(NEAR, (176, 200), 51, (3, 2), (380, 1200), (14, 40)))
    pair(out, place(*NEAR_DRIFT), 34, 181, (6, 20, 32, False), (2, 20, 20, True), 0.16)
    islets(out)
    island(out, (1000, 174, 1150, 189), 8, (6, 11), (0.1, 0.0), 5)
    for name, x, row in (('lotus-1', 1010, 182), ('lotus-3', 1090, 185)):
        lay(out, aired(lotus_island(name), 0.1), x, row + 12)

    afloat(out, slab(), 1150, 181, 0.05, 5)

    return out


def sampan():
    """The fishers' sampan rides up and down a pixel at its pole."""
    boat, frames = craft(), []
    for beat, dip in enumerate((0, 0, 1, 1)):
        out = clear(boat.width + ROOM[0] * 2, boat.height + ROOM[1])
        frames.append(afloat(out, boat, ROOM[0], boat.height - 1 + dip, 0.08, 4 + beat // 2))

    return frames
