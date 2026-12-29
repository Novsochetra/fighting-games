"""What is seen through the hollows under the Shrine Cave's walk line: a lower gallery with its back
wall in the light off still water, pale dripstone standing in it."""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded
from pb_layers_cave_kit import TALL, mirrored, read
from pb_layers_day_kit import mix, rgb
from pb_zone_shrine_hollow import pool, teeth
from pb_zone_shrine_spires import group, in_shade

FROM, TO = 480, 800
ROOF, WATER = 176, 205
# the walk line lies lower than the dais on both its sides: nothing of this may stand over it
DAIS, LOW = (624, 784), 185
# the far gallery is this painting's middle, one way and then the other
SEEN = (142, 146, 302, 176)
DUSK, HAZE = '#24494f', '#6fb0a6'
# (offset of the group, its stones: middle, height, width at the foot)
STANDING = [
    (512, [(12, 11, 7), (5, 17, 8), (18, 6, 6)]),
    (548, [(5, 9, 6), (11, 14, 7)]),
    (632, [(16, 12, 7), (8, 21, 9), (23, 7, 6), (2, 8, 5)]),
    (678, [(4, 8, 6), (10, 12, 6)]),
    (712, [(6, 10, 7), (14, 18, 8), (21, 9, 6)]),
    (744, [(4, 13, 7), (10, 7, 6)]),
]


def back(canvas):
    """The far end of the gallery, paler toward the water, its roof in ragged shade."""
    view = read('cavern-deep', 418).crop(SEEN).convert('RGB')
    view = np.concatenate([np.asarray(view), np.asarray(mirrored(view))], axis=1).astype(float)
    brow = teeth(TO - FROM, 44, 9)
    for i in range(TO - FROM):
        roof = ROOF if DAIS[0] <= FROM + i < DAIS[1] else LOW
        for row in range(roof, TALL):
            colour = view[min(row - ROOF, view.shape[0] - 1), i % view.shape[1]]
            colour = mix(colour, rgb(HAZE), round((0.2 + (row - ROOF) / 60) * 8) / 8)
            if row < roof + 5 + brow[i]:
                colour = rgb(DUSK)

            canvas[row, i] = (*colour.round().astype(np.uint8), 255)


def stones(canvas):
    whole = Image.fromarray(canvas, 'RGBA')
    for x, standing in STANDING:
        piece = group(standing, in_shade(0.14), x)
        whole.alpha_composite(piece, (x - FROM, WATER + 1 - piece.height))

    return np.asarray(whole).copy()


def under():
    canvas = np.zeros((TALL, TO - FROM, 4), np.uint8)
    back(canvas)
    canvas = stones(canvas)
    pool(canvas, (0, np.zeros(TO - FROM, int), WATER), TALL, 14)

    return folded(Image.fromarray(canvas, 'RGBA'), 32)


if __name__ == '__main__':
    save(under(), 'shrine-lower.png')
