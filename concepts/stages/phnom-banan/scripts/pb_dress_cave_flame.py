"""Flames that play: drawn by hand in four beats, and painted flames found and set alight again."""
import numpy as np
from PIL import Image

from pb_art import grown, labelled
from pb_dress_cave_draw import dot, inked
from pb_dress_cave_tools import canvas, paste

FLAME = {'r': (184, 74, 30), 'o': (240, 132, 36), 'y': (253, 196, 70), 'w': (255, 242, 182)}
# four beats each, their feet on the last row
CANDLE = (('.o.', '.o.', 'oyo', 'oyo', 'ywy', '.r.'), ('o..', 'oy.', 'oyo', 'oyo', 'ywy', '.r.'),
          ('...', '.o.', '.oo', 'oyo', 'ywy', '.r.'), ('..o', '.yo', 'oyo', 'oyo', 'ywy', '.r.'))
LAMP = (('..o..', '..o..', '.oyo.', '.oyo.', 'oywyo', 'oywyo', 'ryyyr', '.rrr.'),
        ('.o...', '.oo..', '.oyo.', 'oyyo.', 'oywyo', 'oywyo', 'ryyyr', '.rrr.'),
        ('.....', '..o..', '..oo.', '.oyyo', 'oywyo', 'oywyo', 'ryyyr', '.rrr.'),
        ('...o.', '..oo.', '..yo.', '.oyyo', 'oywyo', 'oywyo', 'ryyyr', '.rrr.'))
TORCH = (('...o...', '...o...', '..oo...', '..oyo..', '.oyyo..', '.oywyo.', 'oywwyo.', 'oywwwyo', 'royyyor', '.rrrrr.'),
         ('....o..', '...oo..', '...oyo.', '..oyyo.', '..oywo.', '.oywwyo', '.oywwyo', 'oywwwyo', 'royyyor', '.rrrrr.'),
         ('.......', '..o....', '..oo...', '..oyo..', '.oyyyo.', '.oywwyo', 'oyywwyo', 'oywwwyo', 'royyyor', '.rrrrr.'),
         ('..o....', '...o...', '...oo..', '..oyo..', '..oyyo.', '.oyywo.', '.oywwyo', 'oywwwyo', 'royyyor', '.rrrrr.'))
SIZES = {'candle': CANDLE, 'lamp': LAMP, 'torch': TORCH}


def flame(size, beat):
    return inked(SIZES[size][beat % 4], FLAME)


def lit(piece, spots, size, beats=4):
    """`piece` with a playing flame standing on each spot (the wick), room made above."""
    tall = len(SIZES[size][0])
    wide = len(SIZES[size][0][0])
    over = max(0, tall - min(y for _, y in spots))
    frames = []
    for beat in range(beats):
        frame = canvas(piece.width, piece.height + over)
        frame.alpha_composite(piece, (0, over))
        for index, (x, y) in enumerate(spots):
            paste(frame, flame(size, beat + index * 2), x - wide // 2, y + over - tall + 1)
        frames.append(frame)

    return frames, [[x, y + over - tall // 2] for x, y in spots]


def burning(values):
    red, green, blue = values[..., 0].astype(int), values[..., 1].astype(int), values[..., 2].astype(int)

    return (values[..., 3] > 0) & (red > 214) & (green > 84) & (green < 228) & (blue < 120)


def snuffed(piece, top=None, keep=1):
    """Takes a painting's still flames off (above row `top`), and says where their wicks are."""
    values = np.asarray(piece).copy()
    mask = burning(values)
    mask[int(piece.height * 0.5 if top is None else top):] = False
    labels, count = labelled(grown(mask, keep))
    spots = []
    for label in range(1, count + 1):
        mine = (labels == label) & mask
        if mine.sum() >= 3:
            ys, xs = np.nonzero(mine)
            spots.append((int(np.median(xs)), int(ys.max())))
    values[mask | (grown(mask, 1) & halo(values))] = 0

    return Image.fromarray(values), sorted(spots)


def halo(values):
    """The pale core and dark red rim that go with a painted flame."""
    red, green, blue = values[..., 0].astype(int), values[..., 1].astype(int), values[..., 2].astype(int)

    return (red > 235) & (green > 215) & (blue > 130) & (blue < 215)


def rekindled(piece, size, top=None, spots=None):
    """A painted lamp or candle cluster with its own flames playing: frames and lit spots."""
    dark, found = snuffed(piece, top)

    return lit(dark, spots or found, size)


def flickered(piece, tips, beats=4):
    """Painted flames that stay, their tips leaping: `tips` is the top pixel of each flame."""
    frames = []
    for beat in range(beats):
        frame = canvas(piece.width, piece.height)
        frame.alpha_composite(piece)
        for index, (x, y) in enumerate(tips):
            step = (beat + index * 3) % 4
            if step == 1:
                dot(frame, x, y - 1, FLAME['o'])
                dot(frame, x, y, FLAME['y'])
            if step == 2:
                dot(frame, x - 1, y, FLAME['o'])
                dot(frame, x, y, FLAME['w'])
            if step == 3:
                dot(frame, x + 1, y - 1, FLAME['o'])
        frames.append(frame)

    return frames
