"""Helpers for the zones' pieces: a painted thing at its size (ramped if asked), a piece's entry,
flames set on a picture, and candles.
"""
from bc_ec_lib import Brush, blank, capped, cut, flame, luma, put, reramp, small

import numpy as np
from PIL import Image


def painted(name, index, scale=1.0, ramp=None, colours=16):
    piece = small(cut(name, index), scale, colours)

    return reramp(piece, ramp) if ramp else piece


def stillness(picture, **extra):
    return {'frames': [picture], **extra}


def moving(frames, period, **extra):
    return {'frames': frames, 'period': period, **extra}


def recoloured(piece, parts):
    """Repaints the pixels each test picks in its ramp; the tests read the painting's own colours."""
    values = np.asarray(piece.convert('RGBA')).copy()
    red, green, blue = [values[..., i].astype(int) for i in range(3)]
    light = luma(values[..., :3].astype(float))
    for test, ramp in parts:
        picked = test(red, green, blue, light) & (values[..., 3] > 0)
        repainted = np.asarray(reramp(piece, ramp))
        values[picked] = repainted[picked]

    return Image.fromarray(values, 'RGBA')


def teal(red, green, blue, light):
    return (green > red + 8) | (blue > red + 8)


def warm(red, green, blue, light):
    return red >= green


def everything(red, green, blue, light):
    return red >= 0


def flamed(picture, spots, big=False, lift=0):
    """Four frames of a picture with its own flame burning at each spot (the wick's x, y)."""
    top = 11 if big else 6
    frames = []
    for frame in range(4):
        whole = blank(picture.width + 2, picture.height + top + lift)
        put(whole, picture, 1, top + lift)
        for number, (x, y) in enumerate(spots):
            tongue = flame(frame + number, big)
            put(whole, tongue, x + 1 - tongue.width // 2, y + top + lift - tongue.height + 1)

        frames.append(whole)

    box = union_box(frames)

    return [drawn.crop(box) for drawn in frames], [[x + 1 - box[0], y + top + lift - 3 - box[1]] for x, y in spots]


def union_box(frames):
    boxes = [frame.getbbox() for frame in frames]

    return (min(box[0] for box in boxes), min(box[1] for box in boxes),
            max(box[2] for box in boxes), max(box[3] for box in boxes))


def fire_piece(picture, spots, period=7, big=False, **extra):
    frames, lit = flamed(picture, spots, big)

    return {'frames': frames, 'period': period, 'lit': lit[:2], **extra}


def candle(brush, x, top, foot, number):
    """One thick wax candle: lit on its left, a lip of melted wax and a drip down its side."""
    brush.rect(x - 1, top, x + 3, foot, 0)
    brush.rect(x, top + 1, x + 2, foot, 4)
    brush.rect(x, top + 1, x, foot, 5)
    brush.rect(x + 2, top + 2, x + 2, foot, 3)
    brush.rect(x, top + 1, x + 2, top + 1, 5)
    brush.rect(x - 1, top + 2, x - 1, top + 3 + number % 3, 4)
    brush.dot(x + 1, top - 1, 1)


def candles(seed, count, spread, dish=True):
    """A group of candles of unlike heights, wax down their sides, on a stone or a clay dish."""
    brush = Brush(spread + 6, 26, 'cloth', seed)
    foot = 25
    if dish:
        brush.rect(1, foot - 2, spread + 4, foot, 0)
        brush.rect(2, foot - 2, spread + 3, foot - 1, 2)
        brush.rect(3, foot - 2, spread + 1, foot - 2, 3)

    wicks = []
    for i in range(count):
        x = 3 + round(i * (spread - 4) / max(1, count - 1))
        tall = (7, 14, 9, 17, 6, 12)[(seed + i) % 6]
        candle(brush, x, foot - 2 - tall, foot - 3, i)
        wicks.append((x + 1, foot - 4 - tall))

    return brush.image, wicks


def candle_group(seed, count, spread, **extra):
    picture, wicks = candles(seed, count, spread)

    return fire_piece(picture, wicks, **extra)


def cleaned(picture):
    """No plum and no emerald: a violet pixel loses the channel that made it one, an emerald one
    is warmed toward sage."""
    values = np.asarray(picture).astype(int).copy()
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    violet = (blue > green) & (red > green)
    np.copyto(blue, green, where=violet & (red >= blue))
    np.copyto(red, green, where=violet & (red < blue))
    emerald = (green > 115) & (red * 5 < green * 2) & (blue > red) & (blue * 4 < green * 3)
    np.copyto(red, green * 45 // 100, where=emerald)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def sized(pieces_of, limit=16):
    return {name: {**look, 'frames': capped([cleaned(one) for one in look['frames']], limit)}
            for name, look in pieces_of.items()}
