"""Bats that fly alone, one row each, every picture hung by its snout on the same spot of its cell:
the first few before the stream and the last after it (`bats-loose`: a near one, one behind it and a
far one), and the great ones that cross close before the picture (`bats-great`).

    ~/flux3-env/bin/python pb_stream_singles.py [trial folder]
"""
import sys

from PIL import Image

from pb_art import save
from pb_stream_bats import beat, great_beat, hazed, speck_beat

LOOSE = {'cell': (44, 36), 'nose': (4, 20)}
GREAT = {'cell': (72, 66), 'nose': (8, 48)}


def row_of(bats, shape):
    wide, deep = shape['cell']
    out = Image.new('RGBA', (wide * len(bats), deep))
    for i, (picture, (nose_x, nose_y)) in enumerate(bats):
        spot = (i * wide + shape['nose'][0] - nose_x, shape['nose'][1] - nose_y)
        if spot[1] < 0 or spot[1] + picture.height > deep or shape['nose'][0] - nose_x + picture.width > wide:
            raise ValueError(f'bat {i} of {picture.size} is cut by its cell')

        out.alpha_composite(picture, spot)

    return out


def stacked(rows):
    out = Image.new('RGBA', (max(row.width for row in rows), sum(row.height for row in rows)))
    top = 0
    for row in rows:
        out.alpha_composite(row, (0, top))
        top += row.height

    return out


if __name__ == '__main__':
    folder = f'{sys.argv[1]}/' if len(sys.argv) > 1 else 'fx/'
    behind = hazed(beat('back'), (44, 60, 70), 0.25)
    print(save(stacked([row_of(bats, LOOSE) for bats in (beat('mid'), behind, speck_beat())]), f'{folder}bats-loose.png'))
    print(save(row_of(great_beat(), GREAT), f'{folder}bats-great.png'))
