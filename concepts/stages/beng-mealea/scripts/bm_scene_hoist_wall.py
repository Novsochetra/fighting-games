"""The far wall of the hoist's shaft: the heap's own stones, flat and blue with the air in it, the evening coming down
its middle and its edges in the shade of the heap; and what of the temple still stands in it, from the hall up: a false
door the roots have come over, another with its lintel broken, a corbelled passage with a raider's lamp far in, ledges that take the light, and a
gallery's window the evening looks through. Its rows down to 192 are the court's too (bm_scene_sanctuary_shaft.py):
what is new lies under them."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import cropped, lay
from bm_scene_hoist_arch import arch
from bm_scene_hoist_light import in_gloom, painted
from bm_scene_hoist_parts import TALL, carved, pillar, window
from bm_scene_hoist_passage import lamplit, passage
from bm_scene_hoist_spring import grown, spring
from bm_scene_hoist_vault import vault, with_things
from bm_scene_pass_cellar import stone
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import panel, wall

WIDE, LEFT = 280, 176
# the false door: its middle, its top, its foot, half its width at each of its frames
DOOR, DOOR_TOP, DOOR_FOOT, FRAMES = 100, 548, 642, (37, 31, 25, 18)
# the window: its left edge and its top
GALLERY = (160, 214)
# courses that jut out and take the light, the first two under the falling rain (beng-mealea-hoist.js): (left, top, the
# widths of their stones)
LEDGES = ((37, 302, (12, 9)), (36, 418, (9, 14)), (152, 556, (18, 15)), (172, 632, (24, 12)))


def far_wall(sides):
    """Its stones with the light on them, in the far ink: what it was before anything of the temple stood in it."""
    out = rubble(WIDE, TALL, 9, deep=0.24)
    # no lintel and no window here any more, but the stones under them were laid round these
    for thing, x, y in ((carved(), 66, 262), (window(), 150, 388)):
        kept = cropped(out, (x, y, x + thing.width, y + thing.height))
        lay(out, thing, x, y)
        lay(out, kept, x, y)

    lay(out, pillar(), 44, 124)
    out.light = 0.4 + (out.light - 0.42) * 0.5
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    left, right = (edge[:, None] - LEFT for edge in sides)
    beam = np.clip(1.2 - np.abs(x - 118 - y * 0.05) / (52 + y * 0.04), 0, 1) ** 0.8
    shadow = np.clip(1 - np.minimum(x - left, right - x) / 26, 0, 1)
    out.light = out.light * 0.62 + 0.06 + 0.4 * beam * np.interp(y, (0, 200, 400, 560, TALL), (1, 0.72, 0.34, 0.4, 0.7)) - 0.2 * shadow
    out.light = np.clip(out.light * np.interp(y, (0, 40, 110), (0.62, 0.8, 1)), 0, 1)

    return out


def framed(out):
    """The false door: frame in frame, each lit on its left and its top, two leaves that never opened, and its right
    foot gone under the stones."""
    fallen = DOOR_FOOT - 26 + 12 * np.abs(np.sin(np.arange(WIDE) * 0.23)) + np.clip((DOOR + 22 - np.arange(WIDE)) * 1.6, 0, 60)
    grain = noise((WIDE, TALL), (6, 3), 12)
    for i, half in enumerate(FRAMES):
        top = DOOR_TOP + i * 6
        for x in range(DOOR - half, DOOR + half):
            rows = np.arange(top, min(DOOR_FOOT, int(fallen[x])))
            tone = (0.44, 0.34, 0.4, 0.27)[i] + 0.05 * grain[rows, x]
            tone = np.where(x < DOOR - half + 2, 0.66, np.where(x >= DOOR + half - 2, 0.16, tone))
            out.light[rows, x] = np.where(rows < top + 2, 0.7, np.where(rows == top + 5, 0.14, tone))

    for x in (DOOR - 1, DOOR):
        out.light[DOOR_TOP + 24:min(DOOR_FOOT, int(fallen[x])), x] = 0.12 if x < DOOR else 0.56

    for row in range(DOOR_TOP + 32, DOOR_FOOT - 12, 15):
        for x in (DOOR - 10, DOOR + 8):
            if row + 4 < fallen[x]:
                out.light[row:row + 4, x:x + 4], out.light[row, x:x + 3] = 0.36, 0.66

    # the step before it, as far as it is not buried
    stone(out, (DOOR - 44, DOOR_FOOT, DOOR - 16, DOOR_FOOT + 8), 0.46, 7)
    stone(out, (DOOR - 16, DOOR_FOOT, DOOR + 6, DOOR_FOOT + 7), 0.4, 8)
    # the lintel over it, longer than it is wide
    stone(out, (DOOR - 46, DOOR_TOP - 12, DOOR - 4, DOOR_TOP - 1), 0.42, 5)
    stone(out, (DOOR - 4, DOOR_TOP - 12, DOOR + 45, DOOR_TOP - 1), 0.47, 6)


def looked_through(out):
    """A window with its balusters whole, the evening of the court behind them."""
    whole = panel(wall('pass-back', base=0.46), 'pass-back', 'window')
    wide, tall = 46, 68
    frame = cropped(whole, (4, 78, 4 + wide, 78 + tall))
    left, top = GALLERY
    lit = frame.light.copy()
    rows, columns = np.indices(lit.shape)
    sky = np.clip(0.98 - (rows - 6) * 0.007 + 0.07 * noise((wide, tall), (9, 6), 3), 0, 1)
    # a branch across it
    branch = np.abs(rows - 22 + (columns - 12) * 0.35 + 3 * noise((wide, tall), (7, 7), 5)) < 2.6
    lit = np.where(np.isnan(lit), np.where(branch, 0.5, sky), 0.06 + lit * 0.78)
    out.light[top:top + tall, left:left + wide] = lit


def rooted(out):
    """The roots that came down over the door and out of the passage's joints: thin, and as pale as the air lets them."""
    for points, thick, seed in (
        (((68, 520), (74, 548), (66, 580), (72, 612), (62, 646)), (5, 1.4), 3), (((72, 552), (88, 574), (94, 600), (110, 622)), (3, 1), 4),
        (((130, 526), (124, 552), (131, 578), (126, 604)), (3, 1), 5), (((222, 440), (228, 462), (220, 488), (229, 520)), (3, 1), 7), (((164, 446), (158, 470), (165, 496)), (2.4, 1), 8),
    ):
        left, top = max(0, min(x for x, _ in points) - 16), min(y for _, y in points) - 6
        part = cropped(out, (left, top, min(WIDE, max(x for x, _ in points) + 17), max(y for _, y in points) + 8))
        grow(part, [(x - left, y - top) for x, y in points], thick, seed, base=0.62)
        lay(out, part, left, top)


def ledge(out, left, top, widths):
    """What is left of a course that stands out of the wall, no two of its stones as deep or as high."""
    random = np.random.default_rng(left + top)
    bitten = 2.2 * noise((WIDE, 16), (9, 16), left)[0] + 1.2 * noise((WIDE, 16), (4, 16), left + 1)[0]
    for wide in widths:
        high, deep = top + int(random.integers(-1, 3)), int(random.integers(9, 15))
        lean = float(random.uniform(-0.1, 0.1))
        for x in range(left, left + wide):
            drop = round((x - left) * lean)
            foot = high + drop + deep - (3 if x < left + 2 or x > left + wide - 3 else 0) - round(bitten[x])
            rows = np.arange(high + drop, foot)
            share = (rows - rows[0]) / deep
            out.light[rows, x] = 0.56 - 0.24 * share - 0.12 * (x > left + wide - 4) + 0.12 * (x < left + 2)
            out.light[rows[:2], x] = (0.86, 0.7)
            # the shade it throws on what is under it
            out.light[foot, x] = 0.05
            out.light[foot + 1:foot + 5, min(WIDE - 1, x + 2)] *= 0.62

        left += wide


def back(sides):
    out = far_wall(sides)
    for each in LEDGES:
        ledge(out, *each)

    vault(out)
    arch(out)
    framed(out)
    passage(out)
    looked_through(out)
    spring(out)
    rooted(out)
    out.ink[:] = 'far'
    grown(out)

    pixels = np.asarray(with_things(Image.fromarray(painted(out))))

    return lamplit(in_gloom(pixels, left=LEFT, deeper=-0.4))
