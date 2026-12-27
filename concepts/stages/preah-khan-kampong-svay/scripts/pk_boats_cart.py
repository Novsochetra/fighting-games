"""Writes the raiders' ox-cart: ox-cart.png, sixteen frames of the trot and eight of standing, its fighting stage
raised a whole storey so that it stands over the bull's deck, and prints the numbers the game needs.
"""
import numpy as np

from pk_boats_brown import browned, far_brown
from pk_boats_lib import LINE, blank, mask_of, over, ringed, swept
from pk_boats_light import far_side, folded
from pk_boats_load import ORIGIN, SIZE, Pots, Sacks
from pk_boats_ox import BODY, FRAMES, SOLES, STANDS, ox_parts, standing, trotting
from pk_boats_sheet import boxed, packed, saved
from pk_boats_timber import beam, carts, lashing, rail
from pk_boats_wheel import emptied, turned_wheel

# how much higher the new storey stands
STOREY = 38
DECK = (26, 152)
DECK_ROW = 38
TURN = 180 / FRAMES
POSTS = (31, 81, 140)
COLOURS = 32
CREAM, BROWN = (236, 200, 140), (142, 84, 56)


class Cart(list):
    """The four painted walkers with their ox and cart, the load on this one, and the shade its ox's far legs take and
    the colour of his tail.
    """

    def __init__(self, cells, load=Pots, shade=far_side, hide=CREAM):
        super().__init__(cells)
        self.load = load(self)
        self.shade = shade
        self.hide = hide

    def ox(self):
        return ox_parts([on_canvas(cell) for cell in self], ORIGIN, self.shade)


def on_canvas(cell):
    return over(blank(*SIZE), cell, *ORIGIN)


def bay(cell):
    """Posts and braces between two floors, as they were painted."""
    return cell[51:85, 24:178].copy()


def uncoiled(part, cell):
    """The coil of rope off its peg, and what was behind it."""
    part[:28, 110 - 24:140 - 24] = 0
    over(part, cell[51:78, 41:48], 132 - 24, 0)

    return over(part, cell[51:62, 73:83], 122 - 24, 0)


def unladen(part):
    """The jars gone from the box."""
    part[15:, 48 - 24:81 - 24] = 0
    part[15:, 93 - 24:121 - 24] = 0

    return part


def upper_bay(cells):
    part = unladen(bay(cells[1])[:29])
    part[26:, :8] = 0

    return part if cells.load.painted else uncoiled(part, cells[1])


def floor_of(cells, out, row, left, width, joints):
    x, y = ORIGIN
    over(out, beam(cells, width, joints, foot=49), x + left, y + row)
    for i, post in enumerate(POSTS):
        over(out, lashing(cells, i), x + post, y + row)


def stage(cells):
    """The cart without its ox: the painted box, two floors over it, the wheel's window left for the spokes."""
    x, y = ORIGIN
    out = on_canvas(cells[0])
    ox = grown(mask_of(out.shape, [(a + x, b + y) for a, b in BODY]), 2)
    below = np.arange(SIZE[1])[:, None] >= y + 113
    right = np.arange(SIZE[0])[None, :] >= x + 118
    out[ox | (below & right)] = 0
    out[:y + 83] = 0

    lower = uncoiled(bay(cells[0]), cells[0])
    over(out, lower if cells.load.painted else unladen(lower), x + 24, y + 49)
    out[ox] = 0
    posts_down(cells[0], out)
    cells.load.lay(out)
    upper = blank(*SIZE)
    cells.load.lay_over(upper)
    over(out, over(upper, upper_bay(cells), x + 24, y + 49 - STOREY))
    floor_of(cells, out, DECK_ROW, 28, 146, [52, 101])
    over(out, rail(cells, (0, 20, 40)), x + 28, y + DECK_ROW - STOREY - 14)
    floor_of(cells, out, DECK_ROW - STOREY, *DECK, [47, 99])

    return ringed(swept(out, 12))


def grown(mask, times):
    for _ in range(times):
        for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
            mask = mask | np.roll(mask, step, axis)

    return mask


def posts_down(cell, out):
    """The timber the ox stood in front of, drawn on down to the frame."""
    x, y = ORIGIN
    # the bar the pole is let into, a hand longer than the ox left it in sight
    for column in range(131, 147):
        out[y + 101:y + 113, x + column] = cell[101:113, 119 + column % 8]
    for left, right in ((139, 151), (150, 158)):
        shaft = cell[74:81, left:right]
        for row in range(78, 111):
            strip = out[y + row, x + left:x + right]
            bare = strip[:, 3] == 0
            strip[bare] = shaft[row % 7][bare]
    out[y + 111, x + 147:x + 158] = LINE


def both_carts():
    """The pots behind the cream ox, and the sacks behind the brown one, by the names of their pictures."""
    cells = carts()

    return ('ox-cart', Cart(cells)), ('ox-cart-sacks', Cart(browned(cells), Sacks, far_brown, BROWN))


def frames_of(cells):
    base = emptied(stage(cells), ORIGIN)
    parts = cells.ox()

    trots = [trotting(turned_wheel(base.copy(), TURN * frame, ORIGIN), parts, frame, ORIGIN) for frame in range(FRAMES)]

    return trots + [standing(turned_wheel(base.copy(), 0, ORIGIN), parts, frame, ORIGIN) for frame in range(STANDS)]


def written(name, cells):
    frames = folded(frames_of(cells), COLOURS)
    walk_row = ORIGIN[1] + DECK_ROW - STOREY
    box = boxed(frames, (ORIGIN[0] + DECK[0], walk_row))
    saved(name, packed(frames, box))
    print(name, 'frame', box[2] - box[0], box[3] - box[1], 'frames', len(frames), 'deckLeft', ORIGIN[0] + DECK[0] - box[0], 'topY', walk_row - box[1],
          'width', DECK[1], 'soles', ORIGIN[1] + SOLES + 1 - box[1], 'rise', ORIGIN[1] + SOLES + 1 - walk_row)


def main():
    for name, cells in both_carts():
        written(name, cells)


if __name__ == '__main__':
    main()
