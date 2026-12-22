"""The yard's raiders' pieces: the planks they walk over the trench, on two legs in it and on the stack
of roped blocks at their far end, which one of them hides behind. Columns are offsets in the zone,
rows rows of the screen."""
import numpy as np

from pd_dress_hill_tone import WOOD
from pd_hill_kit import picture_of
from pd_zone_cut_blocks import flat_ends
from pd_zone_cut_cart import cart
from pd_zone_cut_stack import stack
from pd_zone_cut_wood import DARK, lashing, pole, rope

SHEEN = (248, 194, 120)
BOARD = [(40, 34, 30), (66, 58, 50), (96, 86, 72), (128, 118, 100), (166, 158, 138), (198, 192, 172)]

# the planks: their picture's columns and rows, their walk line and the trench's floor
LEFT, RIGHT, TOP = 942, 1042, 82
WALK, TRENCH = 88, 168


def board(pixels, left, right, row, seed):
    """One plank seen on its edge: a wet top, its grain, its end grain lit at the left."""
    rng = np.random.default_rng(seed)
    for x in range(left, right):
        knot = rng.random() < 0.06
        for down, tone in enumerate((5, 3, 3, 2, 1)):
            shade = tone - (1 if knot and down in (1, 2) else 0) - (down > 1 and rng.random() < 0.2)
            pixels[row + down, x] = (*BOARD[max(shade, 0)], 255)
    pixels[row:row + 5, left] = (*BOARD[4], 255)
    pixels[row:row + 5, right - 1] = (*BOARD[1], 255)
    for x in rng.choice(np.arange(left + 2, right - 2), 4, replace=False):
        pixels[row, x] = (*SHEEN, 255)


def deck(pixels):
    """Three planks butted end to end, none quite level with the next, on a pole lashed to the legs."""
    wide = RIGHT - LEFT
    pole(pixels, (2, WALK + 7 - TOP), (52, WALK + 7 - TOP), (5, 5), WOOD, 31, 0.2)
    for left, right, seed in ((1, 34, 4), (34, 69, 5), (69, wide - 1, 6)):
        board(pixels, left, right, WALK - TOP, seed)
        pixels[WALK - TOP:WALK - TOP + 5, left] = (*DARK, 255)


def legs(pixels):
    """Two posts in the trench, a darker pair behind them, and a brace out to the planks' middle."""
    head = WALK + 8 - TOP
    pole(pixels, (17, TRENCH - TOP), (16, head), (4, 4), WOOD, 41, 1.4)
    pole(pixels, (33, TRENCH - TOP), (32, head), (4, 4), WOOD, 42, 1.4)
    pole(pixels, (7, TRENCH - TOP), (8, head - 2), (6, 5), WOOD, 43)
    pole(pixels, (28, TRENCH - TOP), (27, head - 2), (6, 5), WOOD, 44)
    pole(pixels, (30, 128 - TOP), (48, head + 1), (4, 3), WOOD, 45, 0.4)
    for x in (5, 25):
        lashing(pixels, x - 1, x + 6, head - 3, 2)
    lashing(pixels, 26, 33, 126 - TOP, 1)


def hung(pixels, frame):
    """A coil of rope over the planks' right end, its two tails out on the wind."""
    lean = (0, 1, 2, 1)[frame]
    rope(pixels, (88, WALK + 4 - TOP), (91 + lean, WALK + 17 - TOP), 1, 1.0)
    rope(pixels, (90, WALK + 4 - TOP), (92 + lean, WALK + 12 - TOP), 1, 0.5)


def foot_shade(pixels):
    for x, row in ((5, TRENCH), (15, TRENCH), (25, TRENCH)):
        pixels[row - TOP - 1, x:x + 8] = np.where(pixels[row - TOP - 1, x:x + 8, 3:] > 0,
                                                  pixels[row - TOP - 1, x:x + 8], (24, 12, 12, 110))


def scaffold(frame):
    """`cut-scaffold`: its last row on the trench's floor, its walk line 80 over it."""
    pixels = np.zeros((TRENCH - TOP, RIGHT - LEFT, 4))
    legs(pixels)
    deck(pixels)
    hung(pixels, frame)
    foot_shade(pixels)

    return picture_of(pixels)


def scaffold_pieces():
    frames = {f'cut-scaffold-{frame}': scaffold(frame) for frame in range(4)}

    return {**frames, 'cut-stack': stack(), 'cut-cart': cart(), 'cut-blocks': flat_ends()}
