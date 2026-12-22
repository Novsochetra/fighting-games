"""The two posts the rope bridge hangs on: the village's, of old timber with the lamp on it, and the
hill's, of the cut's own blocks. What binds the ropes to them is laid by hand: a few turns aslant,
none as wide as the next, drawn into a knot, so that neither reads as a row of bars."""
import numpy as np

from pd_crossings_boats import burn
from pd_crossings_stages import bracket, wood
from pd_crossings_tools import GLASS, ROPE, bar, blank, cut, dot, few, lamplit, lay, lay_rope, own
from pd_zone_cut_pier import bridge_pier

# both posts stand on row 52, the bridge's first column just past the near one's right edge, the far
# one's left edge just past its last
FOOT = 52
LAMP = (9, 28)
# the near post's shaft: its first column and row, its wood from dark to light, and how that goes
# round it
SHAFT = 20
TOP = 2
WOOD = [(20, 22, 28), (34, 37, 41), (50, 52, 51), (68, 68, 62), (90, 86, 75), (142, 134, 112)]
ROUND = (0, 3, 4, 4, 3, 3, 2, 2, 1, 0)


def turn(canvas, span, row, rise, thick=2):
    """One turn of rope across `span`, its far end `rise` rows lower, swelling out in the middle."""
    left, right = span
    wide = right - left - 1
    for x in range(left, right):
        share = (x - left) / wide
        y = row + round(rise * share + 1.2 * np.sin(np.pi * share))
        lit = 4 if (x + y) % 4 < 2 else 3
        dot(canvas, x, y, ROPE[lit - (share > 0.6)])
        for down in range(1, thick):
            dot(canvas, x, y + down, ROPE[2 if (x + y) % 4 else 1])
        dot(canvas, x, y + thick, ROPE[0])


def loose_end(canvas, x, top, long, sway=1):
    """The end left over, hanging: twisted, and frayed at its tip."""
    for step in range(long):
        column = x + round(sway * np.sin(step / 3.2))
        dot(canvas, column, top + step, ROPE[4 if step % 3 else 2])
        dot(canvas, column + 1, top + step, ROPE[1])
    dot(canvas, x + sway, top + long, ROPE[2])
    dot(canvas, x - 1 + sway, top + long + 1, ROPE[3])


def bow(canvas, x, y):
    """The knot the turns are drawn into."""
    for row, tones in enumerate(((0, 3, 4, 0), (3, 4, 3, 1), (2, 3, 2, 1), (0, 1, 1, 0))):
        for column, tone in enumerate(tones):
            dot(canvas, x + column, y + row, ROPE[tone])


def hank(canvas, x, y):
    """A spare length of rope thrown over a peg on the post's far side: two loops of it hang there,
    one longer than the other."""
    for column in range(-3, 3):
        dot(canvas, x + column, y, WOOD[4 if column < 2 else 5])
        dot(canvas, x + column, y + 1, WOOD[0])
    for left, right, long in ((0, 4, 13), (1, 3, 9)):
        for row in range(long):
            dot(canvas, x + left, y - 1 + row, ROPE[4 if row % 3 else 2])
            dot(canvas, x + right, y + row, ROPE[2 if row % 3 else 1])
        for column in range(left, right + 1):
            dot(canvas, x + column, y + long - (column in (left, right)), ROPE[3 - (column > left + 1)])
    for column in range(1, 4):
        dot(canvas, x + column, y - 1, ROPE[4 - (column > 2)])


def bare_shaft(tall):
    """The post's bare wood: round, lit from the storm's side, its grain running down it in streaks
    of uneven length, its head sawn aslant and worn, wet at its foot."""
    rng = np.random.default_rng(11)
    out = blank(len(ROUND), tall)
    for x, level in enumerate(ROUND):
        row = 0
        while row < tall:
            long = int(rng.integers(4, 13))
            step = int(rng.choice((-1, 0, 0, 1))) if 0 < x < len(ROUND) - 1 else 0
            out[row:row + long, x] = (*WOOD[max(0, min(len(WOOD) - 1, level + step))], 255)
            row += long

    for x in range(len(ROUND)):
        lip = round(x * 0.3)
        out[:lip, x] = 0
        out[lip, x] = (*WOOD[5 if 0 < x < 7 else 0], 255)
    for row, x in enumerate((6, 6, 6, 5, 5, 5, 6, 6), 3):
        out[row, x] = (*WOOD[0], 255)
    out[-4:, 1:-1, :3] = (out[-4:, 1:-1, :3] * 0.72).astype(np.uint8)

    return out


def near_post():
    """The post at the bridge's head: a lamp on the bank's side, a stay to the ground behind it, the
    hand rope and the deck's rope made fast to it, and a spare rope thrown over a peg."""
    canvas = blank(36, 62)
    for i in range(27):
        dot(canvas, 21 - i // 2, FOOT - 27 + i, ROPE[3 if i % 3 else 1])
        dot(canvas, 22 - i // 2, FOOT - 27 + i, ROPE[0])

    bracket(canvas, 6, 21, FOOT - 37)
    raw = own('canal-banks')
    lay(canvas, cut(raw, 53, 66, 63, 85), 4, FOOT - 34)
    canvas = wood(canvas)
    lay(canvas, bare_shaft(FOOT - TOP), SHAFT, TOP)

    round_it = (SHAFT - 1, SHAFT + 11)
    turn(canvas, round_it, FOOT - 30, 4)
    turn(canvas, round_it, FOOT - 26, 3, 3)
    turn(canvas, round_it, FOOT - 19, -2, 1)
    bow(canvas, SHAFT + 2, FOOT - 27)
    loose_end(canvas, SHAFT + 3, FOOT - 23, 12)
    lay_rope(canvas, [FOOT - 28, FOOT - 27, FOOT - 27, FOOT - 27, FOOT - 26, FOOT - 26], 30, 2)
    lay_rope(canvas, [FOOT + 5] * 8, 28, 1)
    hank(canvas, SHAFT + 10, TOP + 6)

    canvas = few(lamplit(canvas, LAMP, 30, 0.36), 28)
    bar(canvas, (6, FOOT - 26, 12, FOOT - 21), GLASS[1])
    burn(canvas, (7, FOOT - 25))

    return canvas


def far_post():
    """The hill's: a pillar of the cut's own sawn blocks seen flat, the ropes lashed round it."""
    pillar = bridge_pier()
    canvas = blank(26, 62)
    lay(canvas, pillar, 6, FOOT - pillar.shape[0])
    round_it = (5, 23)
    turn(canvas, round_it, FOOT - 28, -4, 3)
    turn(canvas, round_it, FOOT - 24, -3)
    turn(canvas, round_it, FOOT - 21, 2, 1)
    bow(canvas, 16, FOOT - 31)
    loose_end(canvas, 17, FOOT - 27, 13, -1)
    lay_rope(canvas, [FOOT - 26, FOOT - 26, FOOT - 27, FOOT - 27, FOOT - 28], 0, 2)
    lay_rope(canvas, [FOOT + 5] * 8, 0, 1)

    return few(canvas, 40)
