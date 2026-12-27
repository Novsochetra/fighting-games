"""What stands on the Laterite Road west of the statue, each as it is painted and of its own size: the termite mound, whose foot runs
down over the steps (`road/painted-mound`), the ox cart with its straw (`road/painted-oxcart`), the kiln (`road/painted-kiln`) and
the firewood beside it (`road/painted-firewood`).

    ~/flux3-env/bin/python pk_road_painted_things.py
"""
import numpy as np

from pk_road_painted_boards import TIMBER
from pk_road_painted_masonry import picked
from pk_road_painted_own import off_the_key
from pk_road_painted_stones import JOINT, toned
from pk_wall_painted_cut import LUMA, flip, lay_on, solid
from pk_wall_painted_save import save
from pk_wall_painted_sky import joined

CART_SHEET, KILN_SHEET, WAY_SHEET = 'road-mound-cart', 'road-mound-kiln', 'road-way-parts'
# red earth in the noon sun, by the light of the painted mound: lighter than there, and as red as the earth of the road
MOUND = (3, 5, 98, 106)
EARTH = ((60, 34, 25), (86, 47, 31), (112, 62, 38), (138, 80, 47), (166, 102, 61), (200, 136, 86), (228, 176, 120))
EARTH_AT = (28, 42, 56, 70, 84, 104, 128)
# it is painted with a plumb wall on its right: there it ends at these columns in these rows, and before its foot are the last two
# lumps of the other mound, along the dark cleft beside them: those in their sheet, their first column and row here, how far into
# them the cleft is looked for, and how light that mound is beside this one
SLOPE_AT, SLOPE = (12, 24, 31, 36, 41, 45, 51, 86), (78, 78, 81, 85, 88, 89, 84, 84)
FLANK, FLANK_AT, CLEFT, FLANK_LIGHT = (95, 50, 119, 85), (74, 51), 5, 0.95
# the column of each picture that its cover's middle is under: the cart's wheel, and the highest log, behind which a fist is hidden
MOUND_MIDDLE, WHEEL, HIGH_LOG = 63, 40, 22
# the way it stands on, and how far its foot runs out over that: from which column on, and by how many rows
STEPS = ((0, 101), (15, 93), (31, 85))
SPILL = ((0, 0), (3, 1), (10, 2), (14, 0), (18, 1), (24, 2), (29, 1), (33, 0), (38, 1), (45, 2), (52, 1), (61, 0), (70, 1), (78, 2), (86, 1), (92, 0))
# the cart, and the row from which it is spokes and shafts
CART, SPOKES = (131, 21, 217, 108), 47
# as much blue to red is wood and rope, and no straw; its tones by the light of the painted one
WOOD, WOOD_AT = 0.56, (28, 44, 60, 78, 94, 110, 130, 160)
KILN = (136, 9, 196, 100)
CLAY = ((56, 33, 25), (92, 53, 36), (128, 77, 48), (161, 102, 62), (192, 134, 82), (220, 168, 110), (240, 206, 148))
CLAY_AT = (34, 52, 74, 96, 122, 156, 200)
# the stack from its left post on, and what of it goes on to its right post: they meet in the dark between two logs
STACK, RIGHT_PART, MEET = (308, 113, 352, 160), (388, 113, 416, 160), 14
# one more log in the shade behind these, where the raider was seen between the post and the highest log before he leapt: in its sheet,
# its first column and row in the stack, and how light it is
DEEP_LOG, DEEP_AT, SHADE = (347, 117, 362, 133), (34, 3), 0.5
POSTS, LOGS = (15, 15), ((46, 27, 20), (98, 54, 33), (154, 91, 50), (194, 126, 70), (218, 154, 92), (238, 190, 128))
LOGS_AT, POSTS_AT = (22, 52, 86, 116, 146, 180), (30, 50, 68, 90, 110, 130, 160, 200)
# the flat stone that it lies on: its name, its kind, how much shorter and higher it is. The stack is turned over, its highest log to the kiln
SILL = ('b21', 'umber', -18, 1)
# the stone comes up to the wood, whose lowest logs have their own dark under them: only the two posts throw a shadow on it, from and to
# these columns
UNDER_POSTS = (3, 14), (44, 53)


def spilled(column):
    return [rows for first, rows in SPILL if first <= column][-1]


def with_a_flank(piece):
    out = piece.copy()
    rows, columns = np.arange(len(out)), np.arange(out.shape[1])
    out[(columns >= np.interp(rows, SLOPE_AT, SLOPE)[:, None]) & (rows >= SLOPE_AT[0])[:, None]] = 0

    art = off_the_key(WAY_SHEET, FLANK)
    art[..., :3] *= FLANK_LIGHT
    flank = toned(art, EARTH, EARTH_AT)
    cleft = (art[:, :CLEFT, :3] @ LUMA + 999 * ~solid(art[:, :CLEFT])).argmin(1)
    flank[np.arange(flank.shape[1]) < cleft[:, None]] = 0

    return lay_on(out, flank, *FLANK_AT)


def mound():
    piece = with_a_flank(toned(off_the_key(CART_SHEET, MOUND), EARTH, EARTH_AT))
    for column in range(piece.shape[1]):
        foot = [row for first, row in STEPS if first <= column][-1]
        piece[foot + spilled(column):, column] = 0

    return piece


def by_its_middle(piece, middle):
    """The game lays a cover by the middle of its picture: so many columns of air more, so that its own middle is there."""
    short = 2 * middle - piece.shape[1]
    left, right = max(0, -short), max(0, short)

    return np.pad(piece, ((0, 0), (left, right), (0, 0)))


def cart():
    """The straw keeps its painted colours."""
    piece = np.concatenate([off_the_key(CART_SHEET, CART)[:SPOKES], off_the_key(CART_SHEET, CART, thin=True)[SPOKES:]])
    wood = solid(piece) & (piece[..., 2] > WOOD * piece[..., 0])
    piece[wood] = toned(piece, TIMBER, WOOD_AT)[wood]

    return piece


def kiln():
    return toned(off_the_key(KILN_SHEET, KILN), CLAY, CLAY_AT)


def firewood():
    left, right = off_the_key(WAY_SHEET, STACK), off_the_key(WAY_SHEET, RIGHT_PART)
    front, log = joined(left, right, MEET), off_the_key(WAY_SHEET, DEEP_LOG)
    log[..., :3] *= SHADE
    whole = lay_on(lay_on(np.zeros_like(front), log, *DEEP_AT), front, 0, 0)

    out = toned(whole, LOGS, LOGS_AT)
    for post in (slice(0, POSTS[0]), slice(-POSTS[1], None)):
        out[:, post] = toned(whole, TIMBER, POSTS_AT)[:, post]
    sill = picked(*SILL)
    on = np.zeros((len(out) + len(sill) + 1, out.shape[1], 4))
    on[len(out) - 1:, 2:-2] = (*JOINT[0], 255)
    lay_on(on, sill, 0, len(out) + 1)
    lay_on(on, sill[:1], 0, len(out))
    for first, past in UNDER_POSTS:
        on[len(out), first:past] = (*JOINT[0], 255)

    return flip(lay_on(on, out, 0, 0))


if __name__ == '__main__':
    for name, piece in (('mound', by_its_middle(mound(), MOUND_MIDDLE)), ('oxcart', by_its_middle(cart(), WHEEL)), ('kiln', kiln()),
                        ('firewood', by_its_middle(firewood(), HIGH_LOG))):
        save(f'painted-{name}', piece, 60, 'road')
