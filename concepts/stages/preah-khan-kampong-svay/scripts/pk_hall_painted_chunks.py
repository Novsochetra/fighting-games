"""What the weak stretches break into, `fx/roof-chunks.png`: eight small whole stones of the plain wall, and a length broken out of
the carved band of `gal-landing-parts`, which is all that is left of the plug. Each has eight turns on one sheet of 24 by 24 cells,
standing on its cell's last row. In every turn its upper edge is lit anew, and at its foot and its right it has a line of its own
darkest tone, or one could not be told from the next, or from the wall behind. The first turn is the one it lies in, on one of its
sides. The order is that of `ROOF_CHUNKS` in the game's `stone-breaks.js`.

    ~/flux3-env/bin/python pk_hall_painted_chunks.py
"""
import numpy as np

from pk_hall_painted_roof_stones import JOINT, picked, retoned
from pk_wall_painted_cut import LUMA, lay_on, mended, solid
from pk_wall_painted_pieces import tidied
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

CELL, TURNS = 24, 8
# the tone of an upper edge, and how dark the joint round a chunk is beside those of the walls
LIT, RING = 4, 0.95
# what is darker than this is the joint round a chunk, and how much darker than the stone's darkest it is in the end
DARKEST, DEEPER = 36, 0.72
# (stone, kind, how it comes to rest in eighths of a turn), and for a shard the box of the corner it is of its stone
CHUNKS = (
    (12, 'umber', 2), (1, 'rust', 0), (35, 'brown', 0), (46, 'umber', 0), (32, 'rust', 2), (17, 'brown', 0),
    (12, 'rust', 2, (0, 0, 9, 8)), (1, 'brown', 0, (0, 0, 6, 5)),
)
# this one's eight turns are mended by hand, and those of the length of the band
MENDED = 5


def turned(piece, turn, turns=TURNS, cell=CELL):
    """Round its own middle, every pixel taken whole."""
    angle = turn / turns * 2 * np.pi
    y, x = np.mgrid[:cell, :cell] - (cell - 1) / 2
    across = np.floor(x * np.cos(angle) + y * np.sin(angle) + piece.shape[1] / 2).astype(int)
    down = np.floor(y * np.cos(angle) - x * np.sin(angle) + piece.shape[0] / 2).astype(int)
    inside = (across >= 0) & (across < piece.shape[1]) & (down >= 0) & (down < piece.shape[0])
    out = np.zeros((cell, cell, 4))
    out[inside] = piece[down[inside], across[inside]]

    return out


def edged(piece):
    air = np.pad(~solid(piece), 1, constant_values=True)
    over, foot, right = [moved(air, step)[1:-1, 1:-1] & solid(piece) for step in ((1, 0), (-1, 0), (0, -1))]
    out = retoned(piece, over, lambda _tone: LIT)
    out = retoned(out, right & ~over & ~foot, lambda tone: tone + 0.5)

    return retoned(out, foot & ~over, lambda _tone: 1)


def in_a_joint(piece):
    """The dark round it, as in the wall, and once more below it and at its right, where the sun is not."""
    own = solid(piece)
    ring = np.any([own, *[moved(own, step) for step in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (0, 2), (1, 1))]], 0)

    return lay_on(np.dstack([np.full((*own.shape, 3), JOINT[0], float) * RING, ring * 255.0]), piece, 0, 0)


def in_its_own_shade(cell):
    """The joint round a loose stone is no black ring: over it and at its left there is none, the rest is as dark as the darkest of
    the stone itself."""
    own = solid(cell)
    ring = own & (cell[..., :3] @ LUMA < DARKEST)
    stone = own & ~ring
    kept = ring & np.any([moved(stone, step) for step in ((1, 0), (0, 1), (1, 1), (2, 0))], 0)
    out = cell.copy()
    out[ring & ~kept] = 0
    out[kept, :3] = np.min(cell[stone][:, :3], 0) * DEEPER

    return stood(out)


def stood(piece):
    last = np.flatnonzero(solid(piece).any(1))[-1]

    return np.roll(piece, CELL - 1 - last, 0)


def chunk(number, kind, rest, box=None):
    piece = picked(number, kind)
    if box:
        piece = piece[box[1]:box[3], box[0]:box[2]]
    # what was left of its joint in the wall, and its painted light and dark edges, would turn with it, so they go first
    piece[(piece[..., :3] == JOINT[0]).all(-1)] = 0
    piece = retoned(piece, solid(piece), lambda tone: min(max(tone, 1.5), 3))

    return np.concatenate([stood(in_a_joint(edged(tidied(turned(piece, rest + turn))))) for turn in range(TURNS)], 1)


def sheet():
    rows = [chunk(*one) for one in CHUNKS]
    # so small a stone came out of its turns with teeth along its upper edge, which now runs in even steps
    rows[MENDED] = mended('roof-chunk-small')
    # the broken length of the band, askew as `gal-landing-parts` has it (327, 42, 347, 58), in rust, was cut and turned like the rest;
    # as it comes to rest its end is torn, or it closed in a straight dark line
    rows.append(mended('roof-chunk-band-torn'))

    return np.concatenate([
        np.concatenate([in_its_own_shade(row[:, at * CELL:(at + 1) * CELL]) for at in range(TURNS)], 1) for row in rows
    ])


if __name__ == '__main__':
    save('roof-chunks', sheet(), 40, 'fx')
