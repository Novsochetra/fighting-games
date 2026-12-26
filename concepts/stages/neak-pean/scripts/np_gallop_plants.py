"""Clumps of water plants for the Gallop's lake, each of chatgpt/rework/g-lake-plants.png once: a drift of
small leaves with driftwood in it, torn leaves round a bud, a lotus in flower and an old one with its dry head,
three leaves and a bud. Two px to a world px, with the morning's light and the lake's air on them like all that goes by behind the
raft (np_gallop_passing.py). Writes `dress/pale-<name>.png` (data/gallop-fields.js)."""
from functools import lru_cache

from np_art import BACKDROPS, graded, pieces, trimmed
from np_gallop_own import REWORK, aired, own_pixels, without_pink
from np_planes import firmed_up
from np_whole import whole

PAINTED, OWN = REWORK / 'g-lake-plants.png', 5
# the painter's olive is as brown as his dry wood: a little to the lake's own green
LIGHT, AIR = {'multiply': (0.87, 0.93, 0.86), 'saturation': 0.95}, 0.18
# the six of the sheet, row by row
TORN, OPEN, OLD, _SEDGE, DRIFT, BUD = range(6)
PASSING = {'lily-torn': TORN, 'lotus-open': OPEN, 'lotus-old': OLD, 'lily-drift': DRIFT, 'lily-bud': BUD}


@lru_cache(maxsize=None)
def clumps(size=OWN):
    """`gap` holds the loose leaves of a clump together."""
    sheet = without_pink(own_pixels(PAINTED, size, exact=True))

    return [whole(piece) for piece in pieces(sheet, gap=round(40 / size), smallest=60, rows=True)]


def lit(which, size=OWN):
    return graded(clumps(size)[which], **LIGHT)


def main():
    for name, which in PASSING.items():
        piece = firmed_up(trimmed(aired(lit(which), AIR)))
        piece.save(BACKDROPS / f'dress/pale-{name}.png', optimize=True)
        print(name, piece.size)


if __name__ == '__main__':
    main()
