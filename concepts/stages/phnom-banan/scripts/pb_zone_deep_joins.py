"""The Deep's roof where a ride's wall meets it: a bed of loose stones lies on the slab, the same stones its edges are made
of (chatgpt/ground/deep-block-warm), so neither way in or out shows the ruled line on which one picture stops and the other
begins. The user's Pixelize makes the pixels.

    ~/flux3-env/bin/python -B pb_zone_deep_joins.py     # writes ride/dp-join-fall.png and ride/dp-join-hoist.png
"""
import numpy as np
from PIL import Image

from pb_art import cleared, grown, save
from pb_one_sheet import SPOTS, pixelized
from pb_painted_parts import GROUND, LIGHT, boxes
from pb_zone_deep_map import LEFT, RIGHT, ROOF, at, runs

UP = 34
WIDE = RIGHT - LEFT
COLOURS = 16
# painted pixels to one of the game's: a little smaller than in the tiles, as they lie loose
PAINTED = 8.5
# the block's own dark between its stones, and how light a stone is at least
GAP, STONE = (32, 26, 27, 255), 50
# from offset, to offset: the fall comes down at the zone's left end, the hoist goes up at its right
STRIPS = {'fall': (LEFT, 660), 'hoist': (660, at(65) - 9)}
# rows of stones from the far one to the near one: the row their feet stand on, and how far they lie over each other
ROWS = ((24, 3), (30, 4), (UP + 1, 5))
SEED = 11


def closed():
    mask = np.zeros(WIDE, bool)
    for start, end, rise in runs(ROOF):
        mask[max(0, start - LEFT):max(0, end - LEFT)] |= rise is not None

    return mask


def stones():
    """The block's rough stones one by one, each with its dark outline, at two spots for each game pixel."""
    block = np.asarray(cleared(Image.open(GROUND / 'deep-block-warm.png'))).copy()
    light = block[..., :3] @ LIGHT
    # the pale stones he walks on are far lighter, and stay out
    alone = block.copy()
    alone[(light < STONE) | (block[..., 3] == 0)] = 0
    out = []
    for left, top, right, bottom in boxes(Image.fromarray(alone, 'RGBA')):
        shape = alone[top:bottom, left:right]
        if shape[..., 3].sum() == 0 or np.median(shape[shape[..., 3] > 0] @ [*LIGHT, 0]) > 130:
            continue
        cell = np.zeros((bottom - top + 16, right - left + 16, 4), np.uint8)
        cell[grown(np.pad(shape[..., 3] > 0, 8), 7)] = GAP
        inner = cell[8:-8, 8:-8]
        inner[shape[..., 3] > 0] = shape[shape[..., 3] > 0]
        size = [max(1, round(side * SPOTS / PAINTED)) for side in (cell.shape[1], cell.shape[0])]
        out.append(Image.fromarray(cell, 'RGBA').resize(size, Image.BOX))

    return out


def strip():
    chance, pieces = np.random.default_rng(SEED), stones()
    out = Image.new('RGBA', (WIDE * SPOTS, UP * SPOTS))
    out.paste(GAP, (0, (UP - 9) * SPOTS, out.width, out.height))
    for foot, over in ROWS:
        x, last = -int(chance.integers(4, 30)), None
        while x < out.width:
            number = int(chance.choice([one for one in range(len(pieces)) if one != last]))
            piece = pieces[number]
            piece = piece.transpose(Image.FLIP_LEFT_RIGHT) if chance.random() < 0.3 else piece
            place = Image.new('RGBA', out.size)
            place.paste(piece, (x, foot * SPOTS - piece.height + int(chance.integers(-3, 4))))
            out.alpha_composite(place)
            x, last = x + piece.width - over * SPOTS, number
    values = np.asarray(out).copy()
    values[values[..., 3] < 128] = 0
    values[values[..., 3] > 0, 3] = 255
    values[:, ~np.repeat(closed(), SPOTS)] = 0

    return Image.fromarray(values, 'RGBA')


def thirds(half):
    return [half.crop((left, 0, min(left + 480 * SPOTS, half.width), half.height))
            for left in range(0, half.width, 480 * SPOTS)]


def main():
    whole = strip()
    halves = [whole.crop(((first - LEFT) * SPOTS, 0, (last - LEFT) * SPOTS, whole.height))
              for first, last in STRIPS.values()]
    parts = [part for half in halves for part in thirds(half)]
    done = pixelized('deep-joins', [(one, (one.width // SPOTS, UP)) for one in parts], COLOURS)
    for name, half in zip(STRIPS, halves):
        out = Image.new('RGBA', (half.width // SPOTS, UP))
        for left in range(0, out.width, 480):
            out.paste(done.pop(0), (left, 0))
        save(out, f'ride/dp-join-{name}.png')


if __name__ == '__main__':
    main()
