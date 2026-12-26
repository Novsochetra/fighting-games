"""The False Naga and its drone as they are seen through the lake: ChatGPT's drawings of `chatgpt/rework/x-swim.png`,
`x-turn.png` and `x-drone.png` made small, with one step of the water's own tone over all of them but the one eye.

`sprites/fx/falseNagaDeep`, `falseNagaTurn` and `dress/is-{deep,turn}-light-*` are the island's, `sprites/lake/np-false-naga` the Gallop's, `dress/np-deep-*` the
Causeway's, where it comes up out of the deep and goes down into it again, and `dress/np-drone-*` the drone of the
Four Pools and the Conduit.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_lake.py
"""
from typing import NamedTuple

import numpy as np
from PIL import Image

from np_art import BACKDROPS, GAME
from np_false_naga_drone import AHEAD, PUPILS
from np_false_naga_small import figures, small, strip

# how far round a pupil its eye is, in pixels
ROUND = 3
# so much redder than it is blue is what burns on it
BURNS = 120


class Seen(NamedTuple):
    painting: str
    # the pupil of each figure on the painting
    pupils: list
    # how far ahead of its middle and under it a pupil lies, in pixels
    ahead: list
    # pixels of the painting to one here
    step: float
    size: tuple
    middle: tuple
    # the water's tone, and how much of it lies over the figure
    water: tuple
    share: float
    colours: int = 24
    # how much of the water lies over its orange seams
    seams: float | None = None


SWIMS = [(694, 260), (1461.5, 260), (693.5, 772), (1461.5, 772)]
STROKES = 4


def swimming(step, size, water, share, seams=None):
    """Four steps of its swimming wave, its head at one height in all of them."""
    ahead = [(round(310 / step), round(-30 / step))] * STROKES

    return Seen('x-swim', SWIMS, ahead, step, size, (size[0] // 2, size[1] // 2), water, share, seams=seams)


# darker than the pool it swims in, so that it is seen well before it leaps
ISLAND = swimming(3.25, (224, 64), (0, 2, 14), 0.88, 0.0)
# it comes about in a hairpin, painted to the left: its bend stays where it is, some 105 pixels astern of the
# middle it swims on about, and its head is as large as it was. It lies high, so that the head is over the name plate
TURN = Seen('x-turn', [(530, 379), (1096, 393.5), (447.5, 771.5)], [(49, 9), (31, 14), (-112, 8)], 2.85, (264, 84), (132, 58),
            ISLAND.water, ISLAND.share, seams=ISLAND.seams)
# low in the lake, behind what stands on its floor: the game lays the water's own tint and light over it
GALLOP = swimming(3.25, (224, 64), (34, 84, 86), 0.56, 0.35)
CAUSEWAY = swimming(7.6, (100, 28), (14, 56, 64), 0.24)
# out of the deep and down into it again: so much more of the water over it, nearest first
DEEPER = [0.56, 0.84]
# over the pool's water, not under it, so that only so much of its tone lies on the drone
DRONE = Seen('x-drone', PUPILS[:STROKES], [tuple(round(part * 0.6) for part in aside) for aside in AHEAD[:STROKES]],
             8.9, (50, 28), (25, 14), (44, 78, 74), 0.3, 9)


def sunken(picture, water, share, eyes, clear=0.05, seams=None):
    """A picture through so much of a water, each of its colours by one step; `eyes` and `seams` come through better."""
    pixels = np.asarray(picture).copy()
    colours = pixels[..., :3].astype(float)
    burns = colours[..., 0] - colours[..., 2] > BURNS
    part = np.where(burns, share if seams is None else seams, share)
    for x, y in eyes:
        near = (slice(y - ROUND, y + ROUND + 1), slice(x - ROUND, x + ROUND + 1))
        part[near] = np.where(burns[near], clear, share)

    pixels[..., :3] = (colours * (1 - part[..., None]) + np.array(water) * part[..., None]).round()

    return Image.fromarray(pixels)


def drawn(seen, deeper=None):
    """A strip of all the figures through the water; `deeper`, so much of it over the eye as well."""
    cut = small(figures(seen.painting)[:len(seen.pupils)], seen.step, seen.colours, seen.pupils)
    sheet = strip(cut, seen.size, seen.middle, seen.ahead)
    eyes = [(seen.middle[0] + across + i * seen.size[0], seen.middle[1] + down) for i, (across, down) in enumerate(seen.ahead)]

    return sunken(sheet, seen.water, deeper or seen.share, eyes, deeper * 0.7 if deeper else 0.05, seen.seams)


def lights(seen, name):
    """Only what burns on it, its eye, its seams and the edges of its hood, frame by frame: the island lays it once more
    over the water it swims in (render/scene/ambient/np-island/deep-light.js)."""
    pixels, wide = np.asarray(drawn(seen)).copy(), seen.size[0]
    burns = pixels[..., 0].astype(int) - pixels[..., 2] > BURNS
    pixels[~burns] = 0
    for i in range(len(seen.pupils)):
        Image.fromarray(pixels[:, i * wide:(i + 1) * wide]).save(BACKDROPS / f'dress/{name}-{i}.png', optimize=True)


def frames(seen, name, deeper=None):
    sheet, wide = drawn(seen, deeper), seen.size[0]
    for i in range(STROKES):
        sheet.crop((i * wide, 0, (i + 1) * wide, sheet.height)).save(BACKDROPS / f'dress/{name}-{i}.png', optimize=True)


def main():
    drawn(ISLAND).save(GAME / 'sprites/fx/falseNagaDeep.png', optimize=True)
    drawn(TURN).save(GAME / 'sprites/fx/falseNagaTurn.png', optimize=True)
    lights(ISLAND, 'is-deep-light')
    lights(TURN, 'is-turn-light')
    drawn(GALLOP).save(GAME / 'sprites/lake/np-false-naga.png', optimize=True)
    frames(CAUSEWAY, 'np-deep')
    for number, share in enumerate(DEEPER, 1):
        frames(CAUSEWAY, f'np-deep-far{number}', share)

    frames(DRONE, 'np-drone')


if __name__ == '__main__':
    main()
