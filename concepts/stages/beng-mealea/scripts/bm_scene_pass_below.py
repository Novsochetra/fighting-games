"""What has come to rest in the water under the floors and makes each of its openings its own: a corbelled arch with its other
half in the water, a stair gone under with a baluster on it, a root come down beside the lamp's image. Part of the
gallery's back wall (bm_scene_pass_wall.py), behind the piers the kit draws."""
import numpy as np

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank
from bm_scene_pass_cellar import stone
from bm_scene_pass_parts import LEFT, TALL, WIDE

# squared stones that step out of a pier, (left, top, right, foot, how light), each lot down to the row it meets the water
# on: the half of an arch that held and the one stone left of the other, a pier's bed that has slipped, a tread
SET = (
    (203, ((160, 172, 194, 180, 0.5), (160, 180, 181, 188, 0.44), (160, 188, 173, 196, 0.48), (160, 196, 168, 203, 0.4), (221, 181, 232, 190, 0.42))),
    (213, ((400, 207, 422, 213, 0.6),)),
    (210, ((496, 200, 509, 205, 0.42), (496, 205, 505, 210, 0.5))),
    # what the lamp's block by the squeeze stands on, as far as it is past the floor's end
    (192, ((664, 184, 680, 188, 0.56), (667, 188, 680, 192, 0.42))),
    (211, ((827, 197, 840, 204, 0.46), (831, 204, 840, 211, 0.4))),
    (206, ((864, 180, 877, 189, 0.46), (864, 189, 872, 197, 0.4), (909, 193, 920, 206, 0.44))),
    (207, ((1008, 196, 1022, 207, 0.46),)),
)
# blocks that lie in it on a slant, (middle, its row, how wide, how tall, how far turned, the row it meets the water on)
FALLEN = ((208, 200, 23, 11, -14, 206), (1042, 204, 23, 10, 15, 210), (893, 203, 15, 9, 9, 209))
# the baluster on the drowned stair: from its foot to its head, and its rings by how far along it they are
BALUSTER, RINGS = ((418, 206), (447, 212)), (0.1, 0.3, 0.52, 0.74, 0.92)
# the root by the lamp's image, down the pier's side and along just under the water
ROOT, ROOT_WATER = ((721, 196), (727, 201), (732, 208), (742, 212), (757, 211)), 210


def turned(out, middle, row, size, degrees, seed, light=0.5):
    """One squared block on a slant: its top worn pale, its foot and its right end from the light."""
    turn, (wide, tall) = np.radians(degrees), size
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    x, y = x + LEFT - middle, y - row
    along, across = x * np.cos(turn) + y * np.sin(turn), -x * np.sin(turn) + y * np.cos(turn)
    inside = (np.abs(along) <= wide / 2) & (np.abs(across) <= tall / 2)
    grain = noise((WIDE, TALL), (5, 3), seed)
    tone = light + 0.1 * grain + 0.26 * (across < -tall / 2 + 2) - 0.16 * (across > tall / 2 - 3) - 0.12 * (along > wide / 2 - 3)
    tone = np.where((across > tall / 2 - 1) | (along > wide / 2 - 1), 0.06, tone)
    out.light[inside], out.ink[inside] = np.clip(tone, 0.06, 0.95)[inside], 'slate'


def baluster(out):
    """One of the window's turned bars, whole: it swells between its rings and is lit along its upper side."""
    (x0, y0), (x1, y1) = BALUSTER
    long = np.hypot(x1 - x0, y1 - y0)
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    x, y = x + LEFT - x0, y - y0
    share = (x * (x1 - x0) + y * (y1 - y0)) / long ** 2
    off = (x * (y1 - y0) - y * (x1 - x0)) / long
    ring = np.min([np.abs(share - at) * long for at in RINGS], 0) < 1
    half = 2.1 + 0.7 * np.abs(np.sin(share * 14)) + 0.9 * ring
    inside = (share >= 0) & (share <= 1) & (np.abs(off) <= half)
    tone = 0.56 + 0.34 * np.clip(off / half, -1, 1) + 0.12 * ring - 0.2 * (off < -half + 1)
    out.light[inside], out.ink[inside] = np.clip(tone, 0.08, 0.95)[inside], 'slate'


def lots():
    """Every lot by itself with the row of the water it stands in."""
    for i, (line, stones) in enumerate(SET):
        out = blank(WIDE, TALL)
        for left, top, right, foot, light in stones:
            stone(out, (left - LEFT, top, right - LEFT, foot), light, 300 + i * 11 + top)

        yield out, line

    for middle, row, wide, tall, degrees, line in FALLEN:
        out = blank(WIDE, TALL)
        turned(out, middle, row, (wide, tall), degrees, middle)
        yield out, line

    out = blank(WIDE, TALL)
    baluster(out)
    yield out, 214
    out = blank(WIDE, TALL)
    grow(out, tuple((x - LEFT, y) for x, y in ROOT), (4.6, 2.4), 9, ink='vine', base=0.5)
    yield out, ROOT_WATER


def dry():
    """Where one of them stands out of the water: no light of the water's own lies there."""
    out = np.zeros((TALL, WIDE), bool)
    for part, line in lots():
        out[:line] |= ~np.isnan(part.light[:line])

    return out


def set_in(out, part, line):
    """It, out of the water down to the row `line`; there a pale thread round it, and under that its broken image."""
    solid = ~np.isnan(part.light)
    above = solid & (np.arange(TALL)[:, None] < line)
    # it stands as near as the piers do, so its lines are as dark as theirs
    out.light[above], out.ink[above] = part.light[above], np.where(part.ink[above] == 'slate', 'near', part.ink[above])
    foot = solid[line - 1]
    if line >= TALL or not foot.any():
        return

    for row in range(line + 1, min(TALL, line + 9)):
        if (row - line) % 3 == 2:
            continue

        sway = round(1.5 * np.sin(row * 1.7))
        mirrored = np.roll(part.light[2 * line - row], sway)
        there = np.roll(solid[2 * line - row], sway)
        out.light[row, there], out.ink[row, there] = 0.12 + 0.42 * mirrored[there], 'wet'

    round_it = np.convolve(foot, np.ones(5), 'same') > 0
    out.light[line, round_it], out.ink[line, round_it] = np.where(np.arange(round_it.sum()) % 7 < 5, 0.84, 0.5), 'wet'


def standing(out):
    """All that has come to rest in the water, once every bit of it is drawn."""
    for part, line in lots():
        set_in(out, part, line)

    return out
