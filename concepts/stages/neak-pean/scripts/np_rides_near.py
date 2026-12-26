"""What passes close in front of the rides, `ride/np-<ride>-side-l` and `-r`: broken old wall in deep
shade that comes in from the screen's edges stone by stone. The stones are the four strips of
ChatGPT's `rework/d-sides`."""
import numpy as np
from PIL import Image

from np_art import labelled, pieces
from np_rides_matter import saved
from np_rides_paint import whole

WIDE = 24
# the strips stand 5 picture px to a pixel; the rows a strip's nine stones begin at
PICTURE_WIDE = 205
COURSES = (0, 24, 51, 79, 105, 132, 157, 184, 209, 235)
# how far the first stones, and the last ones, stand back from the ones between
COMING = (17, 11, 5)
# the shade each ride's near stones stand in: earth brown in the shaft, the water's green in the well
SHADES = {'hoist': ((0.3, 0.26, 0.21), (10, 10, 9)), 'well': ((0.4, 0.4, 0.4), (8, 26, 32))}
# (ride, whether it stands at the right, its height, which strips from the top down): each as tall as it
# takes to stand clear of the cradle's and the raft's way across
SIDES = (('hoist', False, 320, (0, 3)), ('hoist', True, 240, (1,)), ('well', False, 620, (2, 0, 1)), ('well', True, 620, (3, 1, 2)))


def strips():
    picture = Image.fromarray(whole('d-sides', PICTURE_WIDE, 28, keyed=True))

    return [np.asarray(piece) for piece in pieces(picture) if piece.height > 200]


def stones_of(kinds, height):
    """Whole stones from the top down till the wall is `height` tall."""
    walls = strips()
    found = [walls[kind][top:foot] for kind in kinds for top, foot in zip(COURSES, COURSES[1:])]
    tall, out = 0, []
    for stone in found:
        if tall + len(stone) > height:
            break

        out.append(stone)
        tall += len(stone)

    return out


def side(kinds, height, right, shade):
    stones = stones_of(kinds, height)
    out = np.zeros((sum(len(stone) for stone in stones), WIDE, 4))
    row = 0
    for i, stone in enumerate(stones):
        back = dict(enumerate(COMING)).get(min(i, len(stones) - 1 - i), 0)
        shown = stone[:, back + 5 if back else 5:][:, :WIDE]
        out[row:row + len(stone), :shown.shape[1]] = shown
        row += len(stone)

    labels = labelled(out[..., 3] > 0)[0]
    # nothing that a stone standing back leaves loose
    held = labels == np.bincount(labels[labels > 0]).argmax()
    out[~held] = 0
    multiply, deep = np.array(shade)
    out[held, :3] = out[held, :3] * multiply + deep
    picture = Image.fromarray(out.round().astype(np.uint8))

    return picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if right else picture


def build():
    for name, right, height, kinds in SIDES:
        saved(side(kinds, height, right, SHADES[name]), f'np-{name}-side-{"r" if right else "l"}', 32)
