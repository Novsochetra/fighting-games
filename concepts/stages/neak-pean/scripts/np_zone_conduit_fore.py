"""What passes before the fighters in the Conduit (`conduit-fore`, parallax 1.2): dark drowned things, low in the
water at the screen's foot and clear of every floor. One to a screen and no two alike: a jar on its side, one
long crooked root of rework/d-roots, and the tumbled block that lies under the water of rework/d-chamber. They
are shade, in the painter's own colours: nothing on them shines, and their edge is the water's own dark teal.
"""
import numpy as np
from PIL import Image, ImageDraw

from np_layers_temple_kit import image, pixels
from np_zone_conduit_carved import drowned
from np_zone_conduit_cells import few, path_of

WIDE, TALL, COLOURS = 1312, 216, 32
KEPT, SHADE, GLOOM = 0.4, np.array((0.2, 0.27, 0.26)), np.array((9, 31, 34), float)
# how much further apart their lights and darks go before the shade takes them, or they are flat shapes in it
APART = 1.7
# the line of the water at the screen's foot, and what it shows of itself against a dark thing
LINE_ROW, GLINT = 198, (58, 98, 92, 255)

# what is cut out of a painting along its own outline, in its pixels, and how many of them are one here: these lie
# nearer than the road
NEAR = 4.4
ROOT = [(596, 940), (560, 990), (538, 1040), (530, 1120), (500, 1190), (458, 1240), (482, 1290), (488, 1350),
        (464, 1432), (440, 1432), (428, 1340), (398, 1290), (392, 1180), (428, 1150), (468, 1090), (470, 1010),
        (500, 960), (530, 940)]
BLOCK = [(135, 1316), (158, 1316), (328, 1384), (328, 1394), (312, 1402), (312, 1500), (66, 1500), (66, 1424),
         (84, 1380), (102, 1346), (118, 1338), (122, 1324)]
# how the root lies: its tip to the right, sunk a little
SINKS = -9


def cut(name, outline):
    """What stands inside `outline` in a painting, its ground away."""
    whole = Image.open(path_of(name)).convert('RGB')
    box = (*np.min(outline, 0), *np.max(outline, 0))
    mask = Image.new('L', whole.size)
    ImageDraw.Draw(mask).polygon(outline, fill=255)
    size = [round((box[i + 2] - box[i]) / NEAR) for i in (0, 1)]
    values = np.asarray(whole.crop(box).resize(size, Image.NEAREST)).astype(int)
    pink = (values[..., 0] > values[..., 1] + 60) & (values[..., 2] > values[..., 1] + 45)
    solid = (np.asarray(mask.crop(box).resize(size, Image.NEAREST)) > 0) & ~pink

    return Image.fromarray(np.dstack([values, solid * 255]).astype(np.uint8))


def shaded(piece, light=1):
    values = pixels(piece)
    colour = values[..., :3].astype(float)
    middle = (colour[values[..., 3] > 0] @ (0.3, 0.59, 0.11)).mean()
    colour = np.clip(middle + (colour - middle) * APART, 0, 255)
    grey = (colour @ (0.3, 0.59, 0.11))[..., None]
    values[..., :3] = (grey + (colour - grey) * KEPT) * SHADE * light + GLOOM
    values[values[..., 3] == 0] = 0

    return image(values)


def root():
    """Once it hung over the kerb; turned to lie along the water, the day still on its upper side."""
    lying = cut('d-roots', ROOT).transpose(Image.Transpose.ROTATE_90).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    return lying.rotate(SINKS, Image.NEAREST, expand=True)


def fallen(number, turn):
    return Image.fromarray(drowned(number)).rotate(turn, Image.NEAREST, expand=True)


def dropped(out, piece, x, top):
    out.alpha_composite(piece.crop((0, 0, piece.width, max(1, min(piece.height, TALL - top)))), (x, top))


def lapped(out):
    """The water's line where it meets each shape: a short stroke on either side of it, and none in the
    gaps of a shape, where they would run together into a line."""
    values = pixels(out)
    solid = values[LINE_ROW, :, 3] > 0
    ends = np.flatnonzero(np.diff(solid.astype(int)))
    for left, right in zip(ends, ends[1:]):
        if right - left < 40:
            solid[left + 1:right + 1] = True

    for x in np.nonzero(solid & ~np.roll(solid, 1))[0]:
        values[LINE_ROW, x:x + 4] = GLINT

    for x in np.nonzero(solid & ~np.roll(solid, -1))[0]:
        values[LINE_ROW + 1, max(0, x - 5):x + 1] = GLINT

    values[values[..., 3] == 0] = 0

    return values


def layer():
    out = Image.new('RGBA', (WIDE, TALL))
    dropped(out, shaded(fallen(3, -16)), 2, 188)
    dropped(out, shaded(root(), 0.72), 420, 182)
    dropped(out, shaded(cut('d-chamber', BLOCK), 1.3), 980, 190)

    return Image.fromarray(few(lapped(out), COLOURS))


def layers():
    return {'conduit-fore': layer()}
