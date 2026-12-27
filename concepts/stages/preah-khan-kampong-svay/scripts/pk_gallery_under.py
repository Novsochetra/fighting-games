"""What the galleries' ceilings and ledges are seen from below as: a flat stone beam on a thin course, stepped
corbels under it, and the pale roots of a fig.

A corbel stands in the middle of a cell and steps in as fast as the drawer lets a fringe grow from the end of a
run, so wherever a ledge ends its last corbel is whole.
"""
import numpy as np

from pk_gallery_paving import fitted
from pk_sheet import clear, cut, regions, solid
from pk_sheet_runs import CELL, mirrored, over
from pk_sheet_stones import INK, SHADE, SUN, is_dark, mixed

# the fringe's first rows lie over the beam it hangs from, the stones end at the second row, the roots at the third;
# over a low floor the drawer shows the last thirteen rows, which have to be roots alone
ROOT, DEEP, TALL = 5, 24, 37
BARK = np.array([132.0, 88.0, 54.0])
# a corbel's three steps, widest first: how wide each is without its line, and the painter's rows of it
STEPS = ((10, (41, 42, 43)), (8, (46, 46, 47, 48)), (5, (51, 51, 52)))
# the two hanging roots, on the halved sheet
ROOTS = [(134, 40, 150, 65), (222, 40, 235, 65)]


def beam(slab_run, seed, chips=9):
    """A beam eight rows tall from the fronts of the paving: a joint over it, a pale arris, its face, its line, with
    a chip off its lower edge here and there."""
    random = np.random.default_rng(seed)
    width = slab_run.shape[1]
    out = np.zeros((CELL // 2, width, 4))
    out[:] = [*INK, 255]
    out[1:7] = np.roll(slab_run[[2, 3, 4, 5, 3, 4]], 11, axis=1)
    out[1, :, :3] *= 0.92
    foot = np.zeros(out.shape[:2], bool)
    foot[6] = True
    out = mixed(out, foot & ~is_dark(out), SHADE, 0.45)
    for i in range(chips):
        x = int((i + random.uniform(0.1, 0.9)) * width / chips) % (width - 4)
        out[6, x:x + 3] = [*INK, 255]
        out[5, x + 1] = [*INK, 255]

    return out


def step_of(values, span, rows, width):
    """One step of the painter's corbel: the shadow of the step over it on its first row, the sun on its right."""
    low, high = span
    stone = fitted(values[list(rows), low:high].copy(), width, margin=1)
    rock = ~is_dark(stone)
    column = lambda x: rock & (np.arange(width)[None] == x % width)
    out = mixed(stone, column(-1), SUN, 0.45)
    out = mixed(out, column(0), SHADE, 0.45)
    if width < STEPS[0][0]:
        shadow = np.zeros_like(rock)
        shadow[0] = True
        out = mixed(out, shadow, INK, 0.6)

    return out


def corbel(values, spans):
    """The painter's corbel, its steps brought to the sizes that leave it whole at the end of a run. `spans`: the
    columns of its steps on the sheet; fewer of them and it is broken off."""
    out = clear(DEEP - ROOT, CELL)
    y = 0
    for (width, rows), span in zip(STEPS, spans):
        stone = step_of(values, span, rows, width)
        x = (CELL - width) // 2
        out[y:y + len(stone) + 1, x - 1:x + width + 1] = [*INK, 255]
        out[y:y + len(stone), x:x + width] = stone
        y += len(stone) + 1

    return out


def root(values, box, dim=0.84, bark=0.3):
    """A hanging root by itself, line and all, off the stones it is painted before; browner than the painter's, as a
    pale one under a dark ledge looks like a bone."""
    band = cut(values, box)
    pale = solid(band) & (band[..., 0] > 150) & (band[..., 0] - band[..., 2] > 40)
    near = pale.copy()
    for down, across in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        near |= np.roll(pale, (down, across), (0, 1))
    keep = pale | near & is_dark(band) & solid(band)
    left, top, right, low, _ = max(regions(keep, join=1), key=lambda one: one[4])
    alone = np.where(keep[..., None], band, 0)[top:low, left:right]
    alone[..., :3] *= dim

    return mixed(alone, solid(alone) & ~is_dark(alone), BARK, bark)


def fig_roots(picture):
    roots = [root(picture, box) for box in ROOTS]

    return roots + [mirrored(art) for art in roots]


def hung(pieces, width, deep=DEEP):
    """Pieces under a ceiling: (picture, its left column, its first row), the later over the earlier, going round."""
    out = clear(deep, width)
    for art, x, y in pieces:
        rows = min(len(art), deep - y)
        at = np.ix_(np.arange(rows) + y, (np.arange(art.shape[1]) + x) % width)
        out[at] = over(out[at], art[:rows])

    return out


def rooted(strip, art, places):
    """Roots out of a strip's own stones, each as low as the strip lets it hang and never from the air."""
    out = strip.copy()
    for which, x in places:
        own = art[which]
        stem = (x + int(np.flatnonzero(solid(own)[0]).mean())) % strip.shape[1]
        y = min(np.flatnonzero(solid(strip)[:, stem]).max() - 1, len(strip) - len(own))
        at = np.ix_(np.arange(len(own)) + y, (np.arange(own.shape[1]) + x) % strip.shape[1])
        out[at] = over(out[at], own)

    return out
