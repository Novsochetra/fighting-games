"""The diver as he comes out of the lake and up on the raft: the five poses of chatgpt/rework/g-climb.png,
cut plainly by the owner's Pixelize (np_prow_cut.py), one of the raiders' sheets' pixels to two of the
painter's. All are held at the row his hands lie on: the lake's face in the first two, the deck's edge in
the others.

    ~/flux3-env/bin/python np_gallop_climb.py [--look <picture>]
"""
import sys

from PIL import Image

from np_fit import onto, palette_of
from np_gallop_horse import LAKE, row
from np_prow_cut import Pose, cut

SIZE = 6.43
# the painting's row under the hands, and for each pose its box, the column between its hands, his eye
EDGE = 348
POSES = (
    ((70, 170, 360, 380), 200, (252, 256)),
    ((500, 100, 790, 380), 630, (677, 195)),
    ((930, 60, 1240, 630), 1041, (1111, 150)),
    ((1350, 70, 1655, 595), 1460, (1557.5, 153)),
    ((1785, 100, 2150, 365), 1858, (1999, 154)),
)
CELL, ANCHOR = (124, 132), (60, 48)
COLOURS = 48


def held(place, box, hands, eye):
    figure, (ahead, floor), _ = cut(Pose('g-climb', box, SIZE, (hands, EDGE), (eye,)), f'climb{place}')
    cell = Image.new('RGBA', CELL)
    cell.paste(figure, (ANCHOR[0] - ahead, ANCHOR[1] - floor))

    return cell


def main():
    sheet = row([held(place, *pose) for place, pose in enumerate(POSES)])
    sheet = onto(sheet, palette_of([sheet], COLOURS).round())
    sheet.save(sys.argv[-1] if '--look' in sys.argv else LAKE / 'np-climb.png', optimize=True)


if __name__ == '__main__':
    main()
