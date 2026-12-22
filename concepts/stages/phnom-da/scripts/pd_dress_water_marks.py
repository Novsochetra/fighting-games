"""What marks a bare clay face or a wet deck, too small for a painting: drawn pixel by pixel on the
fields' clay and the village's timber colours. Also the washing on its line."""
import numpy as np
from PIL import Image

from pd_dress_water_bamboo import bamboo_pole, letters
from pd_dress_water_finish import split_toned
from pd_dress_water_motion import shadowed
from pd_dress_water_paint import FIELD_AIR, VILLAGE_AIR

SHELL = {'i': (40, 30, 26), 'd': (98, 66, 42), 'm': (152, 108, 64), 'l': (200, 156, 100), 'w': (236, 208, 156)}
SNAILS = ['.........iii....', '..iii...ilwli...', '.ilwli..imlmdi..', 'imlmdmi.idmdmdi.', 'idmddwwiiiddddwi', '.iiiiiii..iiiii.']


def roots(width, length, seed):
    """Rice roots let down a clay face from its lip: each thins out, lit on its left."""
    chance = np.random.default_rng(seed)
    pixels = np.zeros((length, width + 2, 4), np.uint8)
    x = 1
    while x < width - 1:
        column, reach = float(x), int(length * chance.uniform(0.35, 1))
        for row in range(reach):
            column += chance.choice([-0.5, 0, 0, 0, 0.5])
            place = int(np.clip(round(column), 0, width - 1))
            thick = row < reach * 0.45
            pixels[row, place] = (*((146, 124, 90) if thick or row % 3 else (116, 98, 72)), 255)
            if thick:
                pixels[row, place + 1] = (74, 60, 46, 255)
        x += int(chance.integers(2, 6))

    return Image.fromarray(pixels)


DRAIN = ['..iiiiii..', '.ihhhhmmi.', 'ihmmmmmmsi', 'ihmdddkmsi', 'immdkkkdsi', 'immdkkkdsi', 'ismddkddsi', 'issmddmssi', '.isssssdi.', '..iiiiii..']
PIPE = {'i': (32, 28, 24), 'h': (206, 192, 144), 'm': (164, 146, 98), 's': (116, 100, 66), 'd': (52, 46, 36), 'k': (24, 22, 22)}


STREAM = ((236, 238, 226), (198, 204, 194), (150, 156, 144))


def drain():
    """A bamboo pipe laid through the dike, its mouth in the face dark and wet, field water running out
    of it: pewter as the sky, flickering as it falls, breaking up low down, a small splash at its foot."""
    pipe = split_toned(letters(DRAIN, PIPE), **FIELD_AIR)
    frames = []
    for beat in range(4):
        canvas = Image.new('RGBA', (10, 30))
        canvas.alpha_composite(pipe)
        pixels = np.asarray(canvas).copy()
        for row in range(5, 28):
            run = (row * 3 - beat * 5) % 11
            broken = row > 18 and run in (2, 3, 4)
            if not broken:
                pixels[row, 5] = (*STREAM[0 if run < 5 else 1], 240)
            if run > 3:
                pixels[row, 6 if row > 9 else 4] = (*STREAM[2 if run < 8 else 1], 215)
        for x, up in ((3 - beat % 2, 1 + beat % 2), (5, 0), (7 + beat % 2, 2 - beat % 2), (4, 0), (6, 0)):
            pixels[28 - up, x] = (*STREAM[0 if up else 1], 235)
        pixels[29, 2 - beat % 2:9 + beat % 2 - 1] = (*STREAM[2], 200)
        frames.append(Image.fromarray(pixels))

    return frames


def puddle(width, beat_count=3):
    """Water standing on a deck, seen from the side: one bright line that breaks, a dull one under it."""
    frames = []
    for beat in range(beat_count):
        pixels = np.zeros((2, width, 4), np.uint8)
        pixels[0, 2:-2] = (138, 140, 132, 210)
        pixels[1, 1:-1] = (92, 96, 92, 150)
        for x in range(3 + beat * 3, width - 3, 9):
            pixels[0, x:min(x + 4, width - 3)] = (222, 220, 204, 235)
        frames.append(Image.fromarray(pixels))

    return frames


KRAMA, SARONG, SHIRT = ((168, 56, 44), (238, 222, 190)), ((150, 104, 52), (206, 164, 92)), ((196, 186, 160), (228, 220, 198))


def checked(i, j):
    return KRAMA[((i // 3) + (j // 3)) % 2]


def striped(i, j):
    return SARONG[1] if j % 7 in (1, 2) else SARONG[0]


def plain(i, j):
    return SHIRT[1] if (i * 3 + j) % 17 < 12 else SHIRT[0]


CLOTHS = ((8, 12, 17, checked), (23, 13, 22, striped), (39, 11, 15, plain))


def washing():
    """Somebody's washing, still on its line: the wind out of the left fills it and lets it fall."""
    width, height = 60, 38
    frames = []
    for beat in range(6):
        canvas = Image.new('RGBA', (width, height))
        for left in (1, width - 7):
            canvas.alpha_composite(bamboo_pole(height, start=9), (left, 0))
        pixels = np.asarray(split_toned(canvas, **VILLAGE_AIR)).copy()
        sag = [4 + round(3 * np.sin(np.pi * (x - 5) / (width - 10))) for x in range(width)]
        for x in range(5, width - 5):
            pixels[sag[x], x] = (178, 152, 106, 255)
        for left, wide, tall, pattern in CLOTHS:
            hang(pixels, (left, wide, tall, pattern), sag, beat)
        frames.append(shadowed(Image.fromarray(pixels), (16, 22, 28)))

    return frames


def hang(pixels, cloth, sag, beat):
    left, wide, tall, pattern = cloth
    for j in range(tall):
        blown = (j / tall) ** 1.3 * (2.4 + 1.6 * np.sin(beat * np.pi / 3 + left))
        for i in range(-1, wide + 1):
            x = left + i + round(blown)
            y = sag[min(x, len(sag) - 1)] + 1 + j
            fold = np.sin(i * 0.9 - beat * np.pi / 3 + j * 0.16)
            shade = 0.72 if fold < -0.55 else 1.0 if fold < 0.6 else 1.1
            edge = i in (-1, wide) or j == tall - 1
            colour = (38, 28, 28) if edge else np.clip(np.array(pattern(i, j)) * shade, 0, 255)
            if 0 <= x < pixels.shape[1] and y < pixels.shape[0] - 1:
                pixels[y, x] = (*np.asarray(colour).astype(int), 255)


def mark_pieces():
    return {
        'snails': letters(SNAILS, SHELL),
        'roots-1': roots(30, 34, 8),
        'roots-2': roots(16, 20, 5),
        'drain': drain(),
        'puddle-24': puddle(24),
        'puddle-36': puddle(36),
        'washing': washing(),
    }
