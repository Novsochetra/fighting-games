"""The Drowned Causeway's two runs of arches, cut from ../chatgpt/rework/c-arches.png: the quay on its wide
and its narrow arch (`cw-arch-quay`), the standing span on the great one (`cw-arch-great`). Each brings its
own paving, whose lit edge lies on the road's line; its piers go down to the lake bed on courses of their
own. `cw-quay-light` and `cw-arch-light` are the water's light thrown up on their undersides.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_arch.py"""
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

from np_art import grown, save
from np_settle import settled
from np_zone_causeway_painted import LIGHT, LINE, drowned, masonry, stone, walked

FRAMES = 8
# so many rows of a run are the slabs one walks on
PAVING = 7
# the light the water throws up: its one tone, the darkest stone it lies on, and how long its bands are
GLEAM, STONY, SHORTEST, LONGEST = (232, 226, 176, 74), 66, 4, 8


@dataclass
class Run:
    """`box` in the painting; the row there of its paving's edge, and the screen's row it lies on; the
    slabs that take the place of loose stones on the walk, [from, to, columns]; the courses of its piers
    that come once more under the row they go in at; and the outer stones left out of every other course, so
    that the pier is bonded into the wall beside it, [from, to, columns]."""

    name: str
    box: tuple
    edge: int
    walk: int
    slabs: list = field(default_factory=list)
    courses: tuple = (0, 0)
    foot: int = 0
    bond: tuple = ()


QUAY = Run('quay', (6, 32, 178, 111), 42, 136, [(62, 24, 21)], (79, 87), 87)
SPAN = Run('great', (188, 20, 379, 111), 34, 120, [(306, 344, 20), (228, 198, 30)], (75, 92), 92, ((42, 50, 18), (60, 67, 17), (77, 87, 11)))


def paved(picture, run):
    """No stone stands up in the way of who walks there: a slab of the same paving lies in its place."""
    out = picture.copy()
    for start, to, columns in run.slabs:
        slab = picture.crop((start, run.edge, start + columns, run.edge + 6))
        out.paste((0, 0, 0, 0), (to, 0, to + columns, run.edge))
        out.paste(slab, (to, run.edge))

    return out


def deepened(picture, run):
    """The piers a few of their own courses longer."""
    top, foot = run.courses
    more = picture.crop((0, top, picture.width, foot))
    out = Image.new('RGBA', (picture.width, picture.height + more.height))
    out.paste(picture.crop((0, 0, picture.width, run.foot)))
    out.paste(more, (0, run.foot))
    out.paste(picture.crop((0, run.foot, picture.width, picture.height)), (0, run.foot + more.height))

    return out


def built(run):
    left, _, right, foot = run.box
    whole = walked(stone('c-arches', 384), masonry('c-arches', 384), run.edge + PAVING).crop((0, 0, 384, foot))
    tall = deepened(paved(whole, run), run)
    out = drowned(tall.crop((left, run.edge - 2, right, tall.height)), run.walk - 2)
    for start, end, columns in run.bond:
        out.paste((0, 0, 0, 0), (0, start, columns, end))

    return out


def strokes(mask):
    """Only level runs of it, none a speck and none a long line."""
    out = np.zeros_like(mask)
    for row, line in enumerate(mask):
        edges = np.flatnonzero(np.diff(np.concatenate([[0], line.astype(int), [0]])))
        for start, end in zip(edges[::2], edges[1::2]):
            if end - start >= SHORTEST:
                out[row, start:min(end, start + LONGEST)] = True

    return out


def net(picture, run, frame):
    """The lake's light on the stones beside and over each opening: a few short level bands of one tone, that
    come and go. Joints and the shade under the vault take none."""
    pixels = np.asarray(picture).astype(float)
    solid = pixels[..., 3] > 0
    top = run.walk - 2
    beside = grown(~solid, 10) & solid & (pixels[..., :3] @ LIGHT > STONY)
    beside[:18] = False
    beside[LINE - 3 - top:] = False

    turn = frame / FRAMES * np.pi * 2
    rows, columns = np.mgrid[:solid.shape[0], :solid.shape[1]]
    wave = np.sin(columns * 0.27 + rows * 1.9 + np.sin(turn) * 0.9) + np.sin(columns * 0.11 - rows * 1.3 + np.cos(turn) * 0.8)
    out = np.zeros((*solid.shape, 4), np.uint8)
    out[strokes((wave > 1.15) & beside)] = GLEAM

    return Image.fromarray(out[:LINE - top])


if __name__ == '__main__':
    for run, light in ((QUAY, 'cw-quay-light'), (SPAN, 'cw-arch-light')):
        picture = settled(built(run), 0.02)
        print(save(picture, f'dress/cw-arch-{run.name}.png'), picture.size, 'foot row', run.walk - 2 + picture.height)
        for number in range(FRAMES):
            save(net(picture, run, number), f'dress/{light}-{number}.png')
