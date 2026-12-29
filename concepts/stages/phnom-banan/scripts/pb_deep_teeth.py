"""What the Deep's rock wears over its own tiles: the stone teeth under its roof (chatgpt/ground/deep-teeth-warm); and behind
the tiles the dark wall of the crystal passage, out of the painting of the rock (chatgpt/ground/deep-wall-warm), its edge
ragged. The user's Pixelize makes the pixels of both.

    ~/flux3-env/bin/python -B pb_deep_teeth.py       # writes dress/dp-teeth-0 to 2.png and dress/dp-bay.png
"""
import numpy as np
from PIL import Image

from pb_art import cleared, save
from pb_one_sheet import pixelized
from pb_painted_backs import cut
from pb_painted_parts import GROUND, boxes, quieter
from pb_zone_deep_bay import GAPS, WALL, shape
from pb_zone_deep_map import LEFT, RIGHT, ROOF, TALL, row_of, runs

SLICE = 484
BAY = 672, 888
DARK = 0.1, 0.62
COLOURS = 16
# a little quieter than the ledges he walks on
QUIET = 0.15, 0.9
TONE = np.array([0.98, 1.0, 1.03])
# painted pixels to one of the game's; the largest tooth is drawn a little smaller
SPOTS = 5.0
LARGE = {5: 6.4, 1: 6.0}
# how many rows of a group's own rock stay up in the roof
UP = 11
# the painting's groups from the top left: 0 five teeth, 1 one long, 2 three, 3 a broken stump, 4 four, 5 the largest,
# 6 six small, 7 two, 8 one between two small, 9 four wide; each with its middle from the zone's wall, mirrored or not
HUNG = [
    (0, -262, True), (8, -206, False), (7, -160, False), (9, -96, True), (1, -30, False),
    (3, 150, False), (6, 196, False), (4, 300, False), (7, 352, True), (9, 402, False),
    (3, 452, True), (8, 492, False), (2, 530, False), (0, 578, True), (5, 672, True), (7, 744, True),
    (3, 794, False), (4, 902, True), (8, 944, False), (9, 988, True), (7, 1032, False),
]


def groups():
    painted = quieter(cleared(Image.open(GROUND / 'deep-teeth-warm.png')), *QUIET)
    values = np.asarray(painted).astype(float)
    values[..., :3] = (values[..., :3] * TONE).clip(0, 255)
    painted = Image.fromarray(values.astype(np.uint8), 'RGBA')
    places = sorted(boxes(painted), key=lambda box: (box[1] > painted.height // 2, box[0]))
    assert len(places) == 10, places
    parts = []
    for number, box in enumerate(places):
        spots = LARGE.get(number, SPOTS)
        parts.append((painted.crop(box), (round((box[2] - box[0]) / spots), round((box[3] - box[1]) / spots))))

    return pixelized('deep-teeth', parts, COLOURS)


def underside_at(x):
    return next((None if rise is None else row_of(rise) for start, end, rise in runs(ROOF) if start <= x < end), None)


def teeth():
    out = Image.new('RGBA', (RIGHT - LEFT, TALL))
    pieces = groups()
    for number, middle, flip in HUNG:
        row = underside_at(middle)
        piece = pieces[number].transpose(Image.FLIP_LEFT_RIGHT) if flip else pieces[number]
        if row is not None:
            out.alpha_composite(piece, (max(0, middle - LEFT - piece.width // 2), max(0, row - UP)))

    return out


def bay():
    left, right = BAY
    region = shape(WALL)
    for gap in GAPS:
        region &= ~shape(gap)
    wall = pixelized('deep-bay', [cut('deep-wall-warm', DARK, (right - left, TALL), (60, 20))], COLOURS)[0]
    values = np.asarray(wall).copy()
    values[~region[:, left - LEFT:right - LEFT]] = 0

    return Image.fromarray(values, 'RGBA')


def build():
    whole = teeth()
    for number, left in enumerate(range(0, whole.width, SLICE)):
        save(whole.crop((left, 0, left + SLICE, TALL)), f'dress/dp-teeth-{number}.png')
    save(bay(), 'dress/dp-bay.png')


if __name__ == '__main__':
    build()
