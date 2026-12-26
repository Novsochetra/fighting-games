"""What lies under the Drowned Causeway, seen through its clear water, all out of paintings: the rubble at
the foot of its walls (`cw-slope-*`, `cw-mound`, `cw-heap`: ../chatgpt/rework/c-banks.png), and
`cw-deep`, one long picture behind the stone from offset LEFT on, with something to find in every opening:
a naga of the old rail whole under the clear water of the great arch (c-naga.png), a drum, a lion, a bell on the bed
(drowned-things.png). Every picture's last row is the screen's 224th.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_deep.py"""
import numpy as np
from PIL import Image

from np_art import pieces, save, trimmed
from np_settle import settled
from np_zone_causeway_painted import GREYED, HONEY, LINE, cut, drowned, masonry, tinted

FOOT = 224
LEFT, WIDTH, TOP = 124, 1040, 146
# the deep itself, which everything on the bed goes a little way into, and further the lower it lies
DEEP = np.array((18, 62, 66))
HAZE = (0, 0.5)

BANKS = {'cw-slope-left': 1, 'cw-slope-right': 5, 'cw-mound': 0, 'cw-heap': 4}
SMALL_BANKS = {'cw-slope-low': 1, 'cw-slope-foot': 5}
DRUM, FINIAL, LINTEL, JAR, LION, STAIR, BLOCKS, BELL = range(8)
# (which thing, its left offset, the screen's row under its foot)
THINGS = [(BLOCKS, 262, 218), (FINIAL, 278, 217), (DRUM, 318, 216), (STAIR, 676, 222), (JAR, 968, 214), (LION, 1008, 217),
          (BELL, 1074, 216), (BLOCKS, 1130, 218)]
# clear of the arch's key stone, only the tips of its crests over the line
NAGA = (561, 271)
# the light reaches its heads best: so much more of it on their rows, and none left at the last of these
HEADS_LIT, LIGHT_TO = (1.42, 1.3, 1.22), (190, 222)
# how near two colours of the banks may lie before they are one, and of the things
NEAR = 0.02
NEAR_THINGS = 0.025


def deepened(picture, top):
    """The rows under the line go into the water's own colour, more the deeper they lie."""
    pixels = np.asarray(picture).astype(float)
    rows = np.arange(picture.height) + top
    share = np.where(rows < LINE, 0, np.interp(rows, (LINE, FOOT), HAZE))[:, None, None]
    pixels[..., :3] = pixels[..., :3] * (1 - share) + DEEP * share
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def lit_heads(picture, foot):
    """The naga's heads a little lighter than its body, or nobody would find it in the water."""
    pixels = np.asarray(picture).astype(float)
    rows = np.arange(picture.height) + foot - picture.height
    share = np.where(rows < LINE, 0, np.interp(rows, LIGHT_TO, (1, 0)))[:, None, None]
    pixels[..., :3] *= 1 + (np.array(HEADS_LIT) - 1) * share

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def sunk(picture, foot=FOOT):
    return deepened(drowned(picture, foot - picture.height), foot - picture.height)


def banks(width):
    return pieces(masonry('c-banks', width), gap=2, smallest=60)


def deep():
    things = pieces(tinted(cut('drowned-things', 240), HONEY, GREYED), gap=2, smallest=40)
    naga = lit_heads(trimmed(masonry('c-naga', 94)), NAGA[1])
    out = Image.new('RGBA', (WIDTH, FOOT - TOP))
    for piece, left, foot in [(naga, *NAGA), *((things[which], left, foot) for which, left, foot in THINGS)]:
        laid = settled(sunk(piece, foot), NEAR_THINGS)
        out.alpha_composite(laid.crop((0, 0, laid.width, laid.height - max(0, foot - FOOT))), (left - LEFT, foot - piece.height - TOP))

    return out


if __name__ == '__main__':
    great, small = banks(210), banks(150)
    pictures = {name: settled(sunk(great[which]), NEAR) for name, which in BANKS.items()}
    pictures |= {name: settled(sunk(small[which]), NEAR) for name, which in SMALL_BANKS.items()}
    pictures['cw-deep'] = deep()
    for name, picture in pictures.items():
        print(save(picture, f'dress/{name}.png').name, picture.size)
