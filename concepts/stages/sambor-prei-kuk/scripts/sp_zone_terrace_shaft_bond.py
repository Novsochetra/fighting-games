"""The wall the last hoist rises along (sp_zone_terrace_shaft.py), laid one brick at a time: each kind of masonry has a
ramp of ten tones from teal shade through its own clay to full day, and every pixel is a step of it, so light and
shade are laid as steps and the wall stays a few clean colours. Rows count down from the shaft's top.
"""
from dataclasses import dataclass

import numpy as np

WIDTH, ROWS = 384, 684


def ramp(tones):
    return [tuple(int(tone[i:i + 2], 16) for i in (0, 2, 4)) for tone in tones.split()]


RAMPS = {
    'fine': ramp('18242c 212f37 353a3c 513f3b 6f4a3d 8c5a43 a86f4e c08a5e d8aa78 ecce9c'),
    'red': ramp('18242c 232e35 3b3436 573a36 763f35 93503d ad6547 c48058 daa376 eec898'),
    'laterite': ramp('18242c 252e33 383434 4d3d38 624840 785648 8f6a56 a88568 c4a482 dcc4a0'),
    'core': ramp('16222a 1c2b33 243640 2e434b 3b5358 4b6465 5f7770 798c80 98a692 b8bea4'),
    'pale': ramp('1c2c34 2c3f48 42545c 5c696c 7a817a 989786 b6aa8f d0c09d e7d6b1 f9edcb'),
    'plaster': ramp('28343a 40494a 605c52 837964 a4967a c0ae8b d6c39c e6d5b0 f1e3c2 faf2da'),
    'ochre': ramp('22303a 2f3a40 4a4040 684a40 865442 a26546 bc7c50 cf9660 e0b27c eecb9a'),
    'moss': ramp('1a2a2c 22342f 2e4034 3d4c36 505c3a 66703f 7e8448 989a58 b0ae70 c8c48c'),
}
KINDS = {name: i for i, name in enumerate(RAMPS)}


@dataclass
class Bond:
    """How one kind of wall is laid: its course's height and its bricks' lengths, the lowest and the highest of each,
    how unlike each other they were fired, and how open their pores are."""
    kind: str
    tall: tuple
    long: tuple
    uneven: float = 0.5
    pores: float = 0.03


class Shaft:
    def __init__(self, light, seed=1):
        self.step = np.zeros((ROWS, WIDTH))
        self.kind = np.zeros((ROWS, WIDTH), int)
        self.solid = np.zeros((ROWS, WIDTH), bool)
        self.flat = np.zeros((ROWS, WIDTH, 4), np.uint8)
        self.light, self.rng = light, np.random.default_rng(seed)

    def put(self, x, y, step, kind=None):
        if 0 <= x < WIDTH and 0 <= y < ROWS:
            self.step[y, x] = step
            self.solid[y, x] = True
            self.flat[y, x, 3] = 0
            if kind:
                self.kind[y, x] = KINDS[kind]

    def add(self, x, y, by):
        if 0 <= x < WIDTH and 0 <= y < ROWS:
            self.step[y, x] += by

    def paint(self, x, y, colour):
        if 0 <= x < WIDTH and 0 <= y < ROWS:
            self.flat[y, x] = (*colour, 255)
            self.solid[y, x] = True

    def lay(self, piece, left, top):
        """a painted picture over the wall, its own colours kept"""
        values = np.asarray(piece)
        for y, x in zip(*np.nonzero(values[..., 3] > 127)):
            self.paint(left + int(x), top + int(y), values[y, x, :3])

    def pixels(self):
        out = np.zeros((ROWS, WIDTH, 4), np.uint8)
        tones = np.array(list(RAMPS.values()), np.uint8)
        steps = np.clip(np.rint(self.step), 0, 9).astype(int)
        out[..., :3] = tones[self.kind, steps]
        over = self.flat[..., 3] > 0
        out[over, :3] = self.flat[over, :3]
        out[self.solid, 3] = 255

        return out


def brick(shaft, box, kind, tone, *, pores=0.03):
    """one brick with its corners worn: its top and left end in the light, its foot and right end turned from it, and the
    joint under and after it"""
    x, y, long, tall = box
    rng = shaft.rng
    deep = min(1.0, 0.4 + tone / 10)
    for row in range(tall):
        for column in range(long):
            if row == tall - 1 or column == long - 1:
                step = tone - 2.6 * deep
            elif row == 0:
                step = tone + (1.1 if column < long * 0.8 else 0.4)
            elif row == tall - 2:
                step = tone - 0.9
            elif column == 0:
                step = tone + 0.7
            elif column == long - 2:
                step = tone - 0.8
            else:
                step = tone - (1.0 if rng.random() < pores else 0)

            shaft.put(x + column, y + row, step, kind)

    for column, row in ((0, 0), (long - 2, 0), (0, tall - 2), (long - 2, tall - 2)):
        if tall > 4 and rng.random() < 0.7:
            shaft.put(x + column, y + row, tone - 1.9 * deep, kind)


def courses(shaft, rows, bond, *, bend=None, foot=None, skip=None):
    """courses from the first of `rows` down past the last. `bend` is how far a spot has sunk, `foot` the row a column of
    the band ends at, and `skip` says of a brick's middle that it is not there"""
    rng, top, number = shaft.rng, rows[0], 0
    while top < rows[1] + bond.tall[1]:
        tall = int(rng.integers(bond.tall[0], bond.tall[1] + 1))
        x = -int(rng.integers(2, bond.long[1]))
        while x < WIDTH:
            long = int(rng.integers(bond.long[0], bond.long[1] + 1))
            middle = (min(WIDTH - 1, max(0, x + long // 2)), top + tall // 2)
            y = top + (bend(*middle) if bend else 0)
            ends = foot(middle[0]) if foot else rows[1]
            if y + tall // 2 < ends and not (skip and skip(*middle)):
                tone = shaft.light(middle[0], y + tall // 2) * 9 + rng.normal(0, bond.uneven)
                brick(shaft, (x, y, long, tall), bond.kind, float(np.clip(tone, 0.9, 8.2)), pores=bond.pores)

            x += long

        top += tall
        number += 1


def under_edge(shaft, before, deep=4):
    """the shade a band laid over another throws under its broken lower edge, and the lit lip of what it stands on;
    `before` is what was solid when only the band itself was laid"""
    foot = before & ~np.pad(before, ((0, 1), (0, 0)))[1:]
    for y, x in zip(*np.nonzero(foot)):
        for i in range(1, deep + 1):
            if y + i < ROWS and not before[y + i, x]:
                shaft.step[y + i, x] -= 3.4 if i == 1 else 2.6 - i * 0.4
