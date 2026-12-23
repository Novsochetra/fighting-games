"""What stands in the hoist's shaft: the hole the day falls through to the raiders' camp, a pillar, a lintel
and a window caught in the heap, and the roots. Every spot is the shaft's own (620 x 684, its foot on the hall's vault)."""
import numpy as np

from bm_props_bits import beam
from bm_props_lines import grow
from bm_props_matter import Drawing, blank, cropped, lay, tight
from bm_scene_pass_parts import spread, stones_of
from bm_scene_pass_roots import wander
from bm_scene_pass_stone import WEIGHTS, panel, wall
from bm_sets_cut import cut

WIDE, TALL = 620, 684
# the deck stands level with the drifts' floor as the raiders cut in
FLOOR = 477
# where the day comes in over the camp's vault: its middle, its rows and half its width at the sill
BREACH = (62, 590, 671, 32)
# the ledge with the raiders' things, the window with a lamp in it, and every flame
SHELF, WINDOW = (118, 638), (500, 268)
LAMPS = ((126, 455), (458, 470), (164, 602), (527, 330))


def timber(out, start, end, thick, seed, base=0.5):
    left, top = (max(0, int(min(pair)) - 8) for pair in zip(start, end))
    right, foot = (int(max(pair)) + 9 for pair in zip(start, end))
    part = cropped(out, (left, top, min(out.width, right), min(out.height, foot)))
    beam(part, (start[0] - left, start[1] - top), (end[0] - left, end[1] - top), thick, 'new_timber', seed, base=base)

    return lay(out, part, left, top)


# where a prop goes up under the end of each floor
POSTS = (214, 414)


def posts(out):
    """The props under the ends of both floors, down to the hall's cornice, each with a cap the floor lies on."""
    for i, x in enumerate(POSTS):
        timber(out, (x, FLOOR + 9), (x, TALL - 24), 9, 50 + i, base=0.46)
        timber(out, (x - 10, FLOOR + 8), (x + 10, FLOOR + 8), 6, 55 + i, base=0.52)

    return out


def of_stone(sheet, box, gain=1.5):
    """A stone out of the second paintings, as slate."""
    pixels = np.asarray(cut(sheet, box)).astype(float)
    light = pixels[..., :3] @ WEIGHTS / 255
    solid = pixels[..., 3] > 0
    ink = np.where(solid, 'slate', '').astype('U12')

    return Drawing(np.where(solid, np.clip((light - 0.12) * gain, 0.02, 1), np.nan), ink)


def carved():
    """The lotus course of a fallen lintel, whole, wedged between the blocks."""
    return of_stone('heap-props', (109, 154, 236, 202))


def pillar():
    """A pillar of the court, still leaning as it went down."""
    return leaning(of_stone('heap-props', (88, 54, 136, 128), 1.3), 0.42)


def leaning(drawing, lean):
    """The drawing turned over by `lean` (radians), each pixel whole."""
    size = drawing.width + drawing.height // 2, drawing.height + drawing.width // 2
    y, x = np.mgrid[0:size[1], 0:size[0]].astype(float)
    across, down = x - size[0] / 2, y - size[1] / 2
    column = (across * np.cos(lean) + down * np.sin(lean) + drawing.width / 2).round().astype(int)
    row = (down * np.cos(lean) - across * np.sin(lean) + drawing.height / 2).round().astype(int)
    held = (column >= 0) & (column < drawing.width) & (row >= 0) & (row < drawing.height)
    out = blank(*size)
    out.light[held], out.ink[held] = drawing.light[row[held], column[held]], drawing.ink[row[held], column[held]]

    return tight(out)


def window():
    """A window of a gallery the heap has swallowed: somebody put a lamp on its sill."""
    whole = panel(wall('pass-back', base=0.44), 'pass-back', 'niche')
    frame = cropped(whole, (1, 76, 56, 154))
    dark = np.isnan(frame.light)
    frame.ink[dark] = 'slate'
    back = spread(stones_of('pass', base=0.3, bite=0.7), frame.width, frame.height, 60, 20)
    frame.light[dark] = np.nan_to_num(back.light, nan=0.1)[dark]

    return frame


def grown(out, points, thick, seed, base, **look):
    """One root drawn in its own window of the picture, or a picture this tall would take minutes."""
    xs, ys = np.array(points).T
    left, top = max(0, int(xs.min()) - 18), max(0, int(ys.min()) - 6)
    right, foot = min(out.width, int(xs.max()) + 19), min(out.height, int(ys.max()) + 7)
    if right - left < 4 or foot - top < 4:
        return

    part = cropped(out, (left, top, right, foot))
    grow(part, [(x - left, y - top) for x, y in points], thick, seed, base=base, **look)
    lay(out, part, left, top)


# (where it starts, how far down, how thick, how far it sways): the last lie over the first
THICK = (
    ((106, 0), 300, 9, 12), ((212, 0), 236, 6, 6), ((548, 0), 250, 8, 12), ((30, 0), 210, 7, 10), ((404, 0), 170, 4, 6),
    ((178, 0), 268, 12, 12), ((600, 0), 300, 7, 9),
)


def roots(out, seed=4):
    """As thick as a man at the rim, in and out of the blocks, hair by the time they reach the lamps."""
    random = np.random.default_rng(seed)
    for i, ((x, y), down, thick, reach) in enumerate(THICK):
        way = wander(random, x, y - 4, y + down, reach, max(5, down // 42))
        for px, py in way[2:-1]:
            off = random.choice((-1, 1)) * random.uniform(12, 30)
            grown(out, ((px, py), (px + off * 0.6, py + 16), (px + off, py + random.uniform(34, 66))), (max(1.6, thick * 0.35), 1), seed + i * 9, 0.46)

        grown(out, way, (thick, 1.4), seed + i, 0.5 + 0.04 * (i % 2))

    return out
