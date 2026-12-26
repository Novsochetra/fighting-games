"""The floor's laterite broken off at either side of the old well, before its water, so that the water meets
stone: `fx/conduit-well-lip` and `-right`, the two ragged stacks of ChatGPT's `rework/d-kit`."""
import numpy as np
from PIL import Image

from np_art import graded, painting, pieces
from np_kit_tones import noise
from np_rides_paint import REWORK
from np_water_line import LINE as LINE_AT
from np_water_line import meeting_line

# the kit's picture at its own 4 px to a game px; the stacks lie in its lowest row
KIT_WIDE, LOWEST = 384, 780 // 4
# the rows of a stack that show over the screen's foot, and where in them the well's line lies
TALL, LINE = 44, 24
# the left stack's outer side, which its picture cuts straight: its courses end at their own joints there,
# (from row, to row, its first column)
OUTER = ((20, 34, 16), (34, TALL, 8))
# in the drain's light, like the floor they are broken off from
DAMP = dict(multiply=(0.86, 0.96, 1.0), saturation=0.5)
# in the water, by rows under its line: how much of the stone is seen, and how much of the picture there is
# at all, so that the stack goes down into the drain's own water and ends nowhere
WATER = np.array((20, 50, 47))
SEEN, THERE = ((0, 5, 19), (0.62, 0.46, 0.3)), ((0, 6, 12, 19), (235, 190, 120, 40))
# what the water has wetted over its line, by rows up from it
WET = (0.5, 0.56, 0.7, 0.86)


def drowned(stack, look):
    """A stack in the water: its line steps up and down by a row, dark and wet over it, with the drain's
    own broken line on it."""
    values = np.asarray(graded(stack, **DAMP)).astype(float)[:TALL]
    line = LINE + (noise((1, values.shape[1]), (1, 5), 40 + look)[0] > 0.45).astype(int)
    down = np.arange(len(values))[:, None] - line[None]
    for up, share in enumerate(WET, 1):
        values[..., :3] = np.where((down == -up)[..., None], values[..., :3] * share, values[..., :3])

    seen = np.interp(down, *SEEN)[..., None]
    under = down >= 0
    values[..., :3] = np.where(under[..., None], values[..., :3] * seen + WATER * (1 - seen), values[..., :3])
    values[..., 3] = np.where(under & (values[..., 3] > 0), np.round(np.interp(down, *THERE)), values[..., 3])

    out = Image.fromarray(values.round().astype(np.uint8))
    painted = meeting_line('conduit', look).crop((look * 90, 0, look * 90 + out.width, LINE_AT + 4))
    out.alpha_composite(only_on(painted, values[LINE - LINE_AT : LINE + 4, :, 3] > 0), (0, LINE - LINE_AT))

    return out


def only_on(picture, there):
    pixels = np.asarray(picture).copy()
    pixels[~there] = 0

    return Image.fromarray(pixels)


def lips():
    kit = painting(str(REWORK / 'd-kit.png'), width=KIT_WIDE)
    stacks = pieces(kit.crop((0, LOWEST, kit.width, kit.height)))

    return [drowned(stack, look) for look, stack in enumerate(stacks)]


def build():
    left, right = lips()
    pixels = np.asarray(left).copy()
    for top, foot, first in OUTER:
        pixels[top:foot, :first] = 0

    return {'conduit-well-lip': Image.fromarray(pixels), 'conduit-well-lip-right': right}
