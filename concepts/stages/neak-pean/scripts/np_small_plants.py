"""The lotus other cutters cut their own from, out of the painted sheet the pools' garden shares with it:
the lotus on its long stem (`lotus-sway`).

    dress/lotus-a-0..2

    ~/flux3-env/bin/python np_small_plants.py
"""
from PIL import Image

from np_art import save
from np_small_cut import CHATGPT, lifted

SWAY = CHATGPT / 'lotus-sway.png'
# the leaning frames of the lotus: left, upright, right
LOTUS = ((584, 74, 1040, 648), (40, 72, 488, 648), (1138, 92, 1592, 648))
PADS, PADS_BLOOM = (56, 96, 408, 346), (976, 128, 1320, 330)


def shared(pictures, width, height, places):
    """Each frame's pieces on one canvas, each by its middle and the row its foot is on."""
    out = []
    for frame in pictures:
        canvas = Image.new('RGBA', (width, height))
        for piece, (middle, foot) in zip(frame, places):
            left = max(0, min(width - piece.width, middle - piece.width // 2))
            canvas.alpha_composite(piece, (left, max(0, foot - piece.height)))

        out.append(canvas)

    return out


def swayed(box_of, tall):
    return [lifted(SWAY, box, tall=tall, colours=16) for box in box_of]


def lotus():
    """The painted lotus with its bud."""
    swayed = [lifted(SWAY, box, tall=46, colours=16) for box in LOTUS]

    return {'lotus-a': shared([[one] for one in swayed], 52, 49, [(26, 49)])}


def build():
    frames = {f'{name}-{i}': frame for name, group in lotus().items() for i, frame in enumerate(group)}

    return {f'dress/{name}': picture for name, picture in frames.items()}


if __name__ == '__main__':
    for name, picture in build().items():
        save(picture, f'{name}.png')
        print(name, *picture.size)
