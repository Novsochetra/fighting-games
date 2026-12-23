"""Packs stones into a field that wraps both ways: the biggest first, each where it touches most of
what lies there already, so great ones lean on each other and small ones jam the holes between."""
import numpy as np


class Field:
    """`labels` is the stone each pixel belongs to (-1 for a gap); the rest is that stone's own."""

    def __init__(self, size):
        width, height = size
        self.labels = np.full((height, width), -1)
        self.deep, self.lit = np.zeros((height, width)), np.zeros((height, width))
        self.along, self.into = np.zeros((height, width)), np.zeros((height, width))
        self.kinds = []

    @property
    def count(self):
        return len(self.kinds)

    @property
    def size(self):
        return self.labels.shape[::-1]

    def put(self, shape, spot, kind=''):
        """`spot` is the row and the column of the stone's middle. A later one covers an earlier."""
        rows, columns = np.nonzero(shape.mask)
        half = shape.deep.shape[0] // 2
        height, width = self.labels.shape
        into = (rows + spot[0] - half) % height, (columns + spot[1] - half) % width
        self.labels[into] = self.count
        for name in ('deep', 'lit', 'along', 'into'):
            getattr(self, name)[into] = getattr(shape, name)[rows, columns]

        self.kinds.append(kind)


def near_to(field, kind, reach):
    """1 beside the stones of a kind, 0 far from them: small ones jam in round the great."""
    height, width = field.labels.shape
    mine = np.isin(field.labels, [i for i, one in enumerate(field.kinds) if one == kind])
    out, at = np.zeros((height, width)), mine
    for step in range(reach):
        at = grown(at)
        out = np.where(at & (out == 0), 1 - step / reach, out)

    return out


def grown(mask, by=1):
    out = mask.copy()
    for _ in range(by):
        out = out | np.roll(out, 1, 0) | np.roll(out, -1, 0) | np.roll(out, 1, 1) | np.roll(out, -1, 1)

    return out


def spread(mask, size):
    """A small picture on a whole field, its middle on the field's first pixel, as waves."""
    width, height = size
    out = np.zeros((height, width))
    rows, columns = np.nonzero(mask)
    half = mask.shape[0] // 2
    np.add.at(out, ((rows - half) % height, (columns - half) % width), 1)

    return np.conj(np.fft.rfft2(out))


def readied(shapes, size, gap):
    """Each shape with what must stay free round it and the ring where a touch counts."""
    out = []
    for shape in shapes:
        kept = grown(np.pad(shape.mask, 2), gap)
        ring = grown(kept, 2) & ~kept
        out.append((shape, spread(kept, size), spread(ring, size) / max(1, ring.sum())))

    return out


def closeness(size, random, reach):
    """1 round a spot taken at random, 0 far from it: where the next stone would like to lie."""
    width, height = size
    x, y = random.uniform(0, width), random.uniform(0, height)
    across = (np.arange(width) - x + width / 2) % width - width / 2
    down = (np.arange(height) - y + height / 2) % height - height / 2

    return np.exp(-(across[None] ** 2 + down[:, None] ** 2) / reach ** 2)


def fill_with(field, shapes, count, seed, gap=1, kind='', blocked=None, pull=0, reach=40):
    """Up to `count` stones out of `shapes`, taken in turn, near one spot and then another, wherever
    one still finds room. Nothing lies on `blocked`; `pull` is where they would sooner lie."""
    random = np.random.default_rng(seed)
    size, shape_of = field.size, field.labels.shape
    ready = readied(shapes, size, gap)
    waves = lambda mask: np.fft.rfft2(mask.astype(np.float32))
    shut = 0 if blocked is None else waves(blocked)
    misses = 0
    for i in range(count):
        shape, kept, ring = ready[i % len(ready)]
        laid = waves(field.labels >= 0)
        over, touch = np.fft.irfft2(np.stack([(laid + shut) * kept, laid * ring]), shape_of)
        score = np.where(over < 0.5, touch + closeness(size, random, reach) + pull, -99)
        best = score.argmax()
        if score.flat[best] > -99:
            field.put(shape, np.unravel_index(best, score.shape), kind)
            misses = 0
        elif (misses := misses + 1) > len(ready):
            break

    return field
