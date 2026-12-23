"""The raiders' two ways to the hoist's shaft, seen cut open as the heap is, each with a floor of planks that runs on
out over it: on the left a drift they dug, raw rock behind sets of timber; on the right the end of a gallery the heap
had swallowed, its pillars and its lintel still up."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_hoist_parts import FLOOR, POSTS, TALL, WIDE, timber
from bm_scene_pass_cellar import stone
from bm_scene_pass_parts import grown as grown_mask, spread, stones_of
from bm_scene_pass_rubble import rubble

HIGH = 47
# from its blind end to its mouth, where its sets of timber stand
LEFT_DRIFT = dict(blind=54, mouth=208, sets=(98, 150, 201), seed=11)
RIGHT_DRIFT = dict(blind=590, mouth=420, sets=(), pillars=(434, 487, 541), seed=17)
DRIFTS = (LEFT_DRIFT, RIGHT_DRIFT)


def cavity(drift):
    """The inside of a drift: a roof as the pick left it, lower and lower to its blind end."""
    y, x = np.mgrid[0:TALL, 0:WIDE]
    first, last = sorted((drift['blind'], drift['mouth']))
    inward = np.abs(np.arange(WIDE) - drift['blind'])
    # the stones of the heap close its blind end, a course at a time
    high = HIGH * np.clip(inward // 9 * 9 / 40, 0, 1) ** 0.7
    roof = FLOOR - high + 3.4 * noise((WIDE, 16), (14, 16), drift['seed'])[0]

    return (x >= first) & (x < last) & (y >= roof[None]) & (y < FLOOR)


def dug(out, drift):
    """One drift: its back and its roof in the raw heap, a rail of planks for a floor, a set of timber every
    three strides, and boards between the sets to hold the roof."""
    seed, open_air = drift['seed'], cavity(drift)
    y = np.arange(TALL)[:, None]
    back = rubble(WIDE, 60, seed, base=0.36, bite=0.7)
    behind = np.vstack([np.full((FLOOR - 60, WIDE), 0.1), back.light, np.full((TALL - FLOOR, WIDE), 0.1)])
    out.light[open_air] = np.clip(behind * (0.55 + 0.4 * np.clip((y - FLOOR + HIGH) / 14, 0, 1)), 0.05, 0.6)[open_air]
    out.ink[open_air] = 'slate'
    # its edge all round is broken stone, lit where it faces up
    high_enough = np.abs(np.arange(WIDE) - drift['blind'])[None] > 30
    rim = grown_mask(open_air) & ~open_air & ~np.isnan(out.light) & high_enough
    out.light[rim] = np.where(np.roll(open_air, 1, 0), 0.7, 0.05)[rim]

    if not drift['sets']:
        return planks(gallery(out, drift), drift)

    first, last = sorted((drift['sets'][0], drift['sets'][-1]))
    top = FLOOR - HIGH + 6
    for i, board in enumerate(range(first - 6, last - 8, 18)):
        timber(out, (board, top - 5), (board + 16, top - 5 - i % 2), 4, seed + i, base=0.3)

    timber(out, (first - 8, top), (last + 8, top), 7, seed + 20, base=0.5)
    for i, place in enumerate(drift['sets']):
        timber(out, (place, top + 4), (place, FLOOR - 1), 7, seed + 30 + i, base=0.46)
        for side in (-1, 1):
            if first <= place + side * 14 <= last:
                timber(out, (place + side * 4, top + 14), (place + side * 13, top + 4), 4, seed + 40 + i, base=0.36)

    return planks(out, drift)


def gallery(out, drift):
    """Three square pillars under a lintel in long stones, the gallery's own courses behind them."""
    first, last = drift['pillars'][0] - 12, drift['pillars'][-1] + 14
    top = FLOOR - HIGH + 1
    back = spread(stones_of('pass', base=0.3, bite=0.8), last - first, FLOOR - top, first, 40)
    here = np.s_[top:FLOOR, first:last]
    down = np.arange(FLOOR - top)[:, None]
    out.light[here] = np.clip(np.nan_to_num(back.light, nan=0.08) * (0.5 + 0.5 * np.clip((down - 6) / 14, 0, 1)), 0.05, 0.6)
    out.ink[here] = 'slate'
    for i, (left, right) in enumerate(zip((first - 5, 462, 517), (462, 517, last + 5))):
        stone(out, (left, top - 6 + i % 2, right, top + 4), 0.52 - 0.05 * i, drift['seed'] + i)
        out.light[top - 6 + i % 2, left:right - 1] = 0.84

    for i, middle in enumerate(drift['pillars']):
        stone(out, (middle - 7, top + 4, middle + 7, top + 9), 0.5, 30 + i)
        for row, deep in ((top + 9, 13), (top + 22, 14)):
            stone(out, (middle - 5, row, middle + 5, row + deep), 0.52, 40 + i + row)

        stone(out, (middle - 7, FLOOR - 7, middle + 7, FLOOR), 0.48, 50 + i)

    return out


def planks(out, drift):
    """The floor runs on out of the mouth over the shaft on two struts: from here they jump aboard."""
    seaward = 1 if drift['mouth'] > drift['blind'] else -1
    root, tip = drift['mouth'], drift['mouth'] + seaward * 25
    back = drift['blind'] + seaward * 24
    # what carries it goes in under it: the brace runs from the prop's own side out to the end of the planks
    prop = min(POSTS, key=lambda post: abs(post - root)) + seaward * 4
    timber(out, (prop, FLOOR + 31), (tip - seaward * 3, FLOOR + 7), 5, drift['seed'] + 61, base=0.42)
    propped(out, back + seaward * 15, seaward, drift['seed'])
    timber(out, (min(back, tip), FLOOR + 3), (max(back, tip), FLOOR + 3), 7, drift['seed'] + 60, base=0.56)
    for x in range(min(back, tip) + 13, max(back, tip), 14):
        out.light[FLOOR:FLOOR + 7, x] = 0.06

    return let_in(out, back, seaward, drift['seed'])


def propped(out, post, seaward, seed):
    """Its other end stands on a post of its own with a brace."""
    timber(out, (post, FLOOR + 5), (post, FLOOR + 37), 7, seed + 62, base=0.42)
    timber(out, (post + seaward * 3, FLOOR + 28), (post + seaward * 19, FLOOR + 6), 4, seed + 63, base=0.36)


def let_in(out, back, seaward, seed):
    """And is let into the heap between two stones."""
    post = back + seaward * 15
    left = min(back - seaward * 12, back + seaward * 7)
    stone(out, (left, FLOOR - 9, left + 17, FLOOR + 2), 0.5, seed + 64)
    stone(out, (left - 3, FLOOR + 6, left + 15, FLOOR + 17), 0.42, seed + 65)
    stone(out, (post - 9, FLOOR + 37, post + 9, FLOOR + 45), 0.46, seed + 66)

    return out
