"""The land behind the Laterite Road at noon (`road/painted-far`): the sky, the heap of cloud, the far wood and the dry fields of
`road-temple`. What stands before them there is taken out: its place is filled with columns and rows of the same land that are
free, moved whole or turned over. At the locked screen the painting's own columns lie where they are painted, so only what the
gate leaves open as it breaks, and what is seen past the edges of the things, is such a filling.

    ~/flux3-env/bin/python pk_road_painted_far.py
"""
import numpy as np

from pk_road_painted_cloud import save_bitten
from pk_road_painted_late import FIELD, later, without_its_cloud
from pk_wall_painted_cut import LUMA, painting, there_and_back
from pk_wall_painted_save import save

SCENE = 'road-temple'
WIDE, HIGH = 384, 216
# columns before the painting's first and after its last: the camera goes so far by at a speed of .06. The land turns round on
# the trunk of the tree that either edge of the painting cuts, so a tree stands there and not two
BEFORE, AFTER, FIRST_TREE, LAST_TREE = 72, 16, 5, 372
# the first row under the cloud, and the columns of what stands before the land
WOOD, STATUE, GATE, BIG_TREE = 64, (15, 119), (205, 305), 177
# columns with nothing but open sky in them, and with nothing but cloud
OPEN, CLOUD = (168, 184), (306, 322)
# behind the gate's left post the cloud has the outline of its own right end, turned over: the column it turns on, and so far down
FLANK, POST, POSTS_TOP, DOWN, CREAM = 289, 226, 36, 3, 190
# what is free of the wood on either side of the gate meets in the middle of it, turned over
MEET, SKY_ROWS, EDGE = 255, (WOOD, 73), 6
# the widest rows of free field, and its first column and past the last
STRAW_ROWS, STRAW = (135, 148), (114, 245)
# the painting's own field where it is free, by columns and rows, and how many rows up a piece of it is laid once more, under
# the tunnel's roof
OWN = (((119, 204), (103, 113), 0), ((306, 384), (103, 113), 0), ((114, 142), (113, 135), 0), ((153, 245), (135, 157), 22),
       ((114, 245), (135, 148), 0), ((153, 188), (148, 160), 0))
# two pieces of field are joined within so many columns, where each stroke fits best
JOIN = 14
# the straw as pale as it is under a high sun, by the light of the painted one, and how far it goes there
PALE = ((136, 96, 54), (178, 134, 80), (207, 164, 100), (225, 189, 122), (240, 209, 144))
PALE_AT, PALER = (90, 125, 155, 183, 210), 0.55
# they are painted deeper towards the foot of the picture: so much of the light is left at these rows
DEEPER_AT, DEEPER = (112, 140, 176), (1, 0.97, 0.84)


def again(first, past, count):
    """The columns of a stretch over and over, turned over each time."""
    return there_and_back(past - first, count) + first


def evened(art, rows, first, past):
    """The sky is a little lighter on one side: a filling goes over from the light at its one end to that at its other."""
    top, foot = rows
    part, share = art[top:foot], np.linspace(1, 0, past - first)[None, :, None]
    ends = [part[:, own].mean(1, keepdims=True) - part[:, new].mean(1, keepdims=True)
            for own, new in ((np.s_[first - EDGE:first], np.s_[first:first + EDGE]), (np.s_[past:past + EDGE], np.s_[past - EDGE:past]))]
    part[:, first:past] += ends[0] * share + ends[1] * (1 - share)


def without_the_statue(art):
    first, past = STATUE
    art[36:WOOD, first:past] = art[36:WOOD, again(*OPEN, past - first)]
    evened(art, (36, WOOD), first, past)
    art[WOOD:FIELD, first:past] = art[WOOD:FIELD, again(past, BIG_TREE + 1, past - first)[::-1]]
    evened(art, SKY_ROWS, first, past)


def without_the_gate(art):
    first, past = GATE
    behind = 2 * FLANK - np.arange(first, POST)
    flank = art[POSTS_TOP - DOWN:50 - DOWN, behind] @ LUMA > CREAM
    cloud = art[38:WOOD, again(*CLOUD, past - first)]
    open_sky = art[POSTS_TOP:50, again(*OPEN, POST - first)]
    art[POSTS_TOP:50, first:POST] = np.where(flank[..., None], cloud[0, :POST - first], open_sky)
    art[38:50, POST:past] = cloud[:12, POST - first:]
    art[50:WOOD, first:past] = cloud[12:]
    top, foot = SKY_ROWS
    apart = art[top:foot, past:past + EDGE].mean(1, keepdims=True) - art[top:foot, first - EDGE:first].mean(1, keepdims=True)
    for left, end, mirror in ((first, MEET, first - 1), (MEET, past, past - 1)):
        columns = np.arange(left, end)
        art[WOOD:FIELD, left:end] = art[WOOD:FIELD, 2 * mirror + 1 - columns]
        art[top:foot, left:end] += apart * ((columns - (first if left == first else past)) / (past - first))[None, :, None]


def straw():
    """The fields over the whole width out of the rows that are free, band by band, each band moved by a number of columns of its
    own, so that no stroke stands under itself again."""
    top, foot = STRAW_ROWS
    rows = np.arange(FIELD, HIGH)
    source = there_and_back(foot - top, len(rows)) + top
    columns = again(*STRAW, 3 * WIDE)

    return np.stack([painting(SCENE)[y, columns[53 * (i // (foot - top)) % WIDE:][:WIDE]] for i, y in enumerate(source)])


def join(on, piece, first, row):
    """Lays a piece of field on the field: either end of it row by row where the two differ least, so a stroke ends there."""
    high, wide = piece.shape[:2]
    under = on[row:row + high, first:first + wide]
    apart = np.abs(under - piece).sum(-1)
    columns = np.arange(wide)
    begins = apart[:, :JOIN].argmin(1) if first > 0 else np.zeros(high, int)
    ends = wide - JOIN + apart[:, -JOIN:].argmin(1) if first + wide < WIDE else np.full(high, wide)
    own = (columns >= begins[:, None]) & (columns < ends[:, None])
    under[own] = piece[own]


def fields():
    art, on = painting(SCENE), np.zeros((HIGH, WIDE, 3))
    on[FIELD:] = straw()
    for (left, right), (top, foot), up in OWN:
        join(on, art[top:foot, left:right], left, top - up)
    light = on @ LUMA
    pale = np.stack([np.interp(light, PALE_AT, tone) for tone in np.array(PALE, float).T], -1)

    near = np.interp(np.arange(HIGH), DEEPER_AT, DEEPER)[:, None, None]

    return (on + (pale - on) * PALER) * near


def with_its_own_half(art, edge):
    """The tree at the painting's last columns has its own right half as far as it is painted, and past that the end of the big
    tree's, which has the same crown: turned over it would be its own twin."""
    own = WIDE - LAST_TREE
    end = art[WOOD:FIELD, BIG_TREE + own:BIG_TREE + own + edge.shape[1] - own].copy()
    top, foot = SKY_ROWS
    end[:foot - top] += (art[top:foot, WIDE - EDGE:WIDE].mean(1) - end[:foot - top].mean(1))[:, None]
    out = edge.copy()
    out[:, :own] = art[:, LAST_TREE:WIDE]
    out[WOOD:FIELD, own:] = end

    return out


def far():
    art = painting(SCENE).copy()
    without_the_statue(art)
    without_the_gate(art)
    art[FIELD:] = fields()[FIELD:]
    left = np.r_[2 * FIRST_TREE - np.arange(FIRST_TREE - BEFORE - FIRST_TREE, FIRST_TREE), FIRST_TREE:LAST_TREE]
    right = 2 * LAST_TREE - np.arange(LAST_TREE, WIDE + AFTER)
    whole = np.concatenate([art[:, left], with_its_own_half(art, art[:, right])], 1)

    return np.dstack([whole, np.full(whole.shape[:2], 255.0)])


if __name__ == '__main__':
    noon = far()
    save_bitten('painted-far', noon, 96, BEFORE)
    late = later(noon)
    save_bitten('painted-far-late', late, 96, BEFORE)
    save('painted-far-last', without_its_cloud(late), 96, 'road')
