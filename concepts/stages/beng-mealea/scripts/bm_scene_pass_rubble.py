"""Fallen blocks heaped over any field, out of the stones of the `heap` kit's wall that no walk line crosses:
the great ones first, then smaller ones half behind them wherever there is room. None comes back near itself."""
from dataclasses import dataclass

import numpy as np

from bm_pieces import labelled
from bm_props_matter import Drawing
from bm_scene_pass_parts import grown, stones_of

# the rows of the kit's wall over its walk line's own dressing
ROWS = (2, 148)
CORE, JOINT = 0.33, 0.24
# (at least so many pixels, how much of it may lie behind others, tries for each 1000 pixels of the field)
SIZES = ((420, 0.12, 16), (190, 0.3, 26), (70, 0.4, 40), (24, 0.45, 60))
# a stone may come back this far off, and jut out this far from what holds it
AWAY, JUTS = 190, 11


@dataclass
class Stone:
    name: int
    mask: np.ndarray
    light: np.ndarray
    ink: np.ndarray


def stones(base, bite):
    """The whole stones of the clean band of the wall, cut out one by one."""
    whole = stones_of('heap', base=base, bite=bite)
    even = np.nan_to_num(stones_of('heap', base=0.42).light[slice(*ROWS)])
    labels, count = labelled(even > CORE)
    for _ in range(3):
        for step in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            beside = np.roll(labels, step, (0, 1))
            labels = np.where((labels == 0) & (even > JOINT), beside, labels)

    cut = set(np.unique(np.r_[labels[0], labels[-1], labels[:, 0], labels[:, -1]]))
    light, ink = whole.light[slice(*ROWS)], whole.ink[slice(*ROWS)]
    rows, columns = np.indices(labels.shape)
    order = np.argsort(labels, axis=None, kind='stable')
    starts = np.searchsorted(labels.ravel()[order], np.arange(count + 2))
    out = []
    for name in range(1, count + 1):
        mine = order[starts[name]:starts[name + 1]]
        if name in cut or len(mine) < SIZES[-1][0]:
            continue

        y, x = rows.ravel()[mine], columns.ravel()[mine]
        box = np.s_[y.min():y.max() + 1, x.min():x.max() + 1]
        out.append(Stone(name, labels[box] == name, np.nan_to_num(light[box], nan=0.05), ink[box]))

    return out


def formed(stone, form):
    """The stone as a block and not a patch: its upper left faces in the day, what turns from them in shade, the
    more so the bigger it is."""
    tall, wide = stone.mask.shape
    solid = np.pad(stone.mask, 4)
    toward = np.zeros((tall, wide))
    for step, much in ((1, 0.12), (2, 0.22), (3, 0.2), (4, 0.14)):
        up_left = solid[4 - step:4 - step + tall, 4 - step:4 - step + wide] & solid[4 - step:4 - step + tall, 4:4 + wide]
        down_right = solid[4 + step:4 + step + tall, 4 + step:4 + step + wide] & solid[4 + step:4 + step + tall, 4:4 + wide]
        toward += much * (~up_left) - 0.7 * much * (~down_right)

    size = np.clip((stone.mask.sum() - 60) / 400, 0.12, 1)
    joint = stone.light < 0.14

    return Stone(stone.name, stone.mask, np.where(joint, stone.light, np.clip(stone.light + form * size * toward, 0.06, 1)), stone.ink)


def rubble(width, height, seed, where=None, inside=0.0, base=0.42, bite=1.0, deep=0.1, form=0.0):
    """The field, or as much of it as the mask `where` covers: a stone lies in it by its middle, whole, with at
    least the share `inside` of it over the mask, or it would hang in the air (-1: wherever it likes)."""
    random = np.random.default_rng(seed)
    where = np.ones((height, width), bool) if where is None else where
    out = Drawing(np.where(where, deep, np.nan), np.where(where, 'slate', '').astype('U12'))
    taken, spots = np.zeros((height, width), bool), {}
    near = where
    for _ in range(JUTS):
        near = grown(near)

    known = [formed(stone, form) for stone in stones(base, bite)] if form else stones(base, bite)
    most = np.inf
    for least, hidden, tries in SIZES:
        sort = [stone for stone in known if least <= stone.mask.sum() < most]
        most = least
        for _ in range(round(tries * width * height / 1000)):
            stone = sort[int(random.integers(len(sort)))]
            tall, wide = stone.mask.shape
            top, left = int(random.integers(-tall // 2, height - tall // 3)), int(random.integers(-wide // 2, width - wide // 3))
            middle = np.clip(top + tall // 2, 0, height - 1), np.clip(left + wide // 2, 0, width - 1)
            if where[middle] and not any(abs(y - top) + abs(x - left) < AWAY for y, x in spots.get(stone.name, ())):
                if held(where, near, stone, (top, left)) >= inside and tucked(out, taken, stone, (top, left), hidden):
                    spots.setdefault(stone.name, []).append((top, left))

    return out


def held(where, near, stone, spot):
    """How much of the stone lies over the mask, none if any of it juts out past `near`; what the picture's own
    edge cuts counts as held."""
    rows, columns = (np.clip(np.arange(size) + at, 0, most - 1) for size, at, most in zip(stone.mask.shape, spot, where.shape))

    if not near[np.ix_(rows, columns)][stone.mask].all():
        return -1

    return where[np.ix_(rows, columns)][stone.mask].mean()


def tucked(out, taken, stone, spot, hidden):
    """The stone laid at `spot`, behind whatever is there already, unless too much of it would be."""
    (top, left), (tall, wide) = spot, stone.mask.shape
    rows, columns = slice(max(0, top), min(out.height, top + tall)), slice(max(0, left), min(out.width, left + wide))
    part = np.s_[rows.start - top:rows.stop - top, columns.start - left:columns.stop - left]
    mask, here = stone.mask[part], taken[rows, columns]
    if not mask.any() or (mask & here).sum() > hidden * mask.sum():
        return False

    seen = mask & ~here
    # a line of shade where it goes behind another
    touching = seen & grown(here)
    out.light[rows, columns][seen], out.ink[rows, columns][seen] = stone.light[part][seen], stone.ink[part][seen]
    out.light[rows, columns][touching] = 0.05
    taken[rows, columns] |= seen

    return True


def slope(heights, seed, height=216):
    """Fallen blocks heaped up to `heights`, a row for each column: a block lies there whole or not at all, so
    the heap's own stones make its edge and never a line."""
    width = len(heights)
    rows = np.arange(height)[:, None]
    # the shade between them starts deeper than they do, or it would show over the topmost
    out = rubble(width, height, seed, where=rows > heights[None], inside=0.6, base=0.4, bite=0.95)
    lone = (out.light == 0.1) & (rows < heights[None] + 9)
    out.light[lone], out.ink[lone] = np.nan, ''

    return out
