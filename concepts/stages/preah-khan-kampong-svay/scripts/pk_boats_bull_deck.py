"""The bull's deck: 208 picture px of plank on a timber frame, a low bamboo rail along its back, and a post
with a brass bell that swings, in eight frames.
"""
import numpy as np

from pk_boats_bull_walk import bell_swung
from pk_boats_lib import LINE, blank, over, ringed
from pk_boats_timber import beam, lashing, rail

WIDTH = 208
SWINGS = 8
# the canvas: a pixel of air at each side, the rail and the bell's post over the walk line, the frame under it
MARGIN = 2
WALK = 40
SIZE = (WIDTH + 2 * MARGIN, WALK + 17)
POSTS = (36, 72, 108, 144, 176)
BELL_POST = 22
# where a run of bare bamboo lies in the cart's rail
RAIL_TOP = 31


def frame_under(deck):
    """The dark joists between the planks and the cradle."""
    span = slice(MARGIN + 8, MARGIN + WIDTH - 8)
    deck[WALK + 10:WALK + 16, span] = (34, 40, 48, 255)
    deck[WALK + 12:WALK + 14, span] = (62, 60, 58, 255)
    deck[WALK + 16, span] = LINE


def bell_post(cells, deck):
    left = MARGIN + BELL_POST
    pole = cells[0][74:82, 83:91]
    shaft = np.concatenate([pole[2:8]] * 6)[:WALK - 5]
    over(deck, shaft[:, 1:7], left, 5)
    wrap = cells[2][59:66, 82:93]
    over(deck, wrap[:, 1:10], left - 2, 9)
    arm = cells[1][RAIL_TOP:RAIL_TOP + 5, 52:65]
    over(deck, np.concatenate([arm, arm], 1)[:, :24], left - 3, 3)


def hung_bell(parts):
    """The bull's own bell again, cut free of his chest, with its cord."""
    bell = parts['bell']
    ys, xs = np.nonzero(bell[..., 3])

    return bell[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def decked(cells, parts, step):
    out = blank(*SIZE)
    frame_under(out)
    bell_post(cells, out)
    over(out, rail(cells, POSTS), MARGIN, WALK - 15)
    over(out, beam(cells, WIDTH, [57, 104, 160]), MARGIN, WALK)
    for i, left in enumerate((4, 59, 127, 193)):
        over(out, lashing(cells, i), MARGIN + left, WALK)
    ringed(out)

    canvas = blank(*SIZE)
    bell = hung_bell(parts)
    over(canvas, bell, MARGIN + BELL_POST + 8, 8)
    swing = 6 * np.sin(2 * np.pi * step / SWINGS)
    over(out, bell_swung(canvas, swing, 8))

    return out
