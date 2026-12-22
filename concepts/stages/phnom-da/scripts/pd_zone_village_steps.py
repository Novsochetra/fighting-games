"""How one gets from one deck of the village to the next, each way a different one: the headman's stair,
the cook's chopping block, a sawn stump, a forked trunk under a short deck, one long board for a sill.
Each is laid over the ground of its spot, its first row the walk line or, for the trunk, the underside
it carries."""
import numpy as np

from pd_kit_village import top
from pd_zone_village_matter import INK, blank, box
from pd_zone_village_posts import BARE, BARK, FOOT, algae, lit_by, shade
from pd_zone_village_stair import stair, weeds
from pd_zone_village_water import TIMBER

WALK = 16


def bark(canvas, edges, rows, seed):
    """Old bark between the two `edges` of each row: light on its storm side, split into long plates by
    a few furrows that wander, start and stop, each with a lit lip."""
    rng = np.random.default_rng(seed)
    first, last = rows
    furrows = [(share, int(rng.integers(0, 11)), 11 + int(rng.integers(0, 9))) for share in (0.2, 0.44, 0.66, 0.86)]
    for y in range(first, last):
        left, right = edges(y)
        wide = right - left
        for x in range(left, right):
            level = 5.8 - 4.8 * ((x - left) / max(1, wide - 1)) ** 1.1 + rng.uniform(-0.45, 0.45)
            canvas[y, x] = (*BARK[int(np.clip(round(level), 0, 6))], 255)
        for share, start, run in furrows:
            if (y + start) % (run + 5) < run:
                x = left + round(share * (wide - 1) + 1.1 * np.sin((y + start * 3) / 5))
                canvas[y, x] = (*BARK[1 if share < 0.6 else 0], 255)
                canvas[y, min(right - 1, x + 1)] = (*BARK[5 if share < 0.4 else 3 if share < 0.7 else 2], 255)
        canvas[y, max(0, left - 1)] = (*INK, 255)
        canvas[y, min(right, canvas.shape[1] - 1)] = (*INK, 255)


def sawn_top(canvas, left, right, row=0):
    """A trunk's sawn end seen by its edge: a pale line of fresh wood, the bark's lip under it."""
    box(canvas, left, row, right, row + 1, (206, 184, 146))
    box(canvas, left, row + 1, right, row + 3, BARE[2])
    box(canvas, right - 4, row + 1, right, row + 3, BARE[1])
    box(canvas, left, row + 3, right, row + 4, BARK[1])


def chopping_block(deck=48):
    """The cook's block, a round of trunk as high as a step, on the end of the cook's deck, which goes
    on under it to its own post."""
    canvas = blank(16, deck + FOOT)
    boards = top(16, 117)[WALK:]
    canvas[16:16 + len(boards)] = boards
    canvas[23:24] = (*INK, 255)
    bark(canvas, lambda y: (1, 15), (0, 16), 5)
    sawn_top(canvas, 1, 15)
    for x, deep in ((4, 2), (7, 3), (11, 2)):
        box(canvas, x, 0, x + 1, deep, BARE[0])
    canvas[24:32] = (22, 20, 30, 150)
    under = blank(16, deck + FOOT - 32)
    canvas[32:] = algae(shade(under, 18), 5)

    return canvas


def stump(deck=48):
    """An old trunk sawn off for a step, wider than the piles, its roots spreading over the water, a
    long split down its face."""
    height = deck + FOOT

    def edges(y):
        spread = round(5 * max(0, (y - 16) / (height - 16)) ** 1.8)

        return 5 - min(1, spread), 23 + spread

    canvas = blank(30, height)
    bark(canvas, edges, (0, height), 9)
    sawn_top(canvas, 5, 23)
    # it has split down from the saw's cut
    for y in range(4, 27):
        x = 15 + round(1.4 * np.sin(y / 5))
        canvas[y, x] = (*BARK[0], 255)
        canvas[y, x + 1] = (*BARK[0 if y < 13 else 4], 255)
    weeds(canvas, 4, 24, height - FOOT - 3, 6)

    return canvas


def forked(deck=48):
    """The trunk under the short deck, one of its arms out under the boards beside it: the deck lies
    in the fork, tied in."""
    height = deck - 16 + FOOT
    canvas = blank(24, height)
    bark(canvas, lambda y: (13, 21), (0, height), 13)
    for step in range(16):
        x, y = 12 - round(step * 0.62), 15 - step
        for across, level in enumerate((4, 3, 2, 1)):
            canvas[y, x + across] = (*BARK[level + 1], 255)
        canvas[y, x - 1] = (*INK, 255)
        if canvas[y, x + 4, 3] == 0:
            canvas[y, x + 4] = (*INK, 255)
    shade(canvas[:, 4:20], 15, canvas[:, 4:20, 3] > 0)
    weeds(canvas, 13, 8, height - FOOT - 3, 8)
    # the lamp under the jar stage hangs just past the deck's edge
    lit_by(canvas, (35, 3), canvas[..., 3] == 255)

    return canvas


def sill():
    """One long board across the porch's half step, out over the veranda's boards on its left."""
    canvas = blank(20, 11)
    for x in range(20):
        for down, level in enumerate((6, 6, 5, 4, 4, 3, 2)):
            worn = (x * 7 + down * 3) % 19 == 0 or (4 < x < 13 and down == 3)
            canvas[down, x] = (*TIMBER[max(1, level - worn)], 255)
    box(canvas, 0, 0, 1, 7, INK)
    box(canvas, 0, 7, 20, 8, INK)
    canvas[8:10, 4:20] = (22, 20, 30, 130)
    canvas[2:4, 3] = canvas[2:4, 17] = (*TIMBER[1], 255)

    return canvas


STEPS = {'stair-48': stair, 'step-block': chopping_block, 'step-stump': stump, 'step-fork': forked, 'step-sill': sill}
