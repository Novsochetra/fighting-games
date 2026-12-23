"""The lotus bud that crowns a roof ridge, standing and fallen. One cone, its leaves in tiers that shrink
toward the tip and all point the same way; a leaf is told from the next by a step of light, never by a line."""
import numpy as np

from bm_kit_matter import LIGHT, noise
from bm_props_bars import grooved
from bm_props_matter import blank, put
from bm_props_shapes import ringed, stone, turned
from bm_props_worn import chipped, overgrown, shouldered, stained, sunlit

STEP = 1 / 7
# the leaves of a bud 24 long and 20 wide, the ones behind first: how far aside its root and its tip are,
# where along the bud it starts and ends, half its width
TIERS = tuple((hand * root, hand * tip, start, end, half) for root, tip, start, end, half in (
    (2.8, 3.6, 10, 21, 3), (4.8, 6.6, 4, 16, 3.6), (6, 9, 0, 11, 3.8)) for hand in (1, -1))
ONE_LEAF = ((0, 0, 0, 25, 4),)
# lying down it is seen where the middle leaves of all three tiers show, each over the next
THREE_LEAVES = ((0, 0, 11, 25, 3.4), (0, 0, 4, 18, 4), (0, 0, 0, 11, 4.4))


def on_the_bud(size, foot, scale, lean):
    """How far along the bud each pixel is and how far across it, and which way its light is."""
    turn = np.radians(lean)
    along, across = np.array([np.sin(turn), -np.cos(turn)]), np.array([np.cos(turn), np.sin(turn)])
    y, x = np.mgrid[0:size[1], 0:size[0]]
    left, down = x - foot[0], y - foot[1]

    return (left * along[0] + down * along[1]) / scale, (left * across[0] + down * across[1]) / scale, across @ LIGHT


def leaf_on(light, up, aside, spec, facing):
    """One leaf over what is drawn: its lit rim a step up, its far rim a step down, and what is behind it a
    step darker along its edge."""
    root, tip, start, end, half = spec
    share = np.clip((up - start) / (end - start), 0, 1)
    middle = root + (tip - root) * share
    reach = half * np.interp(share, (0, 0.3, 0.55, 0.8, 1), (0.9, 1, 0.86, 0.52, 0.32))
    off = (aside - middle) * (np.sign(facing) or 1)
    within = (up >= start) & (up <= end)
    inside = within & (np.abs(off) <= reach)
    behind = (up >= start) & (up <= end + 1) & (np.abs(off) <= reach + 1.1) & ~inside
    light = np.where(behind, light - STEP * 1.5, light)
    own = 0.52 + (off / half) * 0.1 + middle * facing * 0.026 + share * 0.1
    own = own + np.where(off > reach - 1.1, STEP, 0) - np.where(off < 1 - reach, STEP * 1.2, 0)

    return np.where(inside, own, light)


def bud(out, foot, middles, scale=1.0, lean=0, seed=3):
    up, aside, facing = on_the_bud((out.width, out.height), foot, scale, lean)
    core = (up >= 0) & (up < 15) & (np.abs(aside) < 8 - up * 0.4)
    light = np.where(core, 0.26, np.nan)
    for spec in (*TIERS, *middles):
        light = leaf_on(light, up, aside, spec, facing)

    rough = noise((max(out.width, 16), max(out.height, 16)), (5, 4), seed)[:out.height, :out.width] * 0.05

    return put(out, ringed(np.clip(light + rough, 0.17, 0.92)), 'stone')


def finial():
    """On its turned stem, one leaf unbroken up the middle of it."""
    out = blank(22, 34)
    stem = grooved(turned([7.6, 6.4, 5, 5.4, 7, 8, 8, 9, 9.4, 9.4], 3, base=0.54))
    put(out, stem, 'stone', 11 - stem.shape[1] // 2, 24)
    bud(out, (10.5, 24.6), ONE_LEAF)
    chipped(out, (1, 33, 3), seed=3)

    return overgrown(sunlit(out, 3, 0.4), (4, 21), (4, 4), 5)


def finial_fallen():
    """On its side where it rolled to rest, the square block that held it still on its foot."""
    out = blank(40, 23)
    bud(out, (12, 11), THREE_LEAVES, 1.08, 98)
    put(out, stone(6, 17, 8, base=0.46, wear=0), 'stone', 7, 4)
    put(out, stone(9, 22, 7, base=0.54, wear=1), 'stone', 0, 1)
    chipped(out, (0, 1, 4), (0, 22, 2), seed=6)
    stained(out, 3, 4, 13, 4, 2)

    return shouldered(sunlit(out, 4, 0.5), 13, 9, 5, deep=1, hang=2, tufts=False)
