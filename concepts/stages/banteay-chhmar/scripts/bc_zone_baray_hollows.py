"""What stands in the Dry Baray's hollows and under its bridge."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bc_dress_morning_tools import hexed, pole
from bc_fit import shrunk
from bc_zone_baray_stone import JADE, SANDSTONE, corbel, courses, jambs, moss_on, moving, painted, picture, shade_of, stone

DRESS = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/banteay-chhmar/dress'
DAY = [(120, 160, 160), (196, 214, 190), (246, 236, 200)]
FLAME = [hexed('#e07020')[:3], hexed('#ffb040')[:3], hexed('#fff0b0')[:3]]
WAX = [(150, 120, 90), (222, 204, 164)]


def passage(pixels, arch, water):
    """A vaulted passage that goes away from us, frame by frame into the dark, to its small bright end."""
    middle, half, spring, crown = arch
    height, width = pixels.shape[:2]
    size = (width, height)
    is_open = corbel(size, arch)
    painted(pixels, is_open, (92, 48, 40))
    for share, colour in ((0.84, (74, 42, 40)), (0.68, (58, 38, 42)), (0.52, (44, 34, 42))):
        inner = (middle + (1 - share) * 7, half * share, spring * share + (1 - share) * 14, round(crown * share + (1 - share) * 15))
        opening = corbel(size, inner, 5) & is_open
        rim = corbel(size, (inner[0] + 1, inner[1] - 1, inner[2], inner[3] - 1), 5)
        painted(pixels, opening, tuple(part + 13 for part in colour))
        painted(pixels, opening & rim, colour)

    end = corbel(size, (middle + 4, half * 0.3, water + 5, water + 16), 3) & is_open
    up = height - 1 - np.mgrid[:height, :width][0]
    painted(pixels, end, DAY[2])
    painted(pixels, end & (up < water + 6), DAY[1])
    painted(pixels, end & (up < water + 3), DAY[0])


def still_water(pixels, where, line, frame, seed, bright=()):
    """Water `line` rows deep over the picture's foot: a bright line, broken strokes of what is over it, dark below."""
    height, width = pixels.shape[:2]
    chance = np.random.default_rng(seed)
    top = height - line
    for y in range(top, height):
        deep = (y - top) / max(1, line)
        for x in np.nonzero(where[y])[0]:
            pixels[y, x] = (*shade_of(JADE, 2.2 - deep * 2.4), 255)

        for _ in range(width // 12):
            x = int(chance.integers(0, width)) + (frame * (1 if y % 2 else -1))
            long = int(chance.integers(2, 7))
            strip = [at for at in range(x, x + long) if 0 <= at < width and where[y, at]]
            for at in strip:
                pixels[y, at] = (*shade_of(JADE, (3 if deep < 0.3 else 2) - (y % 3 == 0)), 255)

    for x in np.nonzero(where[top])[0]:
        pixels[top, x] = (*JADE[4 if (x * 7 + frame * 3) % 11 < 6 else 3], 255)

    for left, right in bright:
        broken_light(pixels, where, (left, right, top), chance)


def broken_light(pixels, where, span, chance):
    """The bright end again in the water: level strokes that thin out as they go down."""
    left, right, top = span
    for y in range(top + 1, pixels.shape[0]):
        deep = (y - top) / (pixels.shape[0] - top)
        if chance.random() < 0.15 + deep * 0.4:
            continue

        half = (right - left) / 2 * (1 - 0.6 * deep)
        middle = (left + right) / 2 + int(chance.integers(-1, 2))
        for x in range(round(middle - half), round(middle + half * chance.uniform(0.4, 1))):
            if 0 <= x < pixels.shape[1] and where[y, x]:
                pixels[y, x] = (*DAY[2 if deep < 0.5 else 1], 255)


def candle(pixels, x, foot, tall, frame):
    for y in range(foot - tall, foot):
        pixels[y, x - 1] = (*WAX[1], 255)
        pixels[y, x] = (*WAX[1], 255)
        pixels[y, x + 1] = (*WAX[0], 255)

    lean = (0, 0, 1, 0)[frame % 4]
    top = foot - tall
    for up, across, ink in ((1, 0, 2), (2, 0, 2), (2, lean, 1), (3, lean, 1), (4, lean, 0)):
        pixels[top - up, x + across] = (*FLAME[ink], 255)


def ledge(pixels, x, y, wide):
    """A flat stone that stands out of the wall, for the candles."""
    pixels[y, x:x + wide] = (*SANDSTONE[4], 255)
    pixels[y + 1, x:x + wide] = (*SANDSTONE[3], 255)
    pixels[y + 2, x:x + wide] = (*SANDSTONE[1], 255)
    pixels[y + 3, x + 1:x + wide] = (24, 20, 26, 255)


def outlet():
    """The old outlet through the east bank, 80 x 48: a vaulted passage with daylight at its far end, still jade water, and
    two candles somebody lit on a stone beside it."""
    frames = []
    for frame in range(4):
        pixels = courses((80, 48), 11, tones=(0, 2))
        arch = (48, 20, 18, 38)
        jambs(pixels, arch, 4, tones=(1, 3))
        passage(pixels, arch, 10)
        still_water(pixels, np.ones(pixels.shape[:2], bool), 10, frame, 5, [(46, 58)])
        ledge(pixels, 5, 27, 14)
        candle(pixels, 9, 27, 6, frame)
        candle(pixels, 14, 27, 4, frame + 2)
        frames.append(pixels)

    return moving(frames)


def conduit():
    """The feeder canal's drain under the head of the ford, 80 x 48: a square mouth in the laterite, a white thread of
    water out of it into a jade pool."""
    frames = []
    for frame in range(4):
        pixels = courses((80, 48), 23, tones=(1, 3))
        lay_mouth(pixels, 50, 10)
        still_water(pixels, np.ones(pixels.shape[:2], bool), 11, frame, 8, [(22, 30)])
        thread(pixels, (50, 58), 22, 37, frame)
        frames.append(pixels)

    return moving(frames)


def culvert():
    """The back of the culvert under the dike's foot, 80 x 56: a low niche with a lotus bowl and lit candles, and beside it
    a carved spout that lets the canal down on the first tread, and from its lip into the channel."""
    frames = []
    for frame in range(4):
        pixels = courses((80, 56), 57, tones=(0, 2))
        niche(pixels, (24, 13), (12, 26), frame)
        lay_mouth(pixels, 53, 6)
        thread(pixels, (53, 60), 18, TREAD, frame)
        over_the_lip(pixels, frame)
        still_water(pixels, np.ones(pixels.shape[:2], bool), 8, frame, 14, [(19, 31)])
        frames.append(np.asarray(offered(pixels)))

    return moving(frames)


# the row of the tread the spout falls on, and the column of its edge over the channel
TREAD, LIP = 39, 48


def over_the_lip(pixels, frame):
    """What lands on the tread runs to its edge and down the face of it in a thin sheet."""
    pixels[TREAD, LIP - 1:56] = (*JADE[3], 255)
    for y in range(TREAD, 49):
        for x in range(LIP - 3, LIP + 1):
            run = (y - frame * 3 + x * 4) % 11
            if x in (LIP - 3, LIP) and run > 5:
                continue

            pixels[y, x] = (*JADE[4 if run < 4 else 3 if run < 8 else 2], 255)


def niche(pixels, across, rises, frame):
    """A stepped opening in the wall, its sill `rises[0]` over the foot, warm inside."""
    middle, half = across
    sill, crown = rises
    height, width = pixels.shape[:2]
    upper = pixels[:height - sill]
    arch = (middle, half, 10, crown)
    is_open = jambs(upper, arch, 3, tones=(1, 3), long=(7, 11))
    rows, columns = np.mgrid[:upper.shape[0], :width]
    away = np.hypot((columns - middle) * 0.9, rows - upper.shape[0] + 9)
    for reach, colour in ((99, (52, 34, 36)), (17, (84, 46, 34)), (12, (124, 66, 36)), (7, (172, 96, 44))):
        painted(upper, is_open & (away < reach + (frame % 2)), colour)

    ledge(pixels, middle - half - 6, height - sill, 2 * half + 12)
    for x, tall in ((middle - 9, 4), (middle + 8, 5), (middle + 11, 3)):
        candle(pixels, x, height - sill, tall, frame + x)


def offered(pixels):
    """The lotus bowl on the niche's sill."""
    still = Image.fromarray(pixels, 'RGBA')
    bowl = thing('br-lotus-bowl')
    small = bowl.crop(bowl.getchannel('A').getbbox())
    small = shrunk(small, width=15)
    still.alpha_composite(small, (16, 56 - 12 - small.height))

    return still


def lay_mouth(pixels, x, y):
    """A drain's mouth: a lintel, two jambs and a sill with a lip that the water runs over."""
    for top, left, wide, deep, tone in ((y - 5, x - 6, 20, 5, 3), (y, x - 5, 5, 11, 2), (y, x + 8, 5, 11, 1), (y + 9, x - 7, 22, 4, 3)):
        for row in range(top, top + deep):
            for column in range(left, left + wide):
                edge = row == top or column == left
                low = row == top + deep - 1 or column == left + wide - 1
                pixels[row, column] = (*(shade_of(SANDSTONE, tone + edge) if not low else (40, 34, 36)), 255)

    pixels[y:y + 9, x:x + 8] = (26, 26, 34, 255)
    pixels[y + 6:y + 9, x:x + 8] = (*JADE[1], 255)
    pixels[y + 6, x:x + 8] = (*JADE[3], 255)


def thread(pixels, span, top, foot, frame):
    left, right = span
    for y in range(top - 3, foot):
        for x in range(left, right):
            run = (y - frame * 3 + (x * 5) % 7) % 12
            worn = x in (left, right - 1)
            tone = 4 if run < 5 else 3 if run < 9 else 2
            if not worn or run < 7:
                pixels[y, x] = (*JADE[tone - worn], 255)

    for i, (dx, up) in enumerate(((-4, 1), (-2, 3), (3, 4), (9, 3), (12, 1), (5, 2))):
        lift = (up + frame + i) % 4
        pixels[foot - lift, left + dx] = (*JADE[4], 255)

    pixels[foot, left - 5:right + 5] = (*JADE[4], 255)
    pixels[foot + 1, left - 8 + frame % 2:right + 8] = (*JADE[3], 255)


def dike_arch():
    """The old road's arch through the dike, 96 x 60, open: it stands in shade behind the timber bridge."""
    pixels = courses((96, 60), 31, tones=(0, 2))
    arch = (48, 33, 20, 44)
    is_open = jambs(pixels, arch, 9, tones=(1, 3), long=(8, 14))
    lotus(pixels, 48, 10)
    # it is as deep as the dike: a little of its right inner side is seen, in shade
    reveal = is_open & ~corbel((96, 60), (44, 33, 20, 43))
    painted(pixels, reveal, (64, 40, 38))
    pixels[is_open & ~reveal] = 0

    # the bridge's planks lie on its top
    return [picture(pixels[6:])]


def lotus(pixels, x, y):
    """A bud of five petals on the keystone."""
    rows = ('...a...', '..aba..', '.cabac.', 'dcabacd', 'dcbbbcd', '.ddddd.')
    inks = {'a': SANDSTONE[4], 'b': SANDSTONE[3], 'c': SANDSTONE[2], 'd': SANDSTONE[0]}
    for down, row in enumerate(rows):
        for across, letter in enumerate(row):
            if letter != '.':
                pixels[y + down, x - 3 + across] = (*inks[letter], 255)


def thing(name):
    return Image.open(DRESS / f'{name}.png').convert('RGBA')


def lamplit(pixels, x, y, foot):
    """Three steps of lamplight on the wall, flattened a little, so that the corners stay in shade."""
    rows, columns = np.mgrid[:pixels.shape[0], :pixels.shape[1]]
    away = np.hypot((columns - x) * 0.8, rows - y)
    for reach, share in ((34, 0.16), (23, 0.24), (13, 0.3)):
        near = (away < reach) & (rows < foot)
        warm = np.array([255, 178, 92]) - pixels[near][:, :3].astype(float)
        pixels[near, :3] = (pixels[near][:, :3] + warm * share * (pixels[near][:, :3].max(axis=1, keepdims=True) / 150)).clip(0, 255)


def props(pen, width, height):
    """Two props and a beam: whoever dug here did not trust the roof."""
    for x in (3, width - 8):
        pole(pen, [(x + 2, 4), (x + 2, height)], width=3)

    pole(pen, [(0, 3), (width, 3)], width=3)


def store():
    """The raiders' store in the dike, 80 x 40: what they cut out of the temple, roped and boxed, and rice, under one lamp."""
    frames = []
    for frame in range(4):
        pixels = courses((80, 40), 41, tones=(0, 1))
        lamplit(pixels, 58, 18, 40)
        still = Image.fromarray(pixels, 'RGBA')
        props(ImageDraw.Draw(still), 80, 40)
        goods = [('br-jar-stack', 9, 0), ('cw-block', 27, 0), ('cw-block', 24, 14), ('cw-sack', 50, 0), ('cw-sack', 59, 0)]
        for name, x, lift in goods:
            piece = thing(name)
            still.alpha_composite(piece, (x, 40 - lift - piece.height))

        lamp = thing(f'br-lamp-hung-{frame}')
        still.alpha_composite(lamp.crop((0, lamp.height - 21, lamp.width, lamp.height)), (51, 4))
        frames.append(np.asarray(still))

    return moving(frames)


def buried():
    """What the village stands on and never knew, 64 x 40: a lintel of the old temple in the earth, its lotus medallion and
    its garland still sharp, roots over it."""
    pixels = courses((64, 40), 77, tones=(0, 1), tall=(9, 13), wide=(16, 28))
    for box in ((8, 14, 58, 32), (5, 32, 61, 37)):
        stone(pixels, box, SANDSTONE, 2)

    pixels[16, 10:56] = pixels[29, 10:56] = (*SANDSTONE[1], 255)
    for middle in range(12, 56, 7):
        garland(pixels, middle, 19)

    lotus(pixels, 33, 17)
    lotus(pixels, 33, 23)
    moss_on(pixels[12:20, 8:58], 5)

    return [picture(pixels)]


def garland(pixels, x, y):
    """One loop of the lintel's garland and the tassel under it, cut in the stone."""
    if abs(x - 33) < 7:
        return

    for dx, dy, tone in ((-3, 0, 4), (-2, 1, 4), (-1, 2, 3), (0, 2, 3), (1, 2, 1), (2, 1, 1), (3, 0, 1), (0, 4, 4), (0, 5, 3), (0, 6, 1), (1, 4, 1)):
        pixels[y + dy, x + dx] = (*SANDSTONE[tone], 255)


def pieces():
    return {'bz-buried': buried(), 'bz-outlet': outlet(), 'bz-conduit': conduit(), 'bz-culvert': culvert(), 'bz-dike-arch': dike_arch(), 'bz-store': store()}
