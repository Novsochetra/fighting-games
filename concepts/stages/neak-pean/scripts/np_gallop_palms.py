"""The two palm islets that pass before the island as it comes nearest (second frame of `np-covers.png`),
from chatgpt/rework/g-palms-2.png: each whole as it was painted, trunks, roots and bank in one, side by side
on one waterline. How deep each lies in the lake hides the top of its bank, which the painter saw from above."""
import numpy as np
from PIL import Image

from np_art import trimmed
from np_gallop_own import REWORK, own_pixels, without_pink
from np_whole import whole

SIZE = 5.3
# grass tips the painter left hanging in the air are bigger than a crumb
CRUMB = 14
# the painting's column the two islets part at, and the row over which the tall palm's crown still hangs past it
PARTED = (round(762 / SIZE), round(290 / SIZE))
# rows of each foot that lie in the lake, how many of them the picture keeps, and how much nearer the two
# stand than they were painted
SUNK, KEPT, NEARER = (21, 11), 11, 22


def islets():
    painted = np.asarray(whole(without_pink(own_pixels(REWORK / 'g-palms-2.png', SIZE, exact=True)), CRUMB))
    column, under = PARTED
    tall, low = painted.copy(), painted.copy()
    tall[under:, column:] = 0
    low[:, :column] = 0
    low[:under] = 0

    return [Image.fromarray(tall), Image.fromarray(low)]


def palm_islets():
    """Both on the row their water stands at, and what is deeper than the game shows cut away."""
    tall, low = islets()
    # the painter set both on one ground, so a pixel up or down puts their two waters on one row
    foots = [piece.getbbox()[3] - sunk for piece, sunk in zip((tall, low), SUNK)]
    stand = Image.new('RGBA', (tall.width, max(foots) + KEPT))
    for piece, foot, x in ((low, foots[1], -NEARER), (tall, foots[0], 0)):
        kept = piece.crop((-x, 0, piece.width, foot + KEPT))
        stand.alpha_composite(kept, (0, max(foots) - foot))

    return trimmed(stand)
