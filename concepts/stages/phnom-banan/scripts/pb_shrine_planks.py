"""The diggers' planks at the end of the Shrine Cave that give way under him: old boards side by side on two bolted beams,
cut out of the painting of the mine's timber (chatgpt/mine-rail) and aged. The user's Pixelize makes the pixels.

    ~/flux3-env/bin/python -B pb_shrine_planks.py     # writes ride/pb-fall-planks.png and ride/pb-fall-planks-sagging.png
"""
import numpy as np
from PIL import Image

from pb_art import cleared, save
from pb_layers_cave_kit import CHATGPT
from pb_one_sheet import SPOTS, pixelized
from pb_painted_parts import LIGHT

COLOURS = 14
WIDE, TALL, TOP, THICK = 112, 24, 8, 9
SAG = 4
# how much of the painting's orange is left in old wood, and its light
AGED = 0.55, 0.92
# in the painting: the grain of the prop's beam, and the head of a post with its bolt
BEAM, HEAD = (706, 480, 934, 524), (645, 462, 703, 532)
# each board: where it lies, how long it is, how far into the beam it is cut, turned round or not, and how it lies askew
BOARDS = [(0, 26, 90, True, 0), (25, 31, 0, False, 1), (55, 34, 50, True, 0), (88, 24, 20, False, 1)]
BEAMS = (20, 82)
# the board that breaks as they sag
SPLIT = 2


def aged(painted, box):
    piece = painted.crop(box)
    values = np.asarray(piece).astype(float)
    grey = (values[..., :3] @ LIGHT)[..., None]
    values[..., :3] = ((grey + (values[..., :3] - grey) * AGED[0]) * AGED[1]).clip(0, 255)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def laid(out, piece, x, y, size):
    out.alpha_composite(piece.resize((size[0] * SPOTS, size[1] * SPOTS), Image.BOX), (x * SPOTS, y * SPOTS))


def fallen(x, sag):
    """How far the floor has given way there: most in its middle."""
    return round(sag * (1 - abs(x - WIDE / 2) / (WIDE / 2)) ** 0.8)


def cover(painted, sag=0):
    out = Image.new('RGBA', (WIDE * SPOTS, TALL * SPOTS))
    head = aged(painted, HEAD)
    for x in BEAMS:
        laid(out, head, x, TOP + 5 + fallen(x, sag), (10, 11 - fallen(x, sag)))
    for number, (x, long, into, turned, askew) in enumerate(BOARDS):
        left, top, right, bottom = BEAM
        piece = aged(painted, (left + into, top, min(right, left + into + round(long * (bottom - top) / THICK)), bottom))
        piece = piece.transpose(Image.FLIP_LEFT_RIGHT) if turned else piece
        row = TOP + fallen(x + long / 2, sag)
        if sag and number == SPLIT:
            middle = piece.width // 2
            laid(out, piece.crop((0, 0, middle, piece.height)), x, row + 1, (long // 2 - 1, THICK))
            laid(out, piece.crop((middle, 0, piece.width, piece.height)), x + long // 2 + 2, row - 1, (long // 2 - 2, THICK))
        else:
            laid(out, piece, x, row + askew, (long, THICK - askew))

    return out


def build():
    painted = cleared(Image.open(CHATGPT / 'mine-rail.png'))
    covers = {'pb-fall-planks': cover(painted), 'pb-fall-planks-sagging': cover(painted, SAG)}
    done = pixelized('shrine-planks', [(picture, (WIDE, TALL)) for picture in covers.values()], COLOURS)
    for name, picture in zip(covers, done):
        save(picture, f'ride/{name}.png')


if __name__ == '__main__':
    build()
