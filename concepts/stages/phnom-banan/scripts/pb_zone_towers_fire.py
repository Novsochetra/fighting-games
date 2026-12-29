"""The last screen's own fires: a small stone pedestal bowl off `chatgpt/hill-stones`, burning and cold,
and two flames for it, each smaller than a man and with its own shape and beat: the tall one of the
two bowls at the sides, the low broad one before the great tower.
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_layers_cave_kit import cut, read, recoloured
from pb_stream_fire import FRAMES, sheet_of

TALL = {
    'cell': (40, 40), 'tall': 20, 'half': 5.6,
    'tongues': [(-0.8, 0.5, 0.5, 1.2), (0.62, 0.72, 0.52, 3.4), (-0.1, 1, 0.8, 0.0)],
}
LOW = {
    'cell': (32, 32), 'tall': 12, 'half': 6.2,
    'tongues': [(-0.8, 0.78, 0.5, 0.6), (0.8, 0.62, 0.48, 2.9), (0.05, 1, 0.7, 4.6)],
}
# the bowl's outline on the painting at that width, the painted flame over its rim left out
RIM = [(116, 77), (143, 77), (143, 106), (116, 106)]
STONE = np.array([(0x18, 0x26, 0x30), (0x2a, 0x3c, 0x44), (0x48, 0x56, 0x56), (0x74, 0x74, 0x66), (0xa4, 0x94, 0x78), (0xe0, 0xae, 0x6c)], float)


def stone(colours):
    light = colours @ np.array([0.3, 0.59, 0.11])
    steps = np.digitize(light, (44, 78, 112, 148, 188))

    return STONE[steps]


def bowl():
    """At half the painting's width its lotus rim and its panelled foot are still drawn."""
    picture = read('hill-stones', 209, keyed=True, colours=32)

    return recoloured(cut(picture, RIM).crop((116, 77, 143, 106)), stone)


def bowls():
    burning = bowl()
    cold = burning.copy()
    middle, wide = burning.width // 2, burning.width
    ember = [(0x8a, 0x36, 0x1c), (0xe0, 0x78, 0x24), (0xfa, 0xc4, 0x58), (0xe0, 0x78, 0x24), (0xb4, 0x4c, 0x1e)]
    for x in range(middle - 7, middle + 7):
        burning.putpixel((x, 0), (*ember[(x * 3) % 5], 255))
        cold.putpixel((x, 0), (*[(0x20, 0x2a, 0x30), (0x44, 0x36, 0x30), (0x2a, 0x34, 0x38)][x % 3], 255))
    # the fire lights the bowl's own rim, and what it stands on
    for x in range(2, wide - 2):
        if burning.getpixel((x, 1))[3]:
            burning.putpixel((x, 1), (0xe8, 0xa2, 0x50, 255))

    out = Image.new('RGBA', (wide * 2, burning.height))
    out.alpha_composite(burning)
    out.alpha_composite(cold, (wide, 0))

    return out


def standing(first=0):
    """The bowl with its flame in one picture, frame by frame, for what passes before the hoist."""
    sheet, base = sheet_of(TALL), bowls()
    base = base.crop((0, 0, base.width // 2, base.height))
    out = []
    for frame in range(FRAMES):
        picture = Image.new('RGBA', (40, 72))
        picture.alpha_composite(base, (20 - base.width // 2, 72 - base.height))
        column = (frame + first) % FRAMES * 40
        flame = sheet.crop((column, 0, column + 40, 40))
        picture.alpha_composite(flame, (0, 72 - base.height + 1 - 40 + 3))
        out.append(picture)

    return out


def build():
    save(sheet_of(TALL), 'fx/flame-tower.png')
    save(sheet_of(LOW), 'fx/flame-altar.png')
    save(bowls(), 'fx/fire-tower.png')
    for i, picture in enumerate(standing(2)):
        save(picture, f'ride/pb-well-bowl-{i}.png')
