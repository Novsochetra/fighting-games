"""Where the old sluice's brick meets the clay of the dikes: a tongue of the dike lies over its end,
with the dike's own grass on it, the odd course reaches out of the wall into the clay, and where the
clay has fallen away a brick or two shows through. Laid over the joint, so the sluice is built into
the dike and not set beside it."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_atlas import WALK, lay
from pd_kit_fields import CLAY, top
from pd_zone_fields_dike import dike, toned
from pd_zone_fields_kit import BRICK, MOSS
from pd_zone_fields_piers import stepped
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_under import strand
from pd_zone_fields_wear import fallen, mossy

# the joint stands at this column, the dike on its left; a course of brick is four rows
SEAM, COURSE = 12, 4


def reach_of(height, spec, seed):
    """How far each row of the tongue lies over the brick: whole clods, less and less down its side."""
    rows = np.arange(height)
    reach = np.interp(rows, *zip(*spec['tongue']))

    return np.round(SEAM + reach + stepped(height, seed, -1, 2, (3, 6))).astype(int)


def tongue(out, spec, seed):
    """The dike's own clay, carried on over the brick's end: lit where a clod stands out, dark at its
    broken side and under each clod."""
    height, width = out.shape[:2]
    edge = reach_of(height, spec, seed)
    rows, x = np.arange(height)[:, None], np.arange(width)[None]
    foot = np.interp(np.arange(width), *zip(*spec['foot'])) + stepped(width, seed + 4, -2, 2, (3, 6))
    mask = (rows >= spec['crest'] + 2) & (rows < foot[None]) & (x < edge[:, None])
    for left, row, long in spec['shows']:
        mask[row:row + COURSE - 1, left:left + long] = False
    change = np.where(rows >= foot[None] - 2, -0.6, 0.0)
    change = np.where(x == edge[:, None] - 1, -0.75, np.where(x == edge[:, None] - 2, -0.3, change))
    for row in range(1, height):
        if edge[row] < edge[row - 1]:
            change[row - 1, edge[row]:edge[row - 1]] = -0.8
        if edge[row] > edge[row - 1]:
            change[row, edge[row - 1] - 1:edge[row] - 1] = 0.3
    clay = dike(spec['world'], (width, height), spec['walk'])
    clay = toned(clay[:, ::-1] if spec.get('mirrored') else clay, change)
    clay[~mask] = 0

    return lay(out, clay)


def toothed(out, courses, seed):
    """The courses that reach out of the wall into the clay: `courses` are [row, how far, tone]."""
    random = np.random.default_rng(seed)
    for row, long, tone in courses:
        for down in range(COURSE - 1):
            for column in range(SEAM - long, SEAM + 1):
                grain = tone + (0.9 if down == 0 else 0) - (0.8 if down == COURSE - 2 else 0) + random.normal(0, 0.25)
                out[row + down, column] = (*BRICK[int(np.clip(round(grain), 1, 5))].round().astype(int), 255)
        out[row + COURSE - 1, SEAM - long:SEAM + 1] = (*CLAY[0].round().astype(int), 255)
        out[row:row + COURSE - 1, SEAM - long] = (*BRICK[1].round().astype(int), 255)

    return out


def vine(out, spec, seed):
    """One creeper let down from the coping over the joint: a stem that wanders, its leaves in pairs of
    uneven size, thinning to its tip."""
    random = np.random.default_rng(seed)
    column, rows = spec
    x = float(column)
    for row in range(rows):
        x += random.choice((-0.5, 0, 0, 0.5))
        at = int(np.clip(round(x), 1, out.shape[1] - 2))
        out[row, at] = (*MOSS[2].round().astype(int), 255)
        if row % 5 == 2 and row < rows - 4:
            side = 1 if (row // 5) % 2 else -1
            out[row, at + side] = (*MOSS[5].round().astype(int), 255)
            out[row + 1, at + side] = (*MOSS[3].round().astype(int), 255)

    return out


def grassed(out, spec, seed):
    """The dike's own grass, whole over the joint, hanging over the tongue's end."""
    width = SEAM + spec['mat']
    mat = top(max(16, width), seed, 'r')[WALK - 8:]
    room = out[spec['crest'] - 8:] if spec['crest'] >= 8 else out
    mat = mat if spec['crest'] >= 8 else mat[8 - spec['crest']:]
    rows = min(len(mat), len(room))
    room[:rows, :width] = lay(room[:rows, :width].copy(), mat[:rows, -width:])

    return out


def join(size, spec, seed):
    """`crest` is the row of the dike's walk line, `foot` where its clay ends over the water ([column,
    row]), `tongue` how far it lies over the brick ([row, columns]), `shows` the bricks seen through it."""
    width, height = size
    out = toothed(blank(width, height), spec['teeth'], seed)
    out = tongue(out, spec, seed + 1)
    if 'vine' in spec:
        out = vine(out, spec['vine'], seed + 5)
    for brick in spec.get('fallen', ()):
        out = fallen(out, brick)
    for i, box in enumerate(spec.get('moss', ())):
        out = mossy(out, box, seed + 8 + i)
    for one in spec['roots']:
        strand(out, *one)
    out = grassed(out, spec, seed + 6)

    return picture(out[:, ::-1] if spec.get('mirrored') else out)


# `world` is where the picture's upper left corner lies, `walk` the row the dike beside it is walked on
LEFT = dict(
    world=(868, 102), walk=120, crest=18, foot=((0, 48), (8, 52), (14, 60), (20, 50)), mat=12, tongue=((18, 10), (24, 12), (31, 5), (37, 11), (43, 13), (49, 7), (55, 9), (61, 2), (68, -4)),
    shows=((17, 34, 6),), moss=((17, 28, 10, 9), (18, 42, 8, 6)), fallen=((13, 40, 1), (5, 47, -1)), teeth=((58, 6, 3), (66, 3, 2), (70, 7, 3), (74, 4, 2)), vine=(25, 34),
    roots=(((10, 44), (16, 56), (12, 72), 1.4), ((7, 52), (6, 60), (9, 66), 1), ((12, 30), (31, 40), (25, 62), 2.4), ((20, 39), (27, 48), (22, 56), 1)),
)
RIGHT = dict(
    world=(1038, 144), walk=152, crest=8, foot=((0, 31), (9, 33), (14, 38), (20, 30)), mat=8, tongue=((8, 6), (14, 8), (22, 5), (30, 2), (36, -2)), mirrored=True,
    shows=((14, 21, 4),), teeth=((32, 4, 3), (40, 6, 2), (44, 3, 3)), roots=(((9, 24), (14, 33), (10, 42), 1),),
)


# the columns of the tooth that is broken off, and the roots left hanging out of it
BROKEN = (6, 22)
TOOTH_ROOTS = (((12, 10), (10, 18), (12, 25), 1), ((15, 9), (17, 16), (15, 22), 1), ((9, 8), (7, 14), (8, 19), 1))


def clods(first=62, wide=54):
    """The levee's own hanging teeth, let down in front of the crib's beam as under any of its slabs: the
    clay's own brown, for the pier behind them is pale, the longest broken off short with roots out of it,
    and a vine."""
    teeth = np.asarray(Image.open(BACKDROPS / 'fringe-pd-fields.png').convert('RGBA'))[:, first:first + wide].copy()
    # both ends thin out, as the engine's own do
    for i in range(12):
        teeth[4 + i * 2:, [i, wide - 1 - i]] = 0
    left, right = BROKEN
    short = 19 - stepped(right - left, 78, 0, 4, (2, 4))
    teeth[:, left:right][np.arange(len(teeth))[:, None] >= short[None]] = 0
    clay = teeth[..., :3].astype(float)
    teeth[..., :3] = (clay + (CLAY[4] - clay) * 0.42).round()
    for one in TOOTH_ROOTS:
        strand(teeth, *one)
    teeth = np.where(teeth[..., 3:] > 0, mossy(teeth.copy(), (5, 2, 15, 7), 79), 0)

    return picture(vine(teeth, (38, 25), 77))


def plug():
    """A crumb of clay in the notch where the levee's hollow begins, a pixel wide, that let the sky through."""
    tones = np.array(((2, 2, 2), (2, 1, 2), (1, 2, 1), (0, 1, 0)))

    return picture(np.dstack([CLAY[tones], np.full(tones.shape, 255)]).round().astype(np.uint8))


def join_pieces():
    return {'fields-join-l': join((36, 82), LEFT, 5), 'fields-join-r': join((30, 64), RIGHT, 9), 'fields-clods': clods(),
            'fields-plug': plug()}
