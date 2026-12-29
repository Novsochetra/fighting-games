"""What stands on the last screen's paving, each in the evening's own colours: the two stubs of the
fallen gallery the Bat Mother comes down on, and the two low blocks that give shelter from her wind.
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded
from pb_layers_cave_kit import read, recoloured

GOLD = (0xf0, 0xb4, 0x62)
DARK = (0x14, 0x22, 0x2c)


def evening(colours):
    """Sandstone keeps a little warmth on its lit side and cools to slate; laterite sinks to umber."""
    red, green, blue = colours.T
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = colours * (0.62, 0.74, 0.78) + (0, 10, 14)
    brick = red > green * 1.62
    out[brick] = np.stack([light[brick] * 0.8 + 10, light[brick] * 0.5 + 10, light[brick] * 0.24 + 18], axis=1)
    leaf = (green > red * 0.92) & (green > blue + 24)
    out[leaf] = colours[leaf] * (0.5, 0.5, 0.62) + (4, 14, 20)
    out[(light > 192) & ~leaf] = GOLD

    return out


def dusk(piece, colours=14):
    return folded(recoloured(piece, evening), colours)


def stub(shaft):
    """A pier of the gallery broken off short: its capital, a length of its shaft and its foot, off
    `chatgpt/laterite-gate`."""
    source = read('laterite-gate', 334, keyed=True, colours=40)
    out = Image.new('RGBA', (32, 48))
    out.paste(source.crop((83, 75, 115, 95)), (0, 0))
    out.paste(source.crop((*shaft, shaft[0] + 22, shaft[1] + 17)), (5, 20))
    out.paste(source.crop((85, 147, 113, 158)), (2, 37))
    values = np.asarray(out).copy()
    # the shaft is lit down its left edge and turns away on its right, under the capital's own shade
    for x, share in zip(range(5, 27), [0, 1.24, 1.1, *[1] * 11, *[0.8] * 3, *[0.6] * 3, *[0.4] * 2]):
        values[20:37, x, :3] = (values[20:37, x, :3] * share).clip(0, 255)
    values[20:37, 5] = (0xd8, 0x86, 0x44, 255)
    values[20:23, 5:27, :3] = values[20:23, 5:27, :3] // 2
    values[values[..., 3] == 0] = 0

    return Image.fromarray(values, 'RGBA')


def cleared(piece):
    # round the capital the painting shows the wall it stood against
    values = np.asarray(piece).copy()
    values[6:20, :4] = values[6:20, 28:] = 0
    values[8:20, 4] = values[8:20, 27] = 0

    return Image.fromarray(values, 'RGBA')


def worn(piece):
    """The other stub, older: a bite out of its capital and a crack down its shaft."""
    values = np.asarray(piece).copy()
    values[1:4, 26:] = 0
    values[1, 23:] = 0
    for row, x in enumerate((14, 14, 15, 16, 16, 15, 16, 17, 18, 18, 17, 18)):
        values[23 + row, x] = (*DARK, 255)

    return Image.fromarray(values, 'RGBA')


def stones():
    source = read('hill-stones', 272, keyed=True, colours=32)
    cornice = source.crop((6, 33, 66, 57))
    stack = source.crop((80, 33, 134, 57))

    return {'hide-tower-cornice': cornice, 'hide-tower-laterite': stack}


def build():
    save(dusk(cleared(stub((87, 98)))), 'decks/pbStubTower32.png')
    save(dusk(worn(cleared(stub((87, 121))))), 'decks/pbStubBroken32.png')
    for name, piece in stones().items():
        save(dusk(piece.crop(piece.getbbox())), f'dress/{name}.png')
