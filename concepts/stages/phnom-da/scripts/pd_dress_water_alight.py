"""What moves on a piece because it burns, smokes or floats, drawn pixel by pixel."""
import numpy as np
from PIL import Image

FIRE = {'r': (196, 62, 26), 'o': (236, 122, 34), 'y': (252, 190, 66), 'w': (255, 244, 190)}
CANDLE_FLAMES = [
    [' o ', ' o ', 'oyo', 'ywy', ' w '],
    ['   ', ' o ', 'oyo', 'ywy', ' w '],
    ['  o', ' o ', ' yo', 'ywy', ' w '],
    ['   ', 'o  ', 'oy ', 'ywo', ' w '],
]
LAMP_FLAMES = [
    ['  o  ', '  o  ', ' oyo ', ' oyy ', 'oywyo', ' ywy '],
    ['     ', '  o  ', '  yo ', ' oyo ', 'oywyo', ' ywy '],
    ['   o ', '  oo ', ' oyy ', ' oyyo', ' ywyo', ' ywy '],
    ['     ', ' o   ', ' oy  ', 'oyyo ', 'oywy ', ' ywy '],
]


def stamped(picture, rows, x, foot, colours=FIRE):
    """Letters as pixels: `rows` centred on x, the last one on row `foot`."""
    pixels = np.asarray(picture).copy()
    for j, row in enumerate(rows):
        for i, letter in enumerate(row):
            column, line = x - len(row) // 2 + i, foot - len(rows) + 1 + j
            if letter != ' ' and 0 <= line < pixels.shape[0] and 0 <= column < pixels.shape[1]:
                pixels[line, column] = (*colours[letter], 255)

    return Image.fromarray(pixels)


def raised(picture, rows):
    out = Image.new('RGBA', (picture.width, picture.height + rows))
    out.alpha_composite(picture, (0, rows))

    return out


def burning(picture, wicks, flames=CANDLE_FLAMES, room=4):
    """Four frames of a lamp or candles: each wick on a beat of its own. `wicks` are (x, y) of the
    pixel just over the wick in the picture; the canvas grows `room` rows for the flames."""
    base = raised(picture, room)
    frames = []
    for beat in range(4):
        frame = base
        for i, (x, y) in enumerate(wicks):
            frame = stamped(frame, flames[(beat + i * 3) % 4], x, y + room)
        frames.append(frame)

    return frames


def smoking(picture, tips, room=12, tint=(206, 208, 200)):
    """Six frames of incense: a thread of smoke that climbs and leans the way the wind goes, the tips
    glowing and dimming."""
    frames = []
    for beat in range(6):
        pixels = np.asarray(raised(picture, room)).copy()
        for i, (x, y) in enumerate(tips):
            foot = y + room
            pixels[foot, x] = (*((250, 170, 70) if (beat + i) % 3 else (214, 92, 40)), 255)
            for step in range(1, foot + 1):
                if (step + beat + i * 2) % 6 > 3:
                    continue

                drift = round(step * step / 46 + 0.9 * np.sin((step - beat) * np.pi / 3 + i))
                column = x + drift
                if 0 <= column < pixels.shape[1] and pixels[foot - step, column, 3] == 0:
                    pixels[foot - step, column] = (*tint, max(150 - step * 9, 36))
        frames.append(Image.fromarray(pixels))

    return frames


WATER_LIGHT, WATER_DARK = (214, 206, 182), (96, 82, 58)


def afloat(picture, beats=4, bob=1, reach=3):
    """Frames of something on the flood: it rises and sinks a pixel, a pale ring opening at its
    waterline. Its own lowest row is the last one above the water, over the ring and a dark row:
    lay it `sink: 2`."""
    feet = np.nonzero(np.asarray(picture)[-2:, :, 3].any(0))[0]
    left, right = feet.min() + reach + 1, feet.max() + reach + 1
    size = (picture.width + 2 * reach + 2, picture.height + 2)
    frames = []
    for beat in range(beats):
        down = bob if beat >= beats / 2 else 0
        canvas = Image.new('RGBA', size)
        canvas.alpha_composite(picture.crop((0, 0, picture.width, picture.height - down)), (reach + 1, down))
        pixels = np.asarray(canvas).copy()
        for x, colour in ringed(left, right, 1 + beat % reach, beat):
            pixels[picture.height, x] = colour
        pixels[picture.height + 1, left + 1 + beat % 3:right:3] = (*WATER_DARK, 90)
        frames.append(Image.fromarray(pixels))

    return frames


def ringed(left, right, open_by, beat):
    for x in range(left - open_by, right + open_by + 1):
        edge = x < left or x > right
        if edge or (x + beat) % 5:
            yield x, (*WATER_LIGHT, 210 if edge else 150)
