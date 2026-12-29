"""The drip shrine: its flames and its falling drops are taken out of the still picture and burn and
fall in a strip of their own.
"""
import numpy as np
from PIL import Image

from pb_fit import toward
from pb_layers_cave_kit import read

WIDE = 244
FLOOR = 122
BEATS = 8
AIR = (0x8c, 0xb4, 0xa8)
FLAME_BOX = (40, 57, 202, 111)
WICKS = [
    (44, 62), (50, 66), (56, 61), (61, 65), (67, 66), (73, 65),
    (171, 66), (177, 66), (184, 65), (189, 61), (197, 64),
    (58, 103), (64, 106), (69, 104), (75, 99), (81, 105), (160, 105), (165, 99), (169, 104),
]
FLAMES = [
    ['.o.', 'oyo', 'oyo', '.w.'],
    ['..o', '.oy', 'oyo', '.w.'],
    ['.o.', '.y.', 'oyo', 'owo'],
    ['o..', 'oy.', 'oyo', '.w.'],
]
INKS = {'o': (0xe8, 0x7c, 0x2c, 255), 'y': (0xfc, 0xc0, 0x54, 255), 'w': (0xff, 0xf2, 0xc4, 255)}
WATER = (0xc4, 0xf0, 0xe4, 255)
DROP_X, DROP_FROM, DROP_TO, APART = 121, 85, 106, 8


def put_out(values):
    # every flame and drop of the painting gives way to the rock beside it
    for x, y in WICKS:
        box = values[y - 4:y + 4, x - 3:x + 4]
        burning = (box[..., 0] > 200) & (box[..., 2] < 128)
        box[burning] = values[y - 4:y + 4, x - 8:x - 1][burning]

    values[DROP_FROM:DROP_TO - 5, 120:124] = values[DROP_FROM:DROP_TO - 5, 114:118]

    return values


def is_flower(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (red - blue > 84) & (green < 190) & (red > 130)


def unhung(values):
    # with a garland on each side the shrine looks back like a face: the right one comes down
    band = values[26:54, 150:188].copy()
    flowers = is_flower(band)
    for down in (7, -7, 12, -12):
        behind = np.roll(values, -down, axis=0)[26:54, 150:188]
        clear = flowers & ~is_flower(behind)
        band[clear] = behind[clear]
        flowers &= ~clear

    values[26:54, 150:188] = band

    return values


def niche():
    values = np.asarray(read('drip-shrine', WIDE, keyed=True)).copy()

    return toward(Image.fromarray(unhung(put_out(values)), 'RGBA'), AIR, 0.13)


def flame(strip, at, beat):
    for i, (x, y) in enumerate(WICKS):
        shape = FLAMES[(beat // 2 + i * 3) % 4]
        for row, line in enumerate(shape):
            for column, ink in enumerate(line):
                if ink in INKS:
                    strip.putpixel((at + x - 1 + column, y - 1 + row - FLAME_BOX[1]), INKS[ink])


def burning():
    """The candles' flames, and the drops on their way from the great dripstone to the basin."""
    left, top, right, bottom = FLAME_BOX
    strip = Image.new('RGBA', ((right - left) * BEATS, bottom - top))
    for beat in range(BEATS):
        at = beat * (right - left) - left
        flame(strip, at, beat)
        for y in range(DROP_FROM + beat, DROP_TO, APART):
            strip.putpixel((at + DROP_X, y - top), WATER)
            strip.putpixel((at + DROP_X, y + 1 - top), WATER)

        ring = 2 + beat
        for x in (DROP_X - ring, DROP_X + ring):
            strip.putpixel((at + x, DROP_TO - top), WATER)

    return strip
