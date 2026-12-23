"""What the hoist's deck hangs by, once it stands in the court: its rope, the block and the two legs of its sling, that
still swing a pixel or two after it has come to rest, and the rail behind them. `ride/hoist-dusk` hangs plumb, and
`ride/hoist-swing-*` are the same picture with the block a little to a side (`swings` in beng-mealea-hoist.js)."""
import numpy as np
from PIL import Image

from bm_inks import OUTLINE, ROPE, in_light

LINE = np.array(OUTLINE['heap'], float)
# the rail stands behind the ropes and the ropes behind the posts, so neither has a line as dark as those
SOFT = np.array([28, 68, 78.])
# in the hoist's own columns and rows: where its rope leaves the cap, the block (left, top, right, foot), where the legs
# leave that and the rings they go to
CAP, BLOCK, FROM, RINGS = (49, 11), (40, 36, 61, 55), (43, 56), (37, 62)
CLEAR, RING_ROW = (34, 16, 68), 86
# the rail: its rows, and a length of it nothing hangs before
RAIL, PLAIN = (73, 79), (20, 32)
POST = (48, 53)
LEANS = (-2, -1, 0, 1, 2)


def roped(pixels, start, end, tones, wide=2):
    """Twisted strands from (column, row) to another, a line on either side of them that covers nothing."""
    (x, top), (to, foot) = start, end
    steps = [(round(x + (to - x) * (row - top) / max(1, foot - top)), row) for row in range(top, foot)]
    for column, row in steps:
        for at in (column - 1, column + wide):
            if pixels[row, at, 3] == 0 or RAIL[0] <= row < RAIL[1]:
                pixels[row, at] = (*SOFT, 255)

    for column, row in steps:
        for at in range(wide):
            pixels[row, column + at] = (*tones[1 if (row + at) % 4 == 0 else 3 + at], 255)


def bare(pixels):
    """The frame with nothing hung in it, its rail whole."""
    left, top, right = CLEAR
    out = pixels.copy()
    out[top:RING_ROW, left:right] = 0
    out[RAIL[0]:RING_ROW, POST[0]:POST[1]] = pixels[RAIL[0]:RING_ROW, POST[0]:POST[1]]
    plain = pixels[RAIL[0]:RAIL[1], PLAIN[0]:PLAIN[1]]
    for column in range(left, right):
        if not POST[0] <= column < POST[1]:
            out[RAIL[0]:RAIL[1], column] = plain[:, (column - left) % plain.shape[1]]

    rows = slice(RAIL[0] - 1, RING_ROW)
    back = out[rows, 13:87]
    back[(back[..., :3] == LINE).all(-1) & (back[..., 3] > 0), :3] = SOFT

    return out


def hung(image, lean=0):
    """`lean`: how many columns to the right the block is."""
    pixels = np.asarray(image).astype(float)
    out = bare(pixels)
    tones = in_light(ROPE, 'heap') * 0.46 + np.array([36, 58, 58])
    left, top, right, foot = BLOCK
    roped(out, CAP, (CAP[0] + lean, top + 1), tones, 3)
    for start, ring in zip(FROM, RINGS):
        roped(out, (start + lean, foot - 1), (ring, RING_ROW + 1), tones)

    block = pixels[top:foot, left:right]
    spot = out[top:foot, left + lean:right + lean]
    spot[block[..., 3] > 0] = block[block[..., 3] > 0]

    return Image.fromarray(out.round().astype(np.uint8))
