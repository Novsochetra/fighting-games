"""The round chamber the raft leaves the Conduit from, from ChatGPT's `rework/d-chamber`: `ride/np-well-foot`
over the floor, `ride/np-well-basin` under the raft's water.
"""
import numpy as np
from PIL import Image, ImageFilter

from np_rides_joint import toothed
from np_rides_paint import GREY, REWORK

# the painting's grain, in its own pixels: finer than anything it draws; where the noon falls less of it goes,
# so that joints, pits and lime are seen on in the light
GRAIN, LIT_GRAIN = 11, 5
# the rows the noon falls on, over the carved panel; what is lighter than this there lies in it, in so many colours,
# the lightest of them held back so far
LIT_ROWS, LIT, LIT_COLOURS, HIGH, HELD = 76, 128, 9, 178, 0.55
# d-chamber at 171 across: its first column and row on the Conduit's screen, the row the raft's floor
# lies on, and the columns of the water under the raft
CHAMBER = dict(wide=171, left=226, top=-25, floor=168, foot=216, water=(244, 356))
# how far in the hall's jade reaches: (row, column) from the top, over how many columns it gives way, how
# much of it lies on the pillar, and its colour
JADE_ENDS, JADE_FADES = ((0, 26), (40, 34), (90, 58), (193, 84)), 46
JADE_MOST, JADE = 0.85, np.array((0.8, 1.08, 1.0))
# left of its first pillar the picture is only dark wall, so it ends on the pillar: (from row, columns)
PILLAR_EDGE = ((56, 13), (72, 11), (78, 14), (156, 10), (166, 7), (181, 0))


def sharp(name, width, colours=32, grain=GRAIN):
    """A painting six of its pixels to one: its grain goes first, so its carved lines stay clean."""
    own = Image.open(REWORK / f'{name}.png').convert('RGB').filter(ImageFilter.MedianFilter(grain))
    small = own.resize((width, round(own.height * width / own.width)), Image.BOX)
    crisp = small.filter(ImageFilter.UnsharpMask(1.2, 60, 2))

    return np.asarray(crisp.quantize(colours, dither=Image.Dither.NONE).convert('RGB')).astype(float)


def in_the_noon(shade):
    """Its patches laid on `shade` with the painter's own tones in them, stone by stone."""
    tall, wide = shade.shape[:2]
    fine = sharp('d-chamber', wide, 256, LIT_GRAIN)[:tall]
    light = fine @ GREY
    lit = (light > LIT) & (fine[..., 0] > fine[..., 1] * 1.08)
    held = np.where(light > HIGH, (HIGH + (light - HIGH) * HELD) / np.maximum(light, 1), 1)
    tones = Image.fromarray((fine * held[..., None])[lit][None].round().astype(np.uint8))
    out = shade.copy()
    out[lit] = np.asarray(tones.quantize(LIT_COLOURS, kmeans=4, dither=Image.Dither.NONE).convert('RGB'))[0]
    # where the shade's own grain had run the light on past its stones, it ends with them
    out[~lit & (shade @ GREY > LIT)] = fine[~lit & (shade @ GREY > LIT)]

    return out


def in_jade(sheet):
    """The hall's jade over the first pillar and the stones beside it, a step at a time; the gold starts
    under the opening, and further in the lower down."""
    rows, columns = np.indices(sheet.shape[:2])
    ends = np.interp(rows, *zip(*JADE_ENDS)) + 5 * np.sin(rows / 11)
    share = np.clip((ends - columns) / JADE_FADES, 0, 1)
    share = (np.ceil(share * 5) / 5 * JADE_MOST)[..., None]
    grey = (sheet @ GREY)[..., None]

    return sheet * (1 - share) + (grey * JADE + (sheet - grey) * 0.12) * share


def chamber():
    """The round chamber: what stands over the floor, and what lies under the water."""
    sheet = sharp('d-chamber', CHAMBER['wide'])
    sheet[:LIT_ROWS] = in_the_noon(sheet[:LIT_ROWS])
    sheet = in_jade(sheet)
    floor, foot = CHAMBER['floor'] - CHAMBER['top'], CHAMBER['foot'] - CHAMBER['top']
    shown = np.dstack([sheet, np.full(sheet.shape[:2], 255)])
    for (row, edge), (until, _) in zip(PILLAR_EDGE, (*PILLAR_EDGE[1:], (floor, 0))):
        shown[row:until, :edge] = 0

    left, right = (column - CHAMBER['left'] for column in CHAMBER['water'])

    return toothed(shown[:floor]), shown[floor:foot, left:right]
