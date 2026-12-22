"""What no longer stands straight in the village: what the flood left of a bay of the deck by the yard,
the plank from the yard down to the moored boat."""
import numpy as np

from pd_zone_village_matter import CANE, INK, blank, box, inked, lashing
from pd_zone_village_posts import SILT
from pd_zone_village_water import TIMBER, WEED

ENDS = [(17, 17, 23), (120, 106, 86), (168, 150, 122)]


def splintered(canvas, left, right, top, broken):
    """What is left of a joist: its sound end in the shade of the deck it came out of, the other torn, its
    fibres of uneven length on the side named by `broken`."""
    for down, (level, torn) in enumerate(((4, 3), (3, 0), (2, 2), (1, 4))):
        first, last = (left, right - torn) if broken == 'r' else (left + torn, right)
        box(canvas, first, top + down, last, top + down + 1, TIMBER[level])
        tip = last - 1 if broken == 'r' else first
        canvas[top + down, tip] = (*ENDS[2 if level > 2 else 1], 255)


def mooring_line(canvas, left, top, foot):
    """The raft's line, tied to the torn joist, slack down to the water."""
    lashing(canvas, left, top, 3, 5)
    for y in range(top + 5, foot):
        x = left + 1 + round(2.2 * np.sin(np.pi * (y - top - 5) / (foot - top - 5)))
        canvas[y, x] = (*CANE[3 if y % 3 else 1], 255)
        canvas[y, x + 1] = (*CANE[0], 255)


def far_post(canvas, left, top, rng):
    """The post the next deck still stands on: one round pole down into the water, tied under the boards,
    green as high as the floods have stood."""
    foot = canvas.shape[0]
    for y in range(top, foot):
        for across, level in enumerate((4, 6, 5, 4, 2, 1)):
            worn = (y * 5 + across * 7) % 23 == 0
            canvas[y, left + across] = (*TIMBER[max(0, level - worn - (y < top + 10))], 255)
        canvas[y, left - 1] = canvas[y, left + 6] = (*INK, 255)
    for across in range(6):
        weed = 38 - int(rng.integers(0, 5))
        for y in range(weed, foot):
            canvas[y, left + across] = (*WEED[max(0, 3 - across // 2 - int(rng.random() < 0.4))], 255)
        if across % 3:
            canvas[weed - 2, left + across] = (*SILT, 255)
    lashing(canvas, left - 1, top + 3, 8, 5)


def torn_ends():
    """Where the flood has taken the bay between the yard and the jar stage: the ends of its joists at
    both decks, the raft's line hanging from one, open water between."""
    canvas = blank(62, 66)
    splintered(canvas, 2, 11, 17, 'r')
    splintered(canvas, 43, 52, 18, 'l')
    inked(canvas, 'lrb')
    far_post(canvas, 52, 22, np.random.default_rng(47))
    mooring_line(canvas, 5, 16, 50)

    return canvas


def gangplank():
    """One long board laid from the yard's edge down to the moored boat, bowed by its own weight, a wet
    light along its top."""
    canvas = blank(46, 34)
    for x in range(44):
        share = x / 43
        y = round(28 - 27 * share + 4 * np.sin(np.pi * share))
        for down, level in enumerate((6, 4, 3)):
            canvas[y + down, 1 + x] = (*TIMBER[level - (x % 17 == 5) - (x > 36)], 255)
        if x // 6 % 3 == 1:
            canvas[y, 1 + x] = (*ENDS[2], 255)

    return inked(canvas)


WRECK = {'torn-ends': torn_ends, 'gangplank': gangplank}
