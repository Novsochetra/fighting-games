"""The way from the Gallop's jetty to its turf bank, laid over its tiles as one picture: what is left of an old
landing in the lake, a long slab the hero steps up on, the slab's broken end slipped down beside it, the
stump of a wall behind, and the fallen stones the bank's turf grows over. All of it is the painter's own
heaps of `chatgpt/rework/c-banks.png`, the stone that holds the bank's foot too (np_gallop_bank.py)."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, graded
from np_gallop_bank import EARTH, KEEP, TURF
from np_gallop_bank import STONE as BANK_STONE
from np_gallop_own import REWORK, own_pixels, without_pink
from np_gallop_passing import banks
from np_settle import settled
from np_zone_edge_turf import DRY, locks, mat, strip
from np_zone_edge_walk import tuft

# the world's column and row of the picture's corner, and the row the road lies on
LEFT, TOP, ROAD = 1441, 118, 184
WIDE, HIGH = 204, 216 - TOP
# the morning's sun on dry stone, and the same stone behind the way
SUNLIT = {'multiply': (0.8, 0.74, 0.63), 'saturation': 0.62}
BEHIND = {'multiply': (0.74, 0.71, 0.63), 'saturation': 0.5}
# the bank's turf goes on to the left in its own columns, down to a lock over the fallen stones
BANK_LEFT, TURF_FROM, TURF_TO = 1594, 1574, 1640
# what lies under the way in the lake: which of the sheet, its left column and top row, if it is turned round.
# The earth between them ends where the bank's own begins
LOW = [(6, 1482, 207, False), (4, 1440, 204, True), (3, 1520, 204, True), (6, 1566, 206, True),
       (2, 1470, 189, True), (4, 1552, 187, False), (6, 1584, 192, True)]
EARTH_TO = 1604
# tufts of the bank's grass that have come up between the stones: left column, the row they stand on, and the
# painted patch's columns, both its ends, so each is whole
TUFTS = [(1519, 172, [*range(84, 97), *range(138, 148)]), (1455, 187, [*range(366, 374), *range(420, 430)])]


def slab():
    """The sheet's level heap with its long stone made to fit four blocks of the road, the short one at its
    end slipped half a step down."""
    painted = np.asarray(banks()[5]).copy()
    end = painted[0:10, 72:90].copy()
    painted[0:9, 73:91] = 0
    rows, wide = painted.shape[:2]
    out = np.zeros((rows + 2, wide + 8, 4), np.uint8)
    for (top, foot), cut, copied in (((0, 9), 44, slice(34, 42)), ((9, rows), 32, slice(23, 31))):
        row = painted[top:foot]
        out[top:foot, :wide + 8] = np.concatenate([row[:, :cut], row[:, copied], row[:, cut:]], 1)

    part = out[8:18, 80:98]
    part[end[..., 3] > 0] = end[end[..., 3] > 0]

    return Image.fromarray(out)


def put(out, piece, x, row, turned=False):
    piece = piece.transpose(Image.FLIP_LEFT_RIGHT) if turned else piece
    out.alpha_composite(piece.crop((0, 0, piece.width, min(piece.height, HIGH + TOP - row))), (x - LEFT, row - TOP))


def earth(out, top):
    """The dark leafy earth behind the stones, from the row `top` down."""
    sheet = np.asarray(without_pink(own_pixels(REWORK / 'e-beds.png', 4)))[59:81, :392]
    whole = sheet[(sheet[..., 3] == 255).all(1)]
    bed = np.asarray(graded(Image.fromarray(whole), **EARTH))
    rows = np.arange(HIGH - (top - TOP))
    columns = np.arange(EARTH_TO - LEFT)[None] + (rows // len(bed) * 131)[:, None]
    out.paste(Image.fromarray(bed[(rows % len(bed))[:, None], columns % bed.shape[1]]), (0, top - TOP))


def turf(out):
    green = settled(graded(Image.fromarray(strip(DRY)), **TURF))
    shift = BANK_LEFT + 8 + KEEP - 38
    columns = (np.arange(TURF_FROM + KEEP, TURF_TO) - shift) % green.width
    run = Image.fromarray(np.asarray(green)[:, columns])
    out.alpha_composite(run, (TURF_FROM + KEEP - LEFT, ROAD - TOP - mat(strip(DRY), 0.95)))
    lock = locks('l')[1]
    out.alpha_composite(settled(graded(Image.fromarray(lock), **TURF)), (TURF_FROM - LEFT, ROAD - TOP - mat(lock, 0.85)))


def walk():
    stones = banks()
    sunlit, behind, low = ([graded(stone, **light) for stone in stones] for light in (SUNLIT, BEHIND, BANK_STONE))
    out = Image.new('RGBA', (WIDE, HIGH))
    earth(out, 186)
    put(out, behind[0], 1496, 184 - 49)
    for which, x, row, turned in LOW:
        put(out, low[which], x, row, turned)

    put(out, sunlit[3], 1441, 183)
    put(out, sunlit[6], 1469, 175, True)
    put(out, graded(slab(), **SUNLIT), 1472, 167)
    out = settled(out, 0.03)
    for x, row, columns in TUFTS:
        grass = Image.fromarray(tuft(columns))
        put(out, grass, x, row - grass.height)

    turf(out)

    return out


if __name__ == '__main__':
    picture = walk()
    picture.save(BACKDROPS / 'dress/gl-walk.png', optimize=True)
    print(picture.size)
