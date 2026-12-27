"""The last door of the galleries with the fig that grows out of its lintel, the sun between its posts: the scene `gal-court`, its
stones in the tones of the dusk and its bark in seven browns.

    ~/flux3-env/bin/python pk_hall_painted.py door
"""
import numpy as np

from pk_hall_painted_door_cut import door
from pk_hall_painted_east_tones import in_tones, nearest
from pk_hall_painted_keep import kept
from pk_hall_painted_roof_stones import retoned
from pk_wall_painted_cut import LUMA
from pk_wall_painted_stones import moved
from pk_wall_painted_tones import calmed

BARK = ((36, 25, 20), (54, 37, 28), (74, 50, 36), (94, 65, 46), (114, 80, 56), (136, 97, 67), (168, 120, 78))
# the sun on the inner edges of the door
AMBER = ((104, 62, 42), (140, 80, 44), (176, 104, 46), (214, 140, 54))
# (first column, first row, past the last), the later over the earlier: both blocks of the lintel, both posts
STONES = ((105, 40, 158, 69), (158, 40, 206, 66), (105, 66, 137, 138), (170, 66, 206, 138))
KINDS_OF = ('rust', 'sand', 'sand', 'sand', 'wine', 'grey', 'rust', 'rust')
# a chip of another colour is redder than its stone, the worn patch of the lintel greener; both are stones of their own here
CHIP, WORN = 0.42, 0.62
# the inner edges of the door: (first column, past the last, first row, past the last), and how much redder than blue light is
EDGES, LIT = ((133, 137, 69, 138), (177, 180, 75, 138), (177, 181, 132, 138)), 78
DARK = 38
# rows of the posts' plain shafts that stand twice, or the crown would end under the top of the screen
TWICE, SHAFT, APART = 5, (81, 123), 6
# the last sun lies on the first two rows of the lintel
TOP, SUNNY = (43, 47), 100
# the zone's offset of the painting's first column
LEFT = 596


def cracks(dark):
    """A dark pixel by itself is a pit of its stone, not a crack."""
    around = sum(moved(dark.astype(int), (y, x)) for y in (-1, 0, 1) for x in (-1, 0, 1)) - dark

    return dark & (around > 0)


def numbered(art, stone):
    """The stone of every pixel, 0 in the joints, as `KINDS_OF` names them; a chip comes after all stones."""
    out, share = np.zeros(stone.shape, int), art[..., 1] / np.maximum(art[..., 0], 1)
    for number, (x0, y0, x1, y1) in enumerate(STONES, 1):
        out[y0:y1, x0:x1] = number
    worn, chip = (out == 2) & (share > WORN), (out != 2) & (share < CHIP)
    out = np.where(chip, len(STONES) + np.maximum(out, 1), np.where(worn, len(STONES) + 2, out))

    return np.where(stone & ~cracks(stone & (art @ LUMA <= DARK)), out, 0)


def in_the_dusk(art, stone):
    piece = np.dstack([art, stone * 255.0])
    done = in_tones(piece, numbered(art, stone), KINDS_OF)
    sun = stone & (art @ LUMA > SUNNY)
    sun[:TOP[0]] = sun[TOP[1]:] = False
    over = ~np.pad(sun, ((1, 0), (0, 0)))[:-1] & sun

    return retoned(done, over, lambda tone: max(tone, 4.5))[..., :3]


def edges_of(art):
    lit = np.zeros(art.shape[:2], bool)
    for first, past, top, bottom in EDGES:
        lit[top:bottom, first:past] = True

    return lit & (art[..., 0] - art[..., 2] > LIT)


def plainest(piece):
    """The rows of the shafts that are most like the next one, well apart from each other."""
    rows = np.arange(*SHAFT)
    jumps = np.abs(piece[rows] - piece[rows + 1]).max(-1).astype(bool).sum(-1)
    found = []
    for row in rows[np.argsort(jumps, kind='stable')]:
        if len(found) < TWICE and all(abs(row - other) >= APART for other in found):
            found.append(row)

    return found


def picture():
    art, stone, tree = door()
    out, lit = in_the_dusk(art, stone), edges_of(art) & stone
    out[lit] = np.array(AMBER, float)[nearest(art, AMBER)][lit]
    bark = calmed(np.where(tree, nearest(art, BARK), 0), tree.astype(int), rounds=1)
    out[tree] = np.array(BARK, float)[bark][tree]

    # nothing of the sky stays under what is clear, or the picture has too many colours for a list of them
    there = (stone | tree)[..., None]
    piece = np.concatenate([out * there, there * 255.0], -1)

    return np.repeat(piece, 1 + np.isin(np.arange(len(piece)), plainest(piece)), 0)


if __name__ == '__main__':
    kept('fig-door', picture(), 48, camera=LEFT)
