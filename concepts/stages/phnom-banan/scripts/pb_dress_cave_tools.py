"""Tools of the cave and summit dressing: cut a thing out of a painting at the size it has in the game,
keep the mission's colour rules (no plum, no emerald, no black), finish it at sixteen colours.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import MISSION, grown, labelled, painting
from pb_dress_cave_colour import INK, finished, hsv_rgb, mapped, recoloured, rehued, ruled, toned
from pb_fit import onto, palette_of
from pb_index import boxes_of

ORDERED = MISSION / 'chatgpt'


@lru_cache(maxsize=None)
def picture_of(name, width=None):
    source = str(ORDERED / name) if name.endswith('.png') else name

    return painting(source, width=width)


@lru_cache(maxsize=None)
def boxes(name, width=None):
    return boxes_of(picture_of(name, width))


def cut(name, index, width=None, whole=False):
    """Thing `index` (left to right, as the survey numbers it) on its own, or all in its box."""
    piece = picture_of(name, width).crop(tuple(boxes(name, width)[index]))

    return trim(piece if whole else largest(piece))


def region(name, box, width=None):
    return trim(picture_of(name, width).crop(box))


def largest(piece, smallest=0.1):
    values = np.asarray(piece).copy()
    labels, count = labelled(grown(values[..., 3] > 0, 1))
    if count < 2:
        return piece

    sizes = [(labels == label).sum() for label in range(1, count + 1)]
    for label, size in enumerate(sizes, 1):
        if size < max(sizes) * smallest:
            values[labels == label] = 0

    return Image.fromarray(values)


def trim(piece):
    box = piece.getchannel('A').getbbox()

    return piece.crop(box) if box else piece


def canvas(width, height):
    return Image.new('RGBA', (width, height))


def paste(base, piece, x, y):
    base.alpha_composite(piece, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))

    return base


def stood(base, piece, x):
    """Laid with its foot on the base's last row."""
    return paste(base, piece, x, base.height - piece.height)


def despeckled(piece, smallest=3):
    values = np.asarray(piece).copy()
    labels, count = labelled(values[..., 3] > 0)
    for label in range(1, count + 1):
        mine = labels == label
        if mine.sum() < smallest:
            values[mine] = 0

    return Image.fromarray(values)


def mirrored(piece):
    return piece.transpose(Image.FLIP_LEFT_RIGHT)


def outlined(piece, colour=INK):
    """A one pixel dark line round a thing, so it reads on any wall."""
    values = np.pad(np.asarray(piece), ((1, 1), (1, 1), (0, 0))).copy()
    solid = values[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    values[near & ~solid] = (*colour, 255)

    return trim(Image.fromarray(values))


def same_size(frames, hung=False):
    """One size for a piece's frames, their feet on one row, or their tops if it hangs."""
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)

    return [paste(canvas(width, height), frame, (width - frame.width) // 2,
                  0 if hung else height - frame.height) for frame in frames]


def capped(pieces):
    """Every piece in sixteen colours, its frames sharing them and their size."""
    out = {}
    for name, look in pieces.items():
        frames = [ruled(frame) for frame in same_size(look['frames'], look.get('hung'))]
        used = {colour for frame in frames for _, colour in frame.getcolors(65536) if colour[3]}
        if len(used) > 16:
            colours = palette_of(frames, 16)
            frames = [ruled(onto(frame, colours)) for frame in frames]
        out[name] = {**look, 'frames': frames}

    return out


def still(piece, **look):
    return {'frames': [piece], **look}


def moving(frames, period, **look):
    return {'frames': list(frames), 'period': period, **look}
