"""The far side of the causeway, seen under its deck and through its vaults (`moat-under`, drift 0.92): a dark
hazy beam and the row of columns that carries it, one broken off, one leaning, each in the still water under it."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp

DRIFT, TALL, WIDE = 0.92, 216, 1480
SHADE = ramp('#417f86', '#4f9094', '#62a19f', '#79b3a9', '#97c5b2')
BEAM = ramp('#2f6a73', '#3a7880', '#4a898e')
# their feet in the wet, and what the lamp in the camp's bay (its row) does to the one beside it
WET = ramp('#3d7a6a', '#4b8a70', '#5f9c78', '#7bb082', '#9cc48f')
AMBER, LAMP = np.array([(255, 214, 128), (236, 206, 150)]), 160
LINE = 194
# (from, to, underside), in columns of the road; between them the causeway is broken on this side too
RUNS = ((3.2, 9.6, 10), (14.4, 20.4, 12), (28.6, 40.4, 30), (47.4, 50, 6), (50.6, 56, 30))
# where its columns stand, never under the near row's: (column of the road, its width, what became of it)
STAND = (
    (4.1, 11, ''), (6.6, 10, ''), (8.7, 11, 'broken'), (15.4, 10, ''), (17.8, 11, 'leaning'), (31.6, 12, ''), (34.3, 9, ''),
    (39.6, 9, 'leaning'), (48.4, 10, ''), (53.5, 11, 'lamplit'), (55.4, 9, ''),
)


def along(column):
    """Where a column of the road lies on this layer as it passes the middle of the screen."""
    return round((300 + 4 + column * 16) * DRIFT + 192 * (1 - DRIFT))


def drums(top, seed):
    """The rows its drums meet on, none closer than a hand."""
    return top + np.cumsum(np.random.default_rng(seed).integers(9, 14, 6))


def shaft(out, spot, size, lean, seed):
    """A column from its head down to the water: drums with a dark joint and a lit edge under it, light on its left,
    its foot green where the water has been."""
    (left, top), wide = spot, size
    joints = drums(top, seed)
    pale = np.random.default_rng(seed + 1).random(10) < 0.4
    for y in range(top, LINE + 1):
        drum = int(np.searchsorted(joints, y, 'right'))
        push = round((LINE - y) * lean)
        mossy = LINE - y < 7 + (np.arange(wide) * 5 + seed) % 4
        for x in range(wide):
            tone = 4 if x == 1 else 3 if x < wide * 0.4 else 2 if x < wide * 0.75 else 1
            tone = 0 if x == wide - 1 or y in joints else min(4, tone + (pale[drum] and x > wide * 0.4) + (y - 1 in joints))
            out[y, left + x + push] = (*(WET if mossy[x] else SHADE)[tone], 255)


def warmed(out, spot, wide):
    """The side of a column that looks at the lamp in its bay, two steps of it down to where the light ends."""
    left, top = spot
    for y in range(top, min(LINE, top + 34)):
        for x in range(wide - 1):
            near = np.hypot((x + 9) / 15, (y - LAMP) / 19)
            if near < 1:
                was = out[y, left + x, :3].astype(int)
                out[y, left + x, :3] = was * 0.6 + AMBER[0 if near < 0.78 else 1] * 0.4


def reflected(out, left, wide, seed):
    """Its reflection, in dashes that break up toward the viewer."""
    grain = noise((WIDE, 64), (9, 1.4), seed)
    for row in range(LINE + 1, TALL):
        on = np.arange(left - 2, left + wide + 2)
        kept = grain[row % 64, on] > -0.35 + (row - LINE) / 22
        out[row, on[kept]] = (*SHADE[1], 255)


def head(out, left, top, wide):
    for row, (over, tone) in enumerate(((3, 3), (3, 2), (2, 0), (1, 2))):
        out[top + row, left - over:left + wide + over] = (*SHADE[tone], 255)


def beam(out, left, right, foot):
    """Its long blocks from the side, their feet at three heights, a joint between two."""
    random, at = np.random.default_rng(left), left
    while at < right:
        wide = min(int(random.integers(16, 34)), right - at)
        deep = foot + int(random.integers(0, 3))
        out[foot - 11:deep, at:at + wide] = (*BEAM[int(random.integers(0, 2))], 255)
        out[deep, at:at + wide - 1] = (*BEAM[2], 255)
        out[foot - 11:deep, at + wide - 1] = (*BEAM[0], 255)
        at += wide


def shadow(out, left, right, seed):
    """The deck's shade on the water, broken into dashes that thin out toward the light on both sides."""
    x = np.arange(left, right)
    edge = np.clip(np.minimum(x - left, right - 1 - x) / 26, 0, 1)
    grain = noise((WIDE, 64), (21, 1.7), seed)
    for row in range(188, TALL):
        cover = edge * np.clip((row - 184) / 14, 0, 1) + grain[row % 64, left:right] * 0.55
        on = (cover > 0.8) & (out[row, left:right, 3] == 0)
        out[row, left:right][on] = (*SHADE[1 if row > 194 else 2], 255)


def under():
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    foot_at = lambda column: next(184 - under for start, end, under in RUNS if start <= column <= end)
    for i, (at, wide, fate) in enumerate(STAND):
        left, top = along(at), foot_at(at) + 1
        if fate == 'broken':
            top += 9 if top > 170 else 16
        else:
            head(out, left, top, wide)
            top += 4

        reflected(out, left, wide, 70 + i)
        shaft(out, (left, top), wide, 0.12 if fate == 'leaning' else 0, i * 7)
        if fate == 'lamplit':
            warmed(out, (left, top), wide)

    for i, (start, end, underside) in enumerate(RUNS):
        beam(out, along(start), along(end), 184 - underside)
        shadow(out, along(start) - 10, along(end) + 10, 5 + i)

    return Image.fromarray(out)
