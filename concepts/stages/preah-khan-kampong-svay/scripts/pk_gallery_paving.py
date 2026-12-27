"""The galleries' top course: the painter's worn paving slabs on a carved band of lotus petals, sixteen rows in all.
Every joint of the slabs lies on a cell's edge and the petals are half a cell wide, so a ledge, a step or a
quay always ends in whole stones. What lies on the paving stays inside a cell of its own, or an end would cut it.
"""
from functools import cache

import numpy as np
from PIL import Image

from pk_sheet import PICTURES, clear, keyed, light, onto, palette_of, solid
from pk_sheet_runs import CELL, LIP, over
from pk_sheet_stones import INK, SHADE, SUN, is_dark, mixed

NAME = 'pk-ground-gallery'
SLAB, BAND, PETAL = 8, 8, CELL // 2
DUST = np.array([232.0, 194.0, 134.0])
# a lotus petal half a cell wide, which no halving keeps: the painter's own shape and colours laid again pixel by
# pixel, lit from the right, the tips of a second row between them. `#` a line, `.` the shade behind, then the stone
# from its dusk to its glint
PETALS = {
    'whole': ('sk.#g#.k', 's.#kho#.', 'k#smlho#', '#smmlhoo', '#smkglho', '#smkmokl', '##smmlk#', '########'),
    'open': ('sk.#g#.k', 's.#sho#.', 'k#sk#lo#', '#smkgkho', '#smkhklo', '#smmlmkl', '##smmlk#', '########'),
    'chipped': ('sk.....k', 's..#k#..', 'k.#smlk#', '#smmlhok', '#smkglho', '#smkmokl', '##smmlk#', '########'),
    'worn': ('kk.....k', 'k..#m#..', 'k.#smm#.', '#ssmmll#', '#ssmmmlm', '#ssmmmml', '##ssmmk#', '########'),
}
# broken off along a slant, and the hollow that one has fallen out of. No run gets them by chance: they are put where a
# ledge or a roof has seen the worst of it
LOST = {
    'half': ('sk.....k', 's.#.....', 'k#sk#...', '#smmh#..', '#smkhg#.', '#smkmoh#', '##smmlk#', '########'),
    'gone': ('kk.....k', 'k..##..#', '..####.#', '.######k', '.##kk##k', '.#ksmk#k', '#kssmmk#', '########'),
}
CARVED = ('whole', 'whole', 'whole', 'open', 'whole', 'open', 'chipped', 'worn')
RAMP = {
    '#': (26, 22, 28), '.': (66, 58, 56), 'k': (92, 68, 54), 's': (124, 92, 64), 'm': (168, 126, 84),
    'l': (200, 150, 96), 'o': (224, 154, 80), 'h': (242, 190, 108), 'g': (250, 214, 146),
}


@cache
def native():
    """The whole picture at the painter's own size, folded as `sheet` folds it: twice the game's."""
    values = keyed(np.asarray(Image.open(PICTURES / f'{NAME}-pixel.png').convert('RGB')).astype(float))

    return onto(values, palette_of([values], 40))


def carving(rows):
    return np.array([[[*RAMP[mark], 255] for mark in row] for row in rows], float)


def petals(width, seed, kinds=PETALS, lost=None):
    """Petals side by side, no kind twice running but the whole one, each a tone of its own in slow drifts. `lost`: which
    of them are broken or gone, by their place in the run."""
    random = np.random.default_rng(seed)
    out, before = [], None
    for i in range(width // PETAL):
        kind = before = random.choice([kind for kind in CARVED if kind == 'whole' or kind != before])
        drift = 0.94 + 0.06 * np.sin(4 * np.pi * i * PETAL / width + seed) + random.uniform(-0.06, 0.05)
        art = carving({**kinds, **LOST}[(lost or {}).get(i, kind)])
        stone = light(art) > 80
        art[stone, :3] = np.clip(art[stone, :3] * drift, 0, 255)
        out.append(art)

    return np.concatenate(out, axis=1)


def fitted(part, width, margin=5):
    """A slab as wide as asked: its plainest columns come twice or go, spread out so nothing streaks. No grain is
    moved along a row, as a slab's rows are bands of light."""
    more = width - part.shape[1]
    unlike = np.abs(np.diff(part, axis=1, append=part[:, -1:])).sum((0, 2))
    inner = [x for x in np.argsort(unlike, kind='stable') if margin <= x < part.shape[1] - margin]
    times = np.ones(part.shape[1], int)
    for apart in (3, 2, 1, 1):
        for x in inner:
            if times.sum() == width:
                break
            if (times[max(0, x - apart + 1):x + apart] == 1).all() or apart == 1:
                times[x] = max(0, times[x] + (1 if more > 0 else -1))

    return np.repeat(part, times, axis=1)


def swept(slab, share=0.7):
    """The hot sand the painter blew over some slabs turned to pale dust."""
    hot = (slab[..., 0] - slab[..., 2] > 118) & (light(slab) > 140)

    return mixed(slab, hot, DUST, share)


def slab_of(values, edge, span, width):
    """A slab eight rows tall, the last its line: two of its worn upper edge, its bright arris, its front.
    `edge`: the row the arris is painted on."""
    low, high = span
    rows = [edge - 2, edge - 1, edge, edge + 1, edge + 2, edge + 2, edge + 3]
    part = swept(fitted(values[rows, low:high].copy(), width - 1))
    part[~solid(part)] = [*INK, 255]
    # the grain of the second front row goes along by itself, so the row laid twice is no stripe
    part[5] = np.roll(part[5], 5, axis=0)
    slab = np.zeros((SLAB, width, 4))
    slab[:] = [*INK, 255]
    slab[:SLAB - 1, :-1] = part
    # the joint is a notch in the walk line, never a hole
    slab[0, -1, :3] = slab[0, -2, :3] * 0.5

    return slab


def lit_ends(slab, sun=0.4, shade=0.35):
    """A slab's right end warm and its left one dusky, as every stone's of the wall is."""
    out = slab.copy()
    for x, colour, share in ((-2, SUN, sun), (-3, SUN, sun * 0.4), (0, SHADE, shade), (1, SHADE, shade * 0.4)):
        column = np.zeros(slab.shape[:2], bool)
        column[1:-1, x] = True
        out = mixed(out, column & ~is_dark(out), colour, share)

    return out


def shaded_front(run, share=0.16):
    """The paving's front a little in its own shade, so its upper edge is the one bright line."""
    out = run.copy()
    out[3:SLAB - 1, :, :3] += (SHADE - out[3:SLAB - 1, :, :3]) * share

    return out


def paved(slabs, seed):
    """Slabs over petals: sixteen rows, the walk line the first of them."""
    paving = shaded_front(np.concatenate([lit_ends(slab) for slab in slabs], axis=1))

    return np.concatenate([paving, petals(paving.shape[1], seed)])


def laid_on(things, width):
    """What lies on the paving, two cells tall as a mat is: (picture, the cell it lies in, columns in, how many of its
    rows hang over the edge)."""
    out = clear(LIP * 2, width)
    for art, cell, inside, drop in things:
        if inside + art.shape[1] > CELL:
            raise SystemExit(f'what lies in cell {cell} is {art.shape[1]} wide, {inside} in')
        left, foot = cell * CELL + inside, LIP + drop
        at = np.s_[foot - len(art):foot, left:left + art.shape[1]]
        out[at] = over(out[at], art)

    return out
