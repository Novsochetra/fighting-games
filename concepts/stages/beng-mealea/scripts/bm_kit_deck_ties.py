"""What holds the baulks together: pegs, nails and rope, set into an array of tones that wraps."""
import numpy as np


def spot(tones, x, y):
    return int(y) % tones.shape[0], int(x) % tones.shape[1]


def peg(tones, x, y, tone=5.0):
    """The end of a wooden peg, two pixels, its hole dark on the right and under it."""
    for across, down, mark in ((0, 0, tone), (1, 0, tone - 1.4), (0, 1, tone - 1.8)):
        tones[spot(tones, x + across, y + down)] = mark

    for across, down in ((1, 1), (2, 1), (1, 2)):
        tones[spot(tones, x + across, y + down)] = 0.4


def nail(tones, x, y):
    tones[spot(tones, x, y)] = 0.3
    tones[spot(tones, x, y + 1)] += 0.8


TURN = ((4, 3, 2), (3, 3, 1.6), (1, 1, 0.6))


def lashing(tones, rope, box, turns, slope=0.26, tail=0):
    """Rope wound round a post, `box` its (left, top, how wide): each turn slants, two rows lit on their left
    third and shaded on their right one, a dark line between two; its shade on the wood; a knot."""
    left, top, wide = box
    for across in range(-1, wide + 1):
        third = 0 if across < wide * 0.3 else 1 if across < wide * 0.75 else 2
        slant = int(round((wide - across) * slope))
        for row in range(turns * 3 - 1):
            rope[spot(rope, left + across, top + slant + row)] = TURN[row % 3][third]

        tones[spot(tones, left + across, top + slant + turns * 3 - 1)] = 0
        tones[spot(tones, left + across, top + slant - 1)] = 1
        tones[spot(tones, left + wide + 1, top + across + 3)] = 1

    knot(rope, left + wide // 2 - 2, top + turns * 3 // 2, tail)


def crossed(tones, rope, box):
    """The lashing that holds a beam to a post: two turns one way over two the other, a square of rope with
    no knot to be seen."""
    left, top, wide = box
    for slope in (0.7, -0.7):
        for turn in (0, 4):
            for across in range(-1, wide + 1):
                down = top + turn + round((across if slope > 0 else wide - across) * abs(slope))
                light = 0.5 if slope < 0 else 0
                for row, tone in enumerate((3.8, 2.6, 0.6)):
                    rope[spot(rope, left + across, down + row)] = tone + light * (tone > 1) - (across > wide * 0.7) * 0.9

    for across in range(wide + 2):
        tones[spot(tones, left + across, top + round(wide * 0.7) + 8)] = 0


def loose(tones, rope, box, long):
    """Two turns and a half that slipped, and the end of the rope let down beside the post."""
    left, top, wide = box
    lashing(tones, rope, box, 2, 0.45)
    hung(rope, left + wide - 1, top + 5, long, 1.4, left)


KNOT = ('.0440.', '044430', '043320', '032210', '.0210.')


def knot(rope, x, y, tail):
    """A hitch, dark round its edge, and the short end under it."""
    for down, line in enumerate(KNOT):
        for across, mark in enumerate(line):
            if mark != '.':
                rope[spot(rope, x + across, y + down)] = float(mark)

    for step in range(tail):
        column = x + 2 + (step > tail // 2)
        rope[spot(rope, column, y + len(KNOT) + step)] = 4 - step * 0.2
        rope[spot(rope, column + 1, y + len(KNOT) + step)] = 1


def bound(rope, x, top, thick):
    """Rope made fast round a beam that lies: two turns close together, bent out of sight over its arris, and
    the hitch under them that the hanging end leaves from."""
    for turn, across in enumerate((-2, 1)):
        for row in range(thick):
            light = 0.6 if row == 0 else 0 if row < thick * 0.6 else -0.9
            for step, tone in enumerate((3.6, 2.8, 1)):
                rope[spot(rope, x + across + step, top + row)] = max(tone + light - turn * 0.4, 0.6)

    knot(rope, x - 2, top + thick - 1, 0)


def hung(rope, x, top, long, sway=1.0, turn=0.0):
    """A rope that hangs: two pixels, the light on its left strand and the shade on its right, the lay of
    it crossing both, its end teased out."""
    for row in range(long):
        column = x + round(np.sin(row * 0.13 + turn) * sway)
        twist = (row % 5 == 4) * 0.8
        rope[spot(rope, column, top + row)] = 3.8 - twist - row / long * 0.4
        rope[spot(rope, column + 1, top + row)] = 1.6 - twist * 0.5

    rope[spot(rope, column - 1, top + long)] = 2.6
    rope[spot(rope, column + 2, top + long)] = 1.6
