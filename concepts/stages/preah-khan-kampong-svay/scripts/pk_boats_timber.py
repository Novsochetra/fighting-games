"""Decks and rails, built of whole pieces of the ox-cart's own timber, so that the bull's deck and the
raiders' stage are one carpenter's work.
"""
import numpy as np

from pk_boats_lib import LINE, blank, keyed, over
from pk_boats_light import calmed

CELL = (256, 170)
# a plank's plain length in the cart's deck, and the lashing with its block, as columns
PLAIN = (93, 141)
TIE = (81, 91)
TOP, FOOT = 38, 48
RAIL_ROWS = (29, 44)
POST = (45, 52)
BAR = (52, 65)


def carts():
    """The four walkers of the picture, calmed to the light of the dry lake."""
    image = calmed(keyed('pk-ox-cart'))
    width, height = CELL

    return [image[row * height:(row + 1) * height, column * width:(column + 1) * width].copy()
            for row in (0, 1) for column in (0, 1)]


def widened(piece, width):
    """A plain run of one thing brought to a width by laying its columns again, or leaving some out."""
    return piece[:, np.arange(width) % piece.shape[1]] if width > piece.shape[1] else piece[:, :width]


def beam(cells, width, joints, foot=FOOT):
    """Planks seen from their edge, laid end to end: a new one from each joint, its own grain."""
    out = blank(width, foot - TOP + 1)
    edges = [0, *joints, width]
    for i, (left, right) in enumerate(zip(edges, edges[1:])):
        grain = cells[i % len(cells)][TOP:foot + 1, PLAIN[0]:PLAIN[1]]
        shift = (i * 17) % 23
        out[:, left:right] = np.roll(grain, shift, 1)[:, np.arange(right - left) % grain.shape[1]]
        tone = (1.0, 0.94, 1.05, 0.97)[i % 4]
        out[1:-1, left:right, :3] = np.clip(out[1:-1, left:right, :3] * tone, 0, 255)
        if left:
            out[1:, left] = LINE
            out[1:3, left - 1, :3] = np.clip(out[1:3, left - 1, :3] * 1.25, 0, 255)
    out[[0, -1]] = LINE
    out[:, [0, -1]] = LINE
    # the sun is low on the right: the beam's end faces it
    out[2:-2, -4:-1, :3] = np.clip(out[2:-2, -4:-1, :3] * 1.22 + 10, 0, 255)

    return out


def lashing(cells, index=0):
    """A lashing with the block it holds, one row over the deck's top line to three under it."""
    return cells[index][TOP + 1:53, TIE[0]:TIE[1]].copy()


def rail(cells, posts, foot=RAIL_ROWS[1]):
    """Two bamboo poles on short posts; `posts` are the columns the posts stand on."""
    width = posts[-1] + POST[1] - POST[0]
    out = blank(width, foot - RAIL_ROWS[0])
    rows = slice(RAIL_ROWS[0], foot)
    for i, (left, right) in enumerate(zip(posts, posts[1:])):
        start = left + POST[1] - POST[0]
        pole = cells[i % 4][rows, BAR[0]:BAR[1]].copy()
        # what stands on the pole's line in the painting
        pole[:2] = 0
        out[:, start:right] = widened(np.concatenate([pole, pole[:, ::-1]], 1), right - start)
        # a joint of the bamboo between two posts
        out[2:6, start + (right - start) // 2, :3] = out[2:6, start + (right - start) // 2, :3] * 0.62
    for i, left in enumerate(posts):
        over(out, cells[i % 4][rows, POST[0]:POST[1]], left, 0)

    return out
