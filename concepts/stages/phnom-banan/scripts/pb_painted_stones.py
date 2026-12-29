"""The small stones of the river, the Shrine Cave and the Naga Stair, cut out of one painting (chatgpt/small-stones); the
user's Pixelize makes the pixels, and one set of colours for the river's and one for the others.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_painted_stones.py
"""
import numpy as np
from PIL import Image, ImageOps

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes

RIVER, OTHERS = 15, 26
# as they lie in the painting, row by row: the name and how wide in the game
TOP = [('rb-rocks-a', 60), ('rb-rocks-b', 46), ('rb-chute', 40), ('zs-spires-34', 44)]
LOW = [('zs-spires-22', 34), ('zs-root-a', 30), ('st-spout', 31), (None, 0)]
# the outlet's frame inside its piece of wall, as shares of the piece: left, top, right, sill
FRAME = (0.12, 0.2, 0.89, 0.69)


FEET = 2


def pieces():
    painted = cleared(Image.open(MISSION / 'chatgpt/small-stones.png'))
    rows = sorted(boxes(painted), key=lambda box: box[3] > painted.height / 2)
    ordered = [*sorted(rows[:4]), *sorted(rows[4:])]
    named = [(name, wide, painted.crop(box)) for (name, wide), box in zip([*TOP, *LOW], ordered) if name]

    return [(name, piece, (wide, round(wide * piece.height / piece.width))) for name, wide, piece in named]


def framed(outlet):
    """the frame alone, and of what is under it only the moss: the wall behind them is the ground's own"""
    values = np.asarray(outlet).copy()
    tall, wide = values.shape[:2]
    left, top, right, sill = (round(share * size) for share, size in zip(FRAME, (wide, tall, wide, tall)))
    part = values[top:, left:right]
    below = part[sill - top:]
    red, green, blue = (below[..., i].astype(int) for i in range(3))
    below[~((green > red * 0.86) & (green > blue * 1.7))] = 0

    return Image.fromarray(part[:part[..., 3].any(1).nonzero()[0].max() + 1])


def build():
    named, made = pieces(), {}
    for sheet, colours, wet in (('river-stones', RIVER, True), ('small-stones', OTHERS, False)):
        group = [piece for piece in named if piece[0].startswith('rb-') == wet]
        made.update(zip([name for name, *_ in group], pixelized(sheet, [spec for _, *spec in group], colours)))

    made['st-spout'] = framed(made['st-spout'])
    made['zs-root-b'] = ImageOps.mirror(made['zs-root-a'])
    # these stand in water, so the dark line under their feet is cut off
    for name, whole in (('zs-foot', 'zs-spires-22'), ('zs-foot-tall', 'zs-spires-34')):
        made[name] = made[whole].crop((0, 0, made[whole].width, made[whole].height - FEET))
    for name, picture in made.items():
        save(picture, f'dress/{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    build()
