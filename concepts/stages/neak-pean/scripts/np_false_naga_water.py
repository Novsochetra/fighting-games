"""The water the False Naga throws up on the island, cut out of its paintings into the strips of
src/data/false-naga-fx-sprites.js, two of a strip's pixels to one of the world's, all of it in the grain of
the scene. A machine makes it: each ink of a painting goes to one of `STIRRED`, the lake's own but darker and
colder, its foam grey and not cream.

    ~/flux3-env/bin/python np_false_naga_water.py [strip ...]
"""
import sys

import numpy as np
from PIL import Image

from np_art import GAME
from np_spray import REWORK, cells, rows, strip, water

FX = GAME / 'sprites/fx'
PAINTED = 1536
MIRROR = Image.FLIP_LEFT_RIGHT
BRIGHTNESS = np.array([0.299, 0.587, 0.114])
# the lake's inks as the painters gave them, dark to light, and what each is in its water
LAKE = np.array([(29, 83, 90), (40, 104, 108), (66, 140, 137), (104, 170, 159), (144, 198, 183), (196, 222, 203), (249, 242, 220)])
STIRRED = np.array([(20, 54, 68), (28, 76, 88), (48, 108, 114), (84, 144, 142), (128, 178, 170), (180, 208, 198), (226, 234, 222)])


# how bright the inks of the game's own splash are, one step to the next, and what of it is foam
SPLASH = (90, 110, 150, 178, 195)
PALE = 160
SPLASH_WIDE = 62
# how many of its last rows go, column by column
FRAYS = (1, 2, 2, 1, 3, 2, 1, 1, 2, 3, 3, 1, 2, 1, 1, 2, 3, 2, 1)


def stirred(picture):
    pixels = np.asarray(picture).copy()
    away = np.abs(pixels[..., :3] @ BRIGHTNESS - (LAKE @ BRIGHTNESS)[:, None, None])
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = STIRRED[away.argmin(0)][solid]

    return Image.fromarray(pixels)


def on_foot(frames, size, anchor):
    """Each frame by the middle of its foot."""
    return strip(frames, size, anchor, [(frame.width // 2, frame.height - 1) for frame in frames], grown=2)


def column():
    """w-column. It boils, bursts up (1), stands (2-5), breaks (6-7), falls (8-9), runs off (10-11). The
    fifth is the third over again, mirrored, so that it stands as long as it strikes; the painter's second, a
    low one, is out, as it would strike before it is seen to stand."""
    painted = water(REWORK / 'w-column.png', width=256)
    middles = [150, 396, 642, 891, 1140, 1386]
    frames = cells(painted, rows([x - 126 for x in middles], 252, (0, 420), (460, 906)), PAINTED)
    frames = [frames[i] for i in (0, 2, 3, 4, 5, 3, 6, 7, 8, 9, 10, 11)]
    frames[5] = frames[5].transpose(MIRROR)

    return strip(frames, (46, 68), (23, 67), [(21, frame.height) for frame in frames], grown=2)


def smack():
    """w-jet, its lower half: what the blades throw up as they come down on the stones."""
    painted = water(REWORK / 'w-jet.png', width=307)
    middles = (258, 748, 1255)
    frames = cells(painted, rows([x - 232 for x in middles], 464, (530, 703), (775, 950)), PAINTED)

    return strip(frames, (94, 38), (47, 37), [(46, frame.height) for frame in frames], grown=2)


def tell():
    """w-column: the stones where it will stand up grow wet (0-1), boil (2-3) and throw up the first of
    it (4)."""
    painted = water(REWORK / 'w-column.png', width=256)
    boxes = [(1300, 860, 1476, 900), (1040, 840, 1236, 900), (80, 340, 224, 416), (80, 340, 224, 416), (324, 280, 478, 416)]
    frames = cells(painted, boxes, PAINTED)
    frames[3] = frames[3].transpose(MIRROR)

    return on_foot(frames, (36, 24), (18, 23))


def plop():
    """w-spouts, its crowns: a small one on the pool's own line, and the ring it leaves."""
    painted = water(REWORK / 'w-spouts.png', width=192)
    boxes = [(780, 860, 952, 940), (964, 810, 1140, 940), (1142, 790, 1328, 940), (1332, 820, 1516, 940)]
    ring_left, *crowns = cells(painted, boxes, PAINTED)

    return on_foot([ring_left, *crowns, ring_left.transpose(MIRROR)], (24, 19), (12, 18))


def ring():
    """w-spouts, its low crowns: the lake's face, stirred by what swims under it."""
    painted = water(REWORK / 'w-spouts.png', width=192)
    still, moved = cells(painted, [(780, 880, 952, 940), (1332, 868, 1516, 940)], PAINTED)

    return on_foot([still, moved, still.transpose(MIRROR)], (24, 10), (12, 9))


def puddle():
    painted = water(REWORK / 'w-ball.png', width=192)

    return on_foot(cells(painted, [(1172, 912, 1460, 980)], PAINTED), (36, 9), (18, 8))


def foam():
    """w-ball, its last rows: low foam that laps round the coil, one half of it behind and one before, a
    second look of each by turning it over."""
    painted = water(REWORK / 'w-ball.png', width=192)
    low, last = cells(painted, [(53, 900, 541, 962), (599, 900, 1093, 962)], PAINTED)
    behind = [last, last.transpose(MIRROR)] * 2
    before = [low, last, low.transpose(MIRROR), last.transpose(MIRROR)]

    return on_foot([*behind, *before], (62, 9), (31, 8))


def wave():
    """w-roll: one wave at its full height, six looks of a loop. Its foot's right end holds still, and there
    the frame ends, with a little room for its drops."""
    painted = water(REWORK / 'w-roll.png', width=268, on_stone=False)
    ends = [(610, 261), (1344, 261), (601, 569), (1347, 569), (601, 880), (1344, 880)]
    frames = cells(painted, [(x - 443, foot - 158, x + 15, foot + 2) for x, foot in ends], PAINTED)

    return strip(frames, (80, 28), (79, 27), [(frame.width - 1, frame.height - 1) for frame in frames], grown=2)


def swell():
    """w-swell-b: a hill of lake water with a saddle on its top, where the coil lies; four looks of a loop.
    The pool cuts its foot."""
    painted = water(REWORK / 'w-swell-b.png', width=280, on_stone=False)
    frames = cells(painted, [(x - 176, 280, x + 175, 706) for x in (195, 578, 958, 1342)], PAINTED)
    # the saddle's lowest foam
    seat = round((400 - 280) * painted.width / PAINTED)

    return strip(frames, (64, 78), (32, 22), [(frame.width // 2, seat) for frame in frames], grown=2)


def gush():
    """w-gush, its low waves: the pool runs off to the right of what broke it, low, full, falling and spent."""
    painted = water(REWORK / 'w-gush.png', width=228, on_stone=False)
    low, full, tall, spent = cells(painted, [(x, 750, x + 240, 884) for x in (96, 463, 830, 1197)], PAINTED)

    return strip([low, tall, full, spent], (38, 22), (2, 21), [(1, frame.height - 1) for frame in (low, tall, full, spent)],
                 grown=2)


def frayed(frame):
    """Its foot is painted dead level, for a floor. On open water only its foam lies there: of the dark water between it
    the last rows go, in one place more of them than in the next."""
    rows = np.nonzero((frame[..., 3] > 0).any(1))[0]
    pale = frame[..., :3] @ BRIGHTNESS > PALE
    for column in range(frame.shape[1]):
        foot = rows[-1] + 1
        frame[foot - FRAYS[column % len(FRAYS)]:foot, column][~pale[foot - FRAYS[column % len(FRAYS)]:foot, column]] = 0


def splash():
    """The game's own splash out of clear water (`fx/jadeSplash.png`), in the False Naga's water and not in the lime of
    another lake: each of its inks goes to the one of `STIRRED` that lies as high in the splash."""
    pixels = np.asarray(Image.open(FX / 'jadeSplash.png').convert('RGBA'))[::2, ::2].copy()
    solid = pixels[..., 3] > 0
    height = np.searchsorted(SPLASH, pixels[..., :3] @ BRIGHTNESS)
    pixels[solid, :3] = STIRRED[1:][height][solid]
    for left in range(0, pixels.shape[1], SPLASH_WIDE):
        frayed(pixels[:, left:left + SPLASH_WIDE])

    return Image.fromarray(pixels.repeat(2, 0).repeat(2, 1))


STRIPS = {
    'falseNagaSplash': splash,
    'falseNagaColumn': column,
    'falseNagaSmack': smack,
    'falseNagaTell': tell,
    'falseNagaPlop': plop,
    'falseNagaRing': ring,
    'falseNagaPuddle': puddle,
    'falseNagaFoam': foam,
    'falseNagaWave': wave,
    'falseNagaSwell': swell,
    'falseNagaGush': gush,
}


def main():
    for name in sys.argv[1:] or STRIPS:
        picture = STRIPS[name]() if name == 'falseNagaSplash' else stirred(STRIPS[name]())
        picture.save(FX / f'{name}.png', optimize=True)
        print(name, picture.size)


if __name__ == '__main__':
    main()
