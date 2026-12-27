"""A strip as the finders of straight cuts look at it: its outlines, its joints and how hard its columns part."""
import numpy as np

from pk_faults_lib import box_sum, runs_of

STEP = 18


def dark_of(light, solid):
    """an outline or a joint: well under the tone of the stones round it"""
    size = 17
    pad = size // 2

    def mean_of(mask):
        tones = box_sum(np.pad(np.where(mask, light, 0), pad), size, size)
        return tones / np.maximum(box_sum(np.pad(mask, pad), size, size), 1)

    stones = solid & (light >= mean_of(solid))
    return solid & (light < 0.62 * mean_of(stones))


def bridged(hits):
    """a run goes on over a single row that is out of line with it"""
    return hits | (np.pad(hits[:-1], ((1, 0), (0, 0))) & np.pad(hits[1:], ((0, 1), (0, 0))))


def upright(hits, shortest):
    for x in np.flatnonzero(hits.any(axis=0)):
        for top, bottom in runs_of(hits[:, x]):
            if bottom - top >= shortest:
                yield int(x), int(top), int(bottom)


def ended_joints(dark, x, rows):
    """how many joints run up to the line from one side, three px and more of them, and are not there on the other"""
    left, right = dark[rows, max(0, x - 2) : x + 1], dark[rows, x + 1 : x + 4]
    before, after = left.all(axis=1), right.all(axis=1)

    def near(side):
        return side | np.roll(side, 1) | np.roll(side, -1)

    ended = (before & ~near(right.any(axis=1))) | (after & ~near(left.any(axis=1)))
    return len(runs_of(ended))


class Picture:
    """a strip with what every finder asks of it: its darks and how far each column is from the next"""

    def __init__(self, rgb, solid, light):
        self.rgb, self.solid, self.light = rgb, solid, light
        self.dark = dark_of(light, solid)
        self.apart = np.abs(rgb[:, 1:] - rgb[:, :-1]).max(axis=2)
        self.both = solid[:, 1:] & solid[:, :-1]

    def turned(self):
        return Picture(self.rgb.transpose(1, 0, 2), self.solid.T, self.light.T)

    def raw(self, x, rows):
        """the rows on which two tones meet with no joint between them, a pale wall's faint ones too"""
        near = self.light[rows, max(0, x - 1) : x + 3].min(axis=1)
        sides = (self.light[rows, max(0, x - 5) : x - 1], self.light[rows, x + 3 : x + 7])
        tones = [side.mean(axis=1) if side.shape[1] else near for side in sides]
        jointed = self.dark[rows, max(0, x - 1) : x + 3].any(axis=1) | (near < 0.86 * np.minimum(*tones))
        return self.both[rows, x] & (self.apart[rows, x] >= STEP) & ~jointed

    def drawn(self, x, rows):
        """whether the line was painted: along a rim's light, a shade, a stone's lip, or a joint close by"""
        width = self.light.shape[1]
        if x < 8 or x > width - 10:
            return True
        across = self.light[rows, x - 8 : x + 10].mean(axis=0)
        if min(across[4:14]) < 0.74 * np.median(across) or self.dark[rows, x - 4 : x + 6].mean(axis=0).max() > 0.5:
            return True
        sides = ((across[7:9], across[2:6]), (across[9:11], across[12:16]))
        return any(not 0.88 < edge.mean() / max(1, inner.mean()) < 1.13 for edge, inner in sides)

    def sharpness(self, x, rows):
        """how much harder the line is than the columns beside it"""
        beside = [each for each in (x - 2, x - 1, x + 1, x + 2) if 0 <= each < self.apart.shape[1]]
        return self.apart[rows, x].mean() / max(4, self.apart[rows][:, beside].mean())
