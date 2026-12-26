"""What the raft and the horse throw up on their run, cut out of its paintings into the strips of
src/data/gallop-water-sprites.js, two of a strip's pixels to one of the world's. The foam astern lies on
the lake and has its grain; what stands beside the raft and the horse has theirs, twice as fine.

    ~/flux3-env/bin/python np_water_raft.py [strip ...]
"""
import sys

from np_art import GAME
from np_spray import REWORK, cells, rows, strip, water

LAKE = GAME / 'sprites/lake'
PAINTED = 1536


def stern_foam():
    """Five of the painter's six (g-wake): the last is the first again. The heap of foam at the right of
    each lies against the last jar, its foot on one row."""
    painted = water(REWORK / 'g-wake.png', width=192)
    frames = []
    for top, foot in ((0, 21), (21, 41), (42, 63), (64, 84), (85, 104)):
        frame = painted.crop((0, top, 192, foot))
        frames.append(frame.crop(frame.getbbox()))

    return strip(frames, (166, 18), (165, 17), [(frame.width, frame.height) for frame in frames], grown=2)


def bow_wave():
    """Six of g-bow-b: it rises, curls over and breaks."""
    painted = water(REWORK / 'g-bow-b.png', width=384)
    frames = cells(painted, rows([67, 566, 1061], 416, (60, 204), (300, 440)), PAINTED)

    return strip(frames, (104, 36), (0, 35), [(0, frame.height - 1) for frame in frames])


def spray_fan():
    """Six of g-bow-b: thrown back from the hoof at its right foot, and falling."""
    painted = water(REWORK / 'g-bow-b.png', width=384)
    boxes = [(60, 500, 412, 700), (560, 500, 912, 700), (1108, 500, 1460, 700)]
    boxes += [(60, 750, 412, 949), (560, 750, 912, 949), (1088, 750, 1440, 949)]
    frames = cells(painted, boxes, PAINTED)

    return strip(frames, (88, 50), (87, 49), [(frame.width - 1, frame.height - 1) for frame in frames])


def hoof_spray():
    """The four crowns of w-spouts: what a fore hoof throws up."""
    painted = water(REWORK / 'w-spouts.png', width=288)
    boxes = [(780, 860, 952, 940), (964, 810, 1140, 940), (1142, 790, 1328, 940), (1332, 820, 1516, 940)]
    frames = cells(painted, boxes, PAINTED)

    return strip(frames, (36, 28), (18, 27), [(frame.width // 2, frame.height - 1) for frame in frames])


def great_spray():
    """Eight of g-sheet-b: the sheet of water as the rope is first drawn tight, its ring of foam still."""
    painted = water(REWORK / 'g-sheet-b.png', width=384)
    middles = [(200, 572, 950, 1332), (199, 576, 953, 1330)]
    feet = [(422, 424, 426, 430), (874, 874, 870, 870)]
    boxes = [(x - 184, foot - 320, x + 184, foot) for xs, all_feet in zip(middles, feet) for x, foot in zip(xs, all_feet)]
    frames = cells(painted, boxes, PAINTED)

    return strip(frames, (92, 78), (46, 77), [(46, frame.height - 1) for frame in frames])


STRIPS = {
    'np-stern-foam': stern_foam,
    'np-bow-wave': bow_wave,
    'np-spray-fan': spray_fan,
    'np-hoof-spray': hoof_spray,
    'np-great-spray': great_spray,
}


def main():
    for name in sys.argv[1:] or STRIPS:
        picture = STRIPS[name]()
        picture.save(LAKE / f'{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    main()
