"""Everything that burns (`dress/<name>-<frame>.png`), each flame painted into its lamp in frames; its
glow, pool and wash are light pictures (sp_fx.py), laid where LIGHTS in ../notes/pieces.md says.

    torch-0..3          a resin torch on its pole                       brazier-0..3   a clay fire bowl on legs
    candles-0..3        five candles on a stone                         candle-0..2    one candle
    oil-lamp-0..2       an oil lamp on two bricks                       niche-lamp-0..2  a lamp in a brick niche
    lantern-0..5        a clay lantern swinging on its rope, hung       lantern-post-0..5  the same on a pole
    spirit-house-0..2   the forest's spirit house with its candles lit

    python3 sp_lamps.py [--look]
"""
import numpy as np
from PIL import Image, ImageDraw

import sp_art as art
from sp_dress_kit import clean, cut, folded, grounded, main, piece, sized, toned, trimmed
from sp_lantern import CLAY, EMBER, FLAME, HEART, on_a_pole, swinging



def painted_flames(height):
    # the four painted candle flames, which differ; their black is clear
    out = []
    for box in ((105, 15, 237, 290), (500, 28, 632, 290), (895, 58, 1027, 290), (1280, 73, 1440, 290)):
        values = np.asarray(art.painting('sp-fx-flame').crop(box)).astype(float)
        solid = values.max(axis=2) > 70
        image = Image.fromarray(np.dstack([values, solid * 255]).astype(np.uint8), 'RGBA')
        image = trimmed(image.resize((round(image.width / 10), round(image.height / 10)), Image.Resampling.BOX))
        values = np.asarray(image).copy()
        values[values[..., 3] < 128] = 0
        values[values[..., 3] >= 128, 3] = 255
        image = trimmed(Image.fromarray(values, 'RGBA'))
        light = np.asarray(image)[..., 1].astype(int)
        tones = np.where((light > 200)[..., None], HEART, np.where((light > 95)[..., None], FLAME, EMBER))
        values = np.dstack([tones, np.asarray(image)[..., 3]]).astype(np.uint8)
        values[values[..., 3] == 0] = 0
        out.append(sized(Image.fromarray(values, 'RGBA'), scale=height / 27, crisp=True))

    return out


SMALL = [['.e.', '.f.', 'ehe', 'fhf', '.h.'], ['e..', '.f.', 'fhe', 'fhf', '.h.'], ['...', '.e.', 'eff', 'fhf', '.h.']]


def small_flame(draw, x, foot, beat):
    colours = {'e': EMBER, 'f': FLAME, 'h': HEART}
    for row, line in enumerate(SMALL[beat % len(SMALL)]):
        for column, mark in enumerate(line):
            if mark != '.':
                draw.point((x + column - 1, foot - 4 + row), fill=(*colours[mark], 255))


def with_flame(base, flame, x, foot):
    # the flame's foot sits at (x, foot) of the base
    up = max(0, flame.height - foot)
    out = Image.new('RGBA', (base.width, base.height + up))
    out.alpha_composite(base, (0, up))
    out.alpha_composite(flame, (max(0, x - flame.width // 2), max(0, foot + up - flame.height)))

    return out


def same_size(frames):
    tall, wide = max(one.height for one in frames), max(one.width for one in frames)
    out = []
    for one in frames:
        sheet = Image.new('RGBA', (wide, tall))
        sheet.alpha_composite(one, (0, tall - one.height))
        out.append(sheet)

    return out


def torches():
    pole = sized(folded(trimmed(cut('sp-lamps', (65, 16, 208, 368), whole=True)), 24), height=36)
    pole = grounded(folded(clean(toned(pole, 0.7, 0.9, (150, 110, 70), 0.2))), 'no', 'torch', thick=0)

    return same_size([with_flame(pole, flame, pole.width // 2, 6) for flame in painted_flames(16)])


BOWL = """
.LLLLLLLLLLLLLLLL.
LllllllllllllllllD
LlkokokkokokkokolD
.lmmmmmmmmmmmmmmD.
.lmLLmmmmmmmmmmdD.
..mlmmmmmmmmmmdD..
...mmmmmmmmmmdD...
....pDmmmmmdDpP...
...pP..dddD..pP...
...pP...pP...pP...
..pP....pP....pP..
..pP....pP....pP..
.pP.....pP.....pP.
.pP.....pP.....pP.
pP......pP......pP
"""


def braziers():
    colours = {'L': CLAY[0], 'l': CLAY[1], 'm': CLAY[1], 'd': CLAY[2], 'D': CLAY[3], 'k': (74, 40, 36), 'o': (255, 132, 40), 'p': (126, 92, 62), 'P': (70, 58, 54)}
    lines = BOWL.strip('\n').split('\n')
    values = np.zeros((len(lines), len(lines[0]), 4), np.uint8)
    for y, line in enumerate(lines):
        for x, mark in enumerate(line):
            if mark != '.':
                values[y, x] = (*colours[mark], 255)

    bowl = grounded(Image.fromarray(values, 'RGBA'), 'no', 'brazier', thick=0)

    return same_size([with_flame(bowl, flame, bowl.width // 2, 3) for flame in painted_flames(18)])


def lit(name, base, wicks):
    # little flames on the wicks, each a beat apart from the next
    frames = []
    for beat in range(3):
        out = Image.new('RGBA', (base.width, base.height + 5))
        out.alpha_composite(base, (0, 5))
        draw = ImageDraw.Draw(out)
        for i, (x, y) in enumerate(wicks):
            small_flame(draw, x, y + 5, beat + i)

        frames.append(out)

    return {f'{name}-{i}': frame for i, frame in enumerate(frames)}


# the step the candles stand on: three stones, each from and to
STEP = [(0, 9), (10, 18), (19, 27)]


def stone_step(draw):
    # each stone lit along its top and its left, blue-teal at its right, its foot and its joint
    for left, right in STEP:
        draw.rectangle((left, 10, right, 12), fill=(158, 146, 122, 255))
        draw.line((left, 12, right, 12), fill=(116, 118, 108, 255))
        draw.line((left, 9, right, 9), fill=(240, 226, 188, 255))
        draw.line((left, 10, left, 11), fill=(204, 190, 156, 255))
        draw.line((right, 9, right, 13), fill=(58, 74, 80, 255))
        draw.line((left, 13, right, 13), fill=(58, 74, 80, 255))

    draw.point([(4, 11), (14, 11), (23, 11), (24, 11)], fill=(116, 118, 108, 255))
    draw.point([(18, 9)], fill=(204, 190, 156, 255))


# where each candle of a row stands on its stone, and how much of it is left
CANDLES = ((3, 4), (8, 7), (13, 9), (18, 6), (23, 3))
# the spirit house's other row, lit on another day
LATER_CANDLES = ((2, 6), (7, 3), (12, 5), (17, 9), (22, 6))


def candle_row(candles=CANDLES):
    # stubs of unlike heights on a worn stone
    out = Image.new('RGBA', (28, 14))
    draw = ImageDraw.Draw(out)
    stone_step(draw)
    wicks = []
    for x, tall in candles:
        draw.rectangle((x, 9 - tall, x + 2, 8), fill=(232, 216, 176, 255))
        draw.line((x + 2, 9 - tall, x + 2, 8), fill=(178, 156, 122, 255))
        draw.point((x, 9 - tall + 1), fill=(255, 244, 208, 255))
        wicks.append((x + 1, 9 - tall - 1))

    return grounded(out, 'no', 'candles', thick=0), [(x + 3, y) for x, y in wicks]


def one_candle():
    out = Image.new('RGBA', (7, 8))
    draw = ImageDraw.Draw(out)
    draw.rectangle((2, 0, 4, 6), fill=(232, 216, 176, 255))
    draw.line((4, 0, 4, 6), fill=(178, 156, 122, 255))
    draw.line((0, 7, 6, 7), fill=(206, 188, 150, 255))

    return grounded(out, 'no', 'candle', thick=0), [(6, -1)]


def oil_lamp():
    base = piece('sp-tile-dig-dress-r2b', (894, 218, 1058, 353), 'di', height=13)

    return grounded(base, 'no', 'oil-lamp', thick=0)


def spirit_house():
    # the painted house stands on its post between its own lit candles
    house = piece('sp-dress-offerings-r2', (85, 17, 265, 355), 'fo')
    row, wicks = candle_row()
    other, later = candle_row(LATER_CANDLES)
    out = Image.new('RGBA', (76, house.height + 2))
    out.alpha_composite(row, (0, out.height - row.height))
    out.alpha_composite(other, (42, out.height - other.height))
    out.alpha_composite(house, (23, 0))

    lift, later_lift = out.height - row.height, out.height - other.height
    # its first candle is behind the post
    flames = [(x, y + lift) for x, y in wicks[:4]] + [(42 + x, y + later_lift) for x, y in later[1:]]

    return out, flames


def build():
    out = {}
    for name, frames in (('torch', torches()), ('brazier', braziers()), ('lantern', swinging()), ('lantern-post', on_a_pole(swinging()))):
        out.update({f'{name}-{i}': folded(frame) for i, frame in enumerate(frames)})

    out.update(lit('candles', *candle_row()))
    out.update(lit('candle', *one_candle()))
    out.update(lit('oil-lamp', oil_lamp(), [(18, 4)]))
    out.update(lit('spirit-house', *spirit_house()))

    return out


if __name__ == '__main__':
    main(build, 'lamps', scale=4)
