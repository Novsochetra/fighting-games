"""The raiders' pit under the Four Pools, from ChatGPT's paintings: the pit as it lies open under the
hoist (`dress/pool-pit`, `rework/o-pit`), its foot breaking out as the ride sets off (`ride/np-hoist-bed-0`
to `-2`, `rework/o-break` and `-b`) and gone (`-3`). What the pit goes down through is np_rides_lakebed.py's."""
import numpy as np
from PIL import Image, ImageChops, ImageDraw

from np_art import grown, painting, pieces, save
from np_pools_paint import brickwork
from np_rides_edges import ends_under
from np_rides_matter import saved
from np_rides_paint import GREY, REWORK

# o-pit at 7.64 picture px to a game px; all of it lies in the paving's shade
PIT_WIDE, SHADE = 201, np.array((0.84, 0.9, 0.86))
# the pit's rows in the pools' picture that the ride's own pictures lie over: its foot, down to the shaft
FOOT = slice(52, 80)
# what rubble lies in its hollow there: (from row, left, right), and the row dark courses are taken from
RUBBLE, COURSES = ((60, 30, 76), (66, 29, 80), (72, 27, 82), (76, 28, 82)), 38
LEG, LEG_ENDS = (64, 74), 74
# the pit's back wall is darker than whatever stands in it
BACK = 44
# the light its back courses go down into, which is the shaft's own there
DEEP = np.array((0.95, 0.9, 0.86))
# the stones of its two sides hang on over the shaft, each stretch of columns broken off at a row of its own
SIDES = {(0, 29): (6, 9, 10, 5, 7, 3), (81, 104): (4, 8, 6, 10, 9, 7)}
# the two pictures of the breaking floor at 3.5 px to a game px; the ride's pictures go on for its slabs' fall
FLOOR_WIDE, TALL = 439, 72
# each slab by its corners in its painting, and where it hangs in the pit: (column, row) of its left top
PAVING = ((156, 220), (166, 217), (191, 216), (214, 228), (213, 235), (196, 249), (187, 249), (157, 230))
KERB = ((209, 240), (249, 227), (264, 233), (264, 239), (238, 253), (219, 253), (209, 247))
CORNER = ((263, 221), (278, 215), (291, 220), (290, 228), (275, 235), (263, 229))
CRACKED = ((142, 80), (147, 76), (163, 72), (188, 90), (197, 104), (190, 112), (178, 113), (146, 95))
FALLING = {'dropping': (('o-break', KERB, (34, 62)), ('o-break', PAVING, (19, 78))),
           'falling': (('o-break-b', CRACKED, (20, 73)), ('o-break', CORNER, (55, 64)))}
DIM = np.array((0.86, 0.8, 0.74))
# where a falling slab is seen: between the pit's sides, and under them between the shaft's
BETWEEN, UNDER = slice(27, 83), slice(17, 86)
# two painted clouds of dust, each box in `o-break-b`, their colour in the pit's dim, and how much of them shows
CLOUDS, DUST, THIN = ((142, 55, 166, 82), (210, 66, 238, 92)), np.array((0.58, 0.55, 0.52)), 0.6
PUFFS = {'cracked': ((0, (36, 58)), (1, (54, 52))), 'falling': ((1, (46, 56)),)}


def pit():
    # in the tone of the pools' own bricks beside it
    picture = brickwork(pieces(painting(str(REWORK / 'o-pit.png'), width=PIT_WIDE))[0])
    values = np.asarray(picture).astype(float)
    values[..., :3] *= SHADE

    return values.astype(np.uint8)


def hollow():
    """The pit without the rubble at its foot: its dark old courses go on down to the shaft's."""
    out = pit().astype(float)
    # the shoring's leg stands in the rubble, and stays
    leg = np.zeros(out.shape[:2], bool)
    leg[:LEG_ENDS, slice(*LEG)] = grown(out[:LEG_ENDS, slice(*LEG), 0] - out[:LEG_ENDS, slice(*LEG), 2] > 70, 1)
    for (row, left, right), (until, *_) in zip(RUBBLE, (*RUBBLE[1:], (len(out),))):
        for y in range(row, until):
            open_ = np.arange(left + y % 3, right - y % 2)
            open_ = open_[~leg[y, open_]]
            out[y, open_, :3] = out[COURSES + (y - 60) % 18, open_, :3] * DEEP

    return out.astype(np.uint8)


def foot(picture):
    """The ride's rows of a pit: down to the shaft all of it, and under that its two sides' broken ends."""
    out = np.zeros((TALL, *picture.shape[1:]), np.uint8)
    whole = picture[FOOT.start:]
    out[:len(whole)] = whole
    ends = FOOT.stop - FOOT.start
    hanging = np.zeros(out.shape[:2], bool)
    hanging[:ends] = True
    for (left, right), stretches in SIDES.items():
        stone = whole[ends:, left:right, :3].astype(float)
        hanging[ends:len(whole), left:right] = ends_under(stone, stretches, pull=2, joints=0.2)

    out[~hanging] = 0

    return out


def slab(name, corners):
    """One painted slab with the stone of its sides, in the pit's dim."""
    whole = painting(str(REWORK / f'{name}.png'), width=FLOOR_WIDE).convert('RGBA')
    mask = Image.new('L', whole.size)
    ImageDraw.Draw(mask).polygon(corners, fill=255, outline=255)
    whole.putalpha(ImageChops.darker(whole.getchannel('A'), mask))
    values = np.asarray(brickwork(whole.crop(mask.getbbox()))).astype(float)
    values[..., :3] *= SHADE * DIM

    return values.astype(np.uint8)


def cloud(which):
    whole = np.asarray(painting(str(REWORK / 'o-break-b.png'), width=FLOOR_WIDE)).astype(float)
    left, top, right, low = CLOUDS[which]
    puff = whole[top:low, left:right].copy()
    red, _, blue = (puff[..., i] for i in range(3))
    # the dust is lighter and yellower than any stone beside it
    puff[(puff[..., :3] @ GREY < 112) | (red - blue < 50)] = 0
    puff[..., :3] *= DUST
    puff[..., 3] *= THIN

    return puff.astype(np.uint8)


def set_in(base, piece, at, open_):
    """`piece` over `base` with its left top `at` this column and row of the pit, where the pit is open."""
    column, row = at[0], at[1] - FOOT.start
    part = base[row:row + len(piece), column:column + piece.shape[1]]
    piece = piece[:len(part), :part.shape[1]]
    much = piece[..., 3:] / 255 * open_[row:row + len(part), column:column + part.shape[1], None]
    solid = much[..., 0] > 0
    part[..., :3] = np.where(much > 0, part[..., :3] * (1 - much) + piece[..., :3] * much, part[..., :3])
    part[solid, 3] = 255


def breaking(name):
    """The pit's foot with the floor's slabs on their way down through it, behind the shoring."""
    whole = hollow()
    base = foot(whole)
    open_ = np.zeros(base.shape[:2], bool)
    ends = FOOT.stop - FOOT.start
    open_[:ends, BETWEEN] = whole[FOOT, BETWEEN, :3] @ GREY < BACK
    open_[ends:, UNDER] = base[ends:, UNDER, 3] == 0
    for picture, corners, at in FALLING[name]:
        set_in(base, slab(picture, corners), at, open_)

    for which, at in PUFFS.get(name, ()):
        set_in(base, cloud(which), at, open_)

    return base


def cracked():
    """The first picture of it: the foot as it lies, and dust out of its cracks."""
    base = foot(pit())
    for which, at in PUFFS['cracked']:
        set_in(base, cloud(which), at, np.arange(len(base))[:, None].repeat(base.shape[1], 1) < FOOT.stop - FOOT.start)

    return base


def build():
    save(Image.fromarray(pit()), 'dress/pool-pit.png')
    for i, picture in enumerate((cracked(), breaking('dropping'), breaking('falling'), foot(hollow()))):
        saved(Image.fromarray(picture), f'np-hoist-bed-{i}', 48)
