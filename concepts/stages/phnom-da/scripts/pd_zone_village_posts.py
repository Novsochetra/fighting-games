"""What is laid over the thick posts of the village's decks: the shade under the boards, the green the
last floods left at the water line, and for every third post a trunk with its bark on or a bundle of
bamboo in place of the two sawn stilts. Each is a block wide and starts right under its deck's boards."""
import numpy as np

from pd_zone_village_matter import INK, blank, box, glow_on, lashing
from pd_zone_village_water import WEED

WIDE = 16
# the pictures end this far under the road's own height, where the flood hides them
FOOT = 24
# how thick a deck's boards are
BOARDS = 8
DUSK = (22, 20, 30)
# how dark it is under a deck, by the share of the shade's reach
DUSKS = ((0.24, 150), (0.46, 112), (0.7, 74), (1, 38))
BARK = [(30, 24, 26), (48, 38, 36), (68, 54, 46), (90, 73, 58), (114, 95, 74), (138, 119, 93), (160, 142, 114)]
SILT = (176, 168, 146)
# bamboo that has stood years in the weather: grey gold, a step under the market's fresh poles
OLD = [(46, 38, 34), (76, 64, 50), (106, 92, 70), (136, 120, 90), (164, 148, 112), (190, 176, 140)]
# the edge of wet bark a lamp stands beside, near its flame and farther off
RIM = [(246, 196, 118), (186, 132, 80)]
BARE = [(74, 56, 42), (122, 96, 68), (158, 130, 94)]


def height_under(deck):
    return deck - BOARDS + FOOT


def shade(canvas, reach, only=None):
    """The dusk under a deck, in whole steps, each step's edge ragged so no line shows."""
    for y in range(min(reach + 4, len(canvas))):
        for x in range(WIDE):
            share = (y + (x * 5 % 7) - 3) / reach
            alpha = next((dark for edge, dark in DUSKS if share < edge), 0)
            if alpha == 0:
                continue
            if only is None:
                canvas[y, x] = (*DUSK, alpha)
            elif only[y, x]:
                keep = 1 - alpha / 255
                canvas[y, x, :3] = (canvas[y, x, :3] * keep + np.array(DUSK) * (1 - keep)).round()

    return canvas


def algae(canvas, seed):
    """Green at the water line: a skin of weed as high as the flood stood last, round as the post is,
    running up its grain in streaks; over it a pale line of dried silt."""
    rng = np.random.default_rng(seed)
    foot = len(canvas)
    tide = foot - FOOT - 3
    light = (2, 3, 3, 2, 2, 1, 1, 2, 3, 2, 2, 1, 1, 0)
    for x in range(1, WIDE - 1):
        top = tide - (0, 2, 3, 1, 0, 1, 4, 5, 2, 1, 0, 2, 3, 1)[(x + seed * 3) % 14]
        for y in range(top, foot):
            bare = y < top + 5 and rng.random() < 0.22
            level = light[x - 1] - (rng.random() < 0.25) + (y == top)
            if not bare:
                canvas[y, x] = (*WEED[int(np.clip(level, 0, 3))], 255)
        if x % 3 and rng.random() < 0.8:
            canvas[top - 2, x] = (*SILT, 90)

    return canvas


def lit_by(canvas, spot, solid, reach=36):
    """Lamplight on a post from a lamp beside it at `spot`: gold on its near side, a bright rim down
    the edge that faces the flame."""
    glow_on(canvas, spot, reach, 0.75, only=solid)
    rows, columns = np.nonzero(solid & (canvas[..., :3].max(-1) > 40))
    for y in range(max(0, spot[1] - reach // 2), min(len(canvas), spot[1] + reach // 2 + 1)):
        there = columns[rows == y]
        if len(there):
            x = there.min() if spot[0] < 0 else there.max()
            near = abs(y - spot[1]) < reach // 4
            canvas[y, x] = (*(RIM[0] if near else RIM[1]), 255)


def sawn(deck, seed=1):
    """Over the kit's own two stilts: only the shade and the green."""
    canvas = blank(WIDE, height_under(deck))

    return algae(shade(canvas, max(18, deck // 3)), seed)


def furrows(height, rng):
    """Where the bark splits: four wandering lines down the trunk, never one behind the other."""
    lines = np.zeros((height, 4), int)
    for i, x in enumerate((3, 6, 9, 12)):
        at = float(x)
        for y in range(height):
            at += rng.choice([-0.34, 0, 0, 0.34])
            at = min(max(at, x - 1), x + 1)
            lines[y, i] = round(at)

    return lines


def trunk(deck, seed=2, lamp=None):
    """A whole trunk with its bark on, furrowed down its length, a branch lopped off it and a long
    strip where the bark has gone."""
    rng = np.random.default_rng(seed)
    height = height_under(deck)
    canvas = blank(WIDE, height)
    light = (4, 5, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 0)
    lines = furrows(height, rng)
    for y in range(height):
        for x in range(1, 15):
            level = light[x - 1] - (3 if x in lines[y] else 0) + (1 if x - 1 in lines[y] and x < 10 else 0)
            canvas[y, x] = (*BARK[int(np.clip(level, 0, 6))], 255)
        # a crack across from one furrow to the next, each at a height of its own
        if rng.random() < 0.22:
            left = int(rng.integers(0, 3))
            box(canvas, lines[y, left], y, lines[y, left + 1], y + 1, BARK[max(0, 2 - left)])
    top = height // 2 - 10
    for y in range(top, top + 19):
        half = 0 if y - top in (0, 18) else 1 if y - top in (1, 2, 16, 17) else 2
        for i, x in enumerate(range(6 - half, 7 + half)):
            canvas[y, x] = (*BARE[1 if i == 0 else 2 if i < 3 else 0], 255)
    knot = max(20, height // 3)
    box(canvas, 9, knot, 14, knot + 5, BARK[0])
    box(canvas, 10, knot + 1, 13, knot + 4, BARE[0])
    box(canvas, 10, knot + 1, 12, knot + 3, BARE[1])
    box(canvas, 0, 0, 1, height, INK)
    box(canvas, 15, 0, 16, height, INK)
    shade(canvas, max(14, deck // 3), canvas[..., 3] > 0)
    algae(canvas, seed)
    if lamp:
        lit_by(canvas, lamp, canvas[..., 3] == 255)

    return canvas


def bundle(deck, seed=3):
    """Four bamboos bound into one post, each with its joints at heights of its own, one short of the
    rest and split at its head."""
    height = height_under(deck)
    canvas = blank(WIDE, height)
    canvas[:, 1:15] = (*OLD[0], 255)
    for i, (left, wide, start) in enumerate(((1, 4, 3), (5, 4, 9), (9, 3, 5), (12, 3, 12))):
        levels = (4, 3, 2, 1) if wide == 4 else (3, 2, 1)
        for y in range(height):
            ring = (y + start) % 15
            for across, level in enumerate(levels):
                lit = level - i // 2 + (1 if ring == 1 else 0) - (2 if ring == 0 else 0)
                canvas[y, left + across] = (*OLD[int(np.clip(lit, 0, 5))], 255)
    box(canvas, 9, 0, 12, 9, INK)
    canvas[9, 9:12] = (*OLD[4], 255)
    for top in (20, height - FOOT - 9):
        lashing(canvas, 1, top, 14, 4)
        box(canvas, 1, top + 4, 15, top + 5, OLD[0])
    box(canvas, 0, 0, 1, height, INK)
    box(canvas, 15, 0, 16, height, INK)
    shade(canvas, max(14, deck // 3), canvas[..., 3] > 0)

    return algae(canvas, seed)


POSTS = {
    **{f'post-{deck}': (lambda deck=deck: sawn(deck, deck // 8)) for deck in (32, 48, 56, 64, 80)},
    'post-weed-a': lambda: sawn(80, 13),
    'post-weed-b': lambda: sawn(32, 15),
    # the lamp under the market hangs eighteen columns to its left
    'trunk-64-a': lambda: trunk(64, 9, (-18, 27)),
    'trunk-64-b': lambda: trunk(64, 12),
    'bundle-48': lambda: bundle(48, 10),
    'bundle-80': lambda: bundle(80, 11),
}
