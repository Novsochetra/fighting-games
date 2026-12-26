"""What is only a few pixels across in the air and on the lake, each cut from a painting: butterflies
and dragonflies (`life-insects`), petals that fall (`water-plants`) and the silver carp that leaps
(`life-fish-r2b`). The leaves are np_air_leaves.py's.

    fx/air-<name>-<frame>    facing right

    ~/flux3-env/bin/python np_small_critters.py
"""
import numpy as np
from PIL import Image

import np_art
from np_art import save
from np_small_cut import centred, lifted

INSECTS = np_art.RAW / 'neak-pean/np-life-insects_00001_.png'
FISH = np_art.RAW / 'round-2/neak-pean/np-life-fish-r2b_00001_.png'
PLANTS = np_art.RAW / 'neak-pean/np-water-plants_00001_.png'

GOLD_OPEN, GOLD_SIDE = (26, 412, 224, 562), (272, 400, 404, 568)
WHITE_SIDE, WHITE_OPEN = (652, 400, 784, 568), (844, 326, 928, 422)
# the wings at their three beats, each at its width in the game
BUTTERFLIES = {
    'gold': ((GOLD_OPEN, 7), (GOLD_SIDE, 5), (GOLD_SIDE, 4)),
    'white': ((WHITE_OPEN, 5), (WHITE_SIDE, 5), (WHITE_SIDE, 4)),
}
DRAGONFLIES = {
    'blue': [(38, 226, 254, 346), (302, 226, 520, 346), (566, 224, 784, 346)],
}
BUD = (672, 144, 768, 246)
# the bud's green and its dark outline, dried to olive: what falls is old
DRIED = ((172, 170, 118), (146, 142, 96))
ARC = {'up': ((172, 26, 472, 276), 14), 'level': ((512, 66, 852, 228), 17), 'down': ((884, 10, 1196, 260), 14)}


def butterflies():
    out = {}
    for kind, beats in BUTTERFLIES.items():
        frames = centred([lifted(INSECTS, box, wide=wide, colours=6) for box, wide in beats], 'middle')
        out.update({f'air-butterfly-{kind}-{i}': frame for i, frame in enumerate(frames)})

    return out


def dragonflies():
    out = {}
    for kind, boxes in DRAGONFLIES.items():
        frames = centred([lifted(INSECTS, box, wide=10, colours=8) for box in boxes], 'middle')
        out.update({f'air-dragonfly-{kind}-{i}': frame for i, frame in enumerate(frames)})

    return out


def falling(piece):
    """It turns over as it comes down, by quarter turns, which move no pixel off its grid; then it lies."""
    turns = [piece, piece.transpose(Image.Transpose.ROTATE_90), piece.transpose(Image.Transpose.ROTATE_180)]

    return [*centred(turns, 'middle'), piece.transpose(Image.Transpose.ROTATE_90) if piece.height > piece.width
            else piece]


def petal():
    pixels = np.asarray(lifted(PLANTS, BUD, tall=4, colours=4)).copy()
    red, green, blue, there = (pixels[..., i].astype(int) for i in range(4))
    dark = red + green + blue < 200
    for part, tone in zip(((green > red + 20) & ~dark, dark), DRIED):
        pixels[part & (there > 0), :3] = tone

    *turns, lying = falling(Image.fromarray(pixels))

    return {**{f'air-petal-{i}': turn for i, turn in enumerate(turns)}, 'air-petal-lying': lying}


def leaping():
    return {f'air-leap-{name}': lifted(FISH, box, wide=wide, colours=10) for name, (box, wide) in ARC.items()}


def build():
    return {**butterflies(), **dragonflies(), **petal(), **leaping()}


if __name__ == '__main__':
    pictures = build()
    for name, picture in pictures.items():
        save(picture, f'fx/{name}.png')

    print(len(pictures), 'critters')
