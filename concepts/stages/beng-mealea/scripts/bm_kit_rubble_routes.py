"""Where roots run over a wall of blocks: along the joints, as water does, so they kink where two stones
meet, turn round a corner, cross a face only where they must, and slip under a stone and out again."""
import heapq

import numpy as np

from bm_kit_matter import noise
from bm_kit_rubble_roots import knotted, limb

# the way is looked for on every other pixel
STEP = 2
AROUND = ((0, 1, 1), (0, -1, 1), (1, 0, 1), (-1, 0, 1.15), (1, 1, 1.4), (1, -1, 1.4), (-1, 1, 1.6), (-1, -1, 1.6))


def toll(field, seed):
    """What a step costs: little in a joint, more over a small stone, most over a great one's face."""
    size = field['stone'].shape[::-1]
    great = field['stone'] >= field['first']
    price = np.where(field['near'] < 1.6, 1.0, np.where(great, 5.5, 2.6))

    return (price * (1 + 0.5 * noise(size, (9, 9), seed)))[::STEP, ::STEP]


def route(price, start, stop, wrap_down=False):
    """The cheapest way from one place to another, in pixels; a wall wraps sideways, and downward too
    unless the way has to go down all of it."""
    height, width = price.shape
    first, last = ((int(spot[1]) // STEP % height, int(spot[0]) // STEP % width) for spot in (start, stop))
    paid, came, queue = {first: 0.0}, {}, [(0.0, first)]
    while queue:
        cost, here = heapq.heappop(queue)
        if here == last:
            break

        if cost > paid[here]:
            continue

        for down, across, long in AROUND:
            row, column = here[0] + down, (here[1] + across) % width
            if not wrap_down and not 0 <= row < height:
                continue

            there = row % height, column
            total = cost + long * price[there]
            if total < paid.get(there, np.inf):
                paid[there], came[there] = total, here
                heapq.heappush(queue, (total, there))

    way = [last]
    while way[-1] != first:
        way.append(came[way[-1]])

    return unwrapped(np.array(way[::-1], float)[:, ::-1] * STEP + STEP / 2, (width * STEP, height * STEP))


def unwrapped(way, size):
    """Steps that jump from one side of the wall to the other run on past it instead."""
    steps = np.diff(way, axis=0)
    steps = (steps + np.array(size) / 2) % np.array(size) - np.array(size) / 2

    return np.vstack([way[:1], way[0] + np.cumsum(steps, 0)])


def spine_of(way, every=3):
    """The way as a spine, a point for every pixel: its corners stay, its little steps go."""
    knots = np.vstack([way[:1], way[every:-every:every], way[-1:]])
    knots[1:-1] = knots[1:-1] * 0.5 + (knots[:-2] + knots[2:]) * 0.25
    far = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(knots, axis=0).T))])
    at = np.arange(0, far[-1], 0.8)

    return np.column_stack([np.interp(at, far, knots[:, i]) for i in (0, 1)])


def slipped_under(along, field, random, share=0.4):
    """Where a root goes under a stone: a small one that it crosses."""
    crossed = np.unique(field['stone'][~np.isnan(along[..., 0])])
    small = [one for one in crossed if 0 <= one < field['first'] or random.random() < 0.12]
    chosen = [one for one in small if random.random() < share]

    return np.isin(field['stone'], chosen) & (field['near'] > 0.8)


def mossed(along, random, share=0.36, long=30):
    """The stretches of a root that moss has grown over: its upper side, about a third of its length,
    thick in the middle of a stretch and in tufts toward its ends."""
    step, across = np.nan_to_num(along[..., 0], nan=-1), np.nan_to_num(along[..., 1])
    stretches = random.random(int(np.nanmax(along[..., 0])) // long + 2) < share
    inside = np.where(step >= 0, stretches[(step // long).astype(int)], False)
    middle = 1 - np.abs((step % long) / long * 2 - 1) ** 2
    ragged = np.sin(step * 0.95) * 0.35 + np.sin(step * 0.41 + 1) * 0.35

    return inside & (across < middle * 0.9 - 0.45 + ragged)


def barked(tones, along):
    """The bark of a stout root: a bright edge down the side in the light, the other in its own shade, and
    grooves that run along it, broken where it swells."""
    step, across = along[..., 0], along[..., 1]
    groove = np.abs(across - 0.32 * np.sin(step * 0.09)) < 0.17
    whole = np.sin(step * 0.31) + np.sin(step * 0.13 + 1) > -0.7
    out = tones + np.where(across < -0.5, 1.0, 0) - np.where(across > 0.55, 1.0, 0)

    return out - np.where(groove & whole, 1.3, 0)


def swaying(spine, tall, much=4.5, turns=4):
    """A way that goes all down a wall, bent to and fro so none of it hangs like a post. It meets itself
    where the wall comes round."""
    turn = spine[:, 1] / tall * 2 * np.pi

    return spine + np.column_stack([np.sin(turn * turns) * much + np.sin(turn * 2 + 1) * 2.4 - np.sin(1) * 2.4, np.zeros(len(spine))])


def parted(spine, first, last, wide):
    """A second strand that leaves a root at one row, goes round a stone and joins it again at another."""
    mine = spine[(spine[:, 1] >= first) & (spine[:, 1] <= last)]
    share = np.linspace(0, 1, len(mine))

    return mine + np.column_stack([np.sin(share * np.pi) ** 0.8 * wide, np.zeros(len(mine))])


def grown(layers, field, spine, widths, base, random, over=None, bark=False):
    """One root laid into the wall's `layers` of root and of moss, some stones over it and, if it comes
    out from under a block, that block too (`over`)."""
    tones, green = layers
    along = np.full((*tones.shape, 2), np.nan)
    mine = limb(np.full(tones.shape, np.nan), spine, widths if bark else knotted(widths, random), base, len(spine), along)
    mine = barked(mine, along) if bark else mine
    hidden = slipped_under(along, field, random) | (field['stone'] == over)
    seen = ~np.isnan(mine) & ~hidden
    tones[seen], green[seen] = mine[seen], np.nan
    moss = mossed(along, random) & seen
    green[moss] = mine[moss] + 0.2
