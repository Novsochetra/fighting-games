"""The causeway's kerb in one length and never twice the same: runs of lotus petals between plain
coping stones of their own lengths, a petal knocked out, two broken, one stone tipped forward where the
stair presses on it, its end dropped with the wall under it (`pd_zone_court_bay.py`); and the short ones
over the causeway's pier and the step up to it. Its rows count from the walk line."""
import random

import numpy as np
from PIL import Image

from pd_kit_atlas import lay
from pd_kit_court import LATERITE, MOSS, SAND
from pd_kit_matter import calmed, paint
from pd_zone_court_stone import blank

TALL = 14
SLAB = (6, 5.3, 4.4, 3.1)
GROOVE, FILLET = 0.3, 3.2
# a petal is seven rows: how far its head draws in on each, and its foot
DRAWN_IN = (2, 1, 0, 0, 0, 0, 1)
# [what it is, how wide]: petals, by letter (`petal`), or one plain stone
PAVING = (('chipped', 11), ('rdwr', 32), ('gone', 20), ('whole', 19), ('drcmw', 41), ('tipped', 11), ('sill', 32),
          ('rcdwr', 41), ('lost', 37))
HEAD = (('plain', 6), ('rwd', 20), ('whole', 6))
# the one stone over the step up to it
STEP = (('whole', 16),)
# the column the tower's shade begins on, and how deep it gets
SHADED, DEEPEST = 128, 1.8
# how much duller than its lip the kerb's face is where the sun has it: whoever fights on it has the
# gold water behind their feet
FACE_DOWN = 0.75


def petal(kind, wide, rng):
    """One lotus petal: `r` with its rib, `d` a plain dome, `w` worn nearly flat, `c` its head broken
    off, `g` gone from its socket, `m` a dome that moss has capped."""
    rows, columns = np.mgrid[0:7, 0:wide].astype(float)
    across, down = (columns + 0.5) / wide * 2 - 1, (rows + 0.5) / 3.5 - 1
    tones = 3.2 - across * 0.95 - down * 0.8
    lean = np.array(DRAWN_IN)[:, None]
    inside = (columns >= lean) & (columns < wide - lean)
    rim = inside & ((columns == lean) | (rows == 0)) & (across < 0.35)
    tones[rim] = 5.1
    if kind == 'r':
        rib = wide // 2
        tones[2:6, rib - 1], tones[2:6, rib] = 4.2, 1.9
    if kind == 'w':
        tones = 2.9 - across * 0.35 - down * 0.45
        tones[rim] = 3.8
    if kind == 'c':
        broken = columns + rows * 1.3 > wide * 0.42 + rng.uniform(-0.4, 0.4)
        off = broken & (rows < 4)
        tones[off] = 1.5 - across[off] * 0.4
        tones[broken & (rows == 4)] = 4.2
    if kind == 'g':
        tones = 0.4 + (down + 1) * 0.35
        tones[6], inside = np.full(wide, 2.0), np.ones_like(inside)

    return np.where(inside, tones + np.random.default_rng(rng.randint(0, 999)).normal(0, 0.12, tones.shape), GROOVE)


def run_of(petals, wide, rng):
    """The slab over a row of petals, the groove between, the fillet they stand on."""
    tones = blank(wide, TALL)
    tones[0:4] = np.array(SLAB)[:, None]
    tones[4:12], tones[12] = GROOVE, FILLET
    edges = np.linspace(0, wide, len(petals) + 1).round().astype(int)
    for kind, left, right in zip(petals, edges, edges[1:]):
        tones[5:12, left:right] = petal(kind, right - left, rng)

    return tones


def plain(wide, whole):
    """A coping stone nobody carved: a flat face set a hair back under the slab, or one block with it."""
    tones = blank(wide, TALL)
    tones[0:4] = np.array(SLAB)[:, None]
    tones[4:12] = np.linspace(3.5, 2.5, 8)[:, None] if whole else np.linspace(2.9, 2.2, 8)[:, None]
    tones[4] = 3.4 if whole else 1.1
    tones[12] = 1.8 if whole else FILLET
    tones[1:12, 0] = 5.1
    tones[1:12, -1], tones[2:12, -2] = 0.7, tones[2:12, -2] - 0.7

    return tones


def tipped(tones):
    """The stone the stair presses on, gone down at its right end and leaning out, on a picture as much
    taller: the dark gap it left over it, its lit top slanting, its foot under the line of the others."""
    left, wide = place_of('tipped')
    out = np.vstack([tones, blank(tones.shape[1], SINKS)])
    for x in range(wide):
        down = TIPPED[0] + round(x * TIPPED[1])
        column = out[:, left + x].copy()
        out[:, left + x] = np.roll(column, down)
        out[:down, left + x] = 0.4
        out[down, left + x] = 5.2
    out[0, left + 3:left + wide] = np.nan

    return out


def lost(wide):
    """Nothing: the last of it lies in the flood. The stone before the break ends ragged."""
    tones = blank(wide, TALL)
    for row, left in enumerate(TORN):
        tones[row, :left] = 3.2 - row * 0.12
        tones[row, left - 1] = 1.2

    return tones


def chipped(wide):
    """The first stone, the corner of its lip knocked off, the break pale."""
    tones = plain(wide, False)
    for row, (gone, fresh) in enumerate(((5, 0), (4, 2), (2, 2), (1, 1))):
        tones[row, :gone], tones[row, gone:gone + fresh] = 1.2, 4.4
    tones[4:7, 0] = 2.6

    return tones


# how far a tipped stone is down at its left end, and how much more on each column to its right
TIPPED, SINKS = (2, 0.3), 5
# how much of the slab, of the groove and of the foot is left on each row where the kerb is torn off
TORN = (4, 5, 5, 3, 2, 2, 1, 2, 3, 3, 2, 1, 1, 1)
# the hole's ragged sides under the slab, row by row: how much stone is left at its left and its right
LEFT_OVER, RIGHT_OVER = (1, 1, 2, 3, 4, 3, 2, 3), (3, 2, 2, 1, 2, 4, 5, 5)
# and the row the slab is broken off at over it
SLAB_ENDS = (4, 4, 4, 4, 3, 3, 2, 2, 1, 1, 2, 2, 3, 2, 3, 3, 4, 4, 4, 4)


def gone(wide):
    """A whole panel fallen out: the ends of the slab hang broken over the hole, the bricks behind it
    (`core`) lie bare, the fillet under them chewed."""
    tones = blank(wide, TALL)
    tones[0:4] = np.array(SLAB)[:, None]
    for column, foot in enumerate(SLAB_ENDS):
        tones[foot:4, column] = np.nan
        if foot < 4:
            tones[foot - 1, column] = 1.9
    for row, (left, right) in enumerate(zip(LEFT_OVER, RIGHT_OVER), 4):
        tones[row, :left], tones[row, wide - right:] = 3.1, 2.7
        tones[row, left - 1], tones[row, wide - right] = 1.7, 4.6
    tones[12] = FILLET
    tones[12, 5:9], tones[12, 13:15] = np.nan, np.nan

    return tones


# the bricks in the hole: each course's first row, and where its joints are
BRICKS = ((2, (6, 14)), (5, (3, 10, 17)), (8, (7, 14)), (11, (4, 11, 18)))


def core(wide, left, width):
    """What the panel hid, on the whole kerb's length: small bricks in the shade of the slab, the
    lower ones out in the sun."""
    tones = np.full((TALL, width), np.nan)
    hole = np.full((TALL, wide), 1.0)
    rng = random.Random(12)
    for first, joints in BRICKS:
        edges = (0, *joints, wide)
        for start, end in zip(edges, edges[1:]):
            base = 2.1 + first * 0.16 + rng.uniform(-0.5, 0.5)
            hole[first:first + 2, start + 1:end] = base
            hole[first, start + 1:end] += 0.9
    hole[:4] -= 0.8
    tones[1:13, left:left + wide] = hole[1:13]

    return tones


def sill(wide):
    """The stone over the stair to the water, its lip hollowed by feet."""
    tones = plain(wide, True)
    middle = slice(wide // 2 - 9, wide // 2 + 8)
    tones[0, middle], tones[1, middle] = 1.5, 5.6
    tones[1, wide // 2 - 4:wide // 2 + 4], tones[2, wide // 2 - 4:wide // 2 + 4] = 1.5, 5.6

    return tones


def pocked(tones, rng):
    """Pits and a hairline: sandstone that has stood in the rain for a thousand years."""
    wide = tones.shape[1]
    for _ in range(max(1, wide // 7)):
        x, y = rng.randrange(2, wide - 3), rng.randrange(6, 11)
        tones[y, x:x + rng.choice((1, 2))] -= 1.3
        tones[y + 1, x] += 0.7

    return tones


MAKE = {'plain': lambda wide, rng: pocked(plain(wide, False), rng), 'whole': lambda wide, rng: pocked(plain(wide, True), rng),
        'lost': lambda wide, rng: lost(wide), 'sill': lambda wide, rng: pocked(sill(wide), rng),
        'tipped': lambda wide, rng: pocked(plain(wide, True), rng), 'chipped': lambda wide, rng: pocked(chipped(wide), rng),
        'gone': lambda wide, rng: gone(wide)}


def laid(lengths, seed):
    rng = random.Random(seed)
    tones = np.concatenate([MAKE[name](wide, rng) if name in MAKE else run_of(name, wide, rng) for name, wide in lengths], 1)
    wear = np.random.default_rng(seed).normal(0, 0.2, (4, tones.shape[1]))
    tones[0:4] += wear
    tones[2:12] -= FACE_DOWN
    # the slab's own joints
    x = rng.randint(14, 22)
    while x < tones.shape[1] - 8:
        tones[1:4, x] = np.where(np.isnan(tones[1:4, x]), np.nan, 1.7)
        x += rng.randint(23, 44)

    return tones


def growth(width, heads, seed):
    """Moss over the lip: [column, how wide, how long], each longest off its middle and ending in strands."""
    rng = random.Random(seed)
    green = np.full((TALL, width), np.nan)
    for left, wide, long in heads:
        thick = rng.uniform(0.25, 0.6)
        for i in range(wide):
            down = long * (1 - abs(i / wide - thick) / max(thick, 1 - thick)) + rng.choice((-1, 0, 0, 1, 2))
            for y in range(max(1, round(down))):
                if y < TALL and not (y > down * 0.6 and rng.random() < 0.35):
                    green[y, left + i] = 3.6 - y / max(down, 1) * 2.2 + rng.uniform(-0.4, 0.4)

    return green


def place_of(kind):
    before = 0
    for name, wide in PAVING:
        if name == kind:
            return before, wide

        before += wide


def paving():
    tones = laid(PAVING, 41)
    width = tones.shape[1]
    tones -= np.clip((np.arange(width) - SHADED) / (width - SHADED), 0, 1) * DEEPEST
    green = growth(width, ((57, 17, 6), (70, 9, 11), (114, 9, 5), (134, 6, 10), (196, 7, 4)), 6)
    green -= np.clip((np.arange(width) - SHADED) / (width - SHADED), 0, 1) * 1.4

    left, wide = place_of('gone')
    behind = np.vstack([core(wide, left, width), blank(width, SINKS)])
    stone = lay(paint(behind, LATERITE), paint(calmed(tipped(tones)), SAND))

    return Image.fromarray(lay(stone, paint(np.vstack([green, blank(width, SINKS)]), MOSS)))


def short(lengths, seed, heads):
    tones = laid(lengths, seed)
    tones[(0, 12), 0] = np.nan
    tones[(0, 12), -1] = np.nan

    return Image.fromarray(lay(paint(calmed(tones), SAND), paint(growth(tones.shape[1], heads, 4), MOSS)))


def band(width=32):
    """The paving's own slab going on across the pier's face, a course that ties the two together."""
    tones = blank(width, 6)
    tones[0:4] = np.array(SLAB)[:, None] + np.random.default_rng(8).normal(0, 0.25, (4, width))
    tones[1:4, 19], tones[4] = 1.7, 0.8
    tones[4, ::5] = np.nan

    return Image.fromarray(paint(calmed(tones), SAND))


def fallen_panel(size=(24, 24), leans=28):
    """The panel that is gone, tipped on its corner where it dropped: three petals under their slab. It
    goes on down under the lowest water."""
    whole = run_of('drd', 18, random.Random(3)) - 1.1
    whole[:, 0], whole[0:4, -1] = 4.2, 1.2
    height, width = size
    along, down = np.cos(np.radians(leans)), np.sin(np.radians(leans))
    tones = blank(width, height)
    for y, x in np.ndindex(height, width):
        across = round((x - width / 2) * along - (y - 10) * down + 9)
        deep = round((x - width / 2) * down + (y - 10) * along + 6)
        if 0 <= across < whole.shape[1] and 0 <= deep < whole.shape[0]:
            tones[y, x] = whole[deep, across]

    return paint(calmed(tones), SAND)


def long_kerb():
    return {'court-kerb-paving': paving(), 'court-kerb-head': short(HEAD, 17, ((1, 9, 6), (24, 5, 11))),
            'court-kerb-step': short(STEP, 5, ((2, 7, 4),)), 'court-band': band()}
