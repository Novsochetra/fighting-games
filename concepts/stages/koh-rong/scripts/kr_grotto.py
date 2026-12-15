"""The lamp lift's grotto, solid (round-7 review rows 2-4): four rounds of a see-through mouth
failed, so the cave is rock all through, as Bokor's goods lift's shaft is brick all through. Where
the painting opened on the sea, the second grotto painting's rock fills it, a shade deeper; the
painting's water is rock too. Light comes from two lantern niches and a candle shrine on the rock
and from the sea's glow on one clean ragged lip at its foot, under which nothing is drawn, so the
Cove rises behind that lip at the ride's end.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from kr_cut import array, fold, painting, picture, resized
from kr_lift_shaft import piece, placed, shaded
from kr_props import finished
from kr_rides import GROTTO_ROWS, GROTTO_SCALE, MOUTH, lifted, lit_lip, near_walls

# the second painting's plain rock (left of its mouth, under its skylight, over its rings),
# mirrored back and forth to cover the open parts
SOURCE = (0, 480, 380, 920)
# the lip's mean row and how far it wanders, in the grotto's own rows (384)
LIP_ROW, LIP_SWING = 358, 9
RIM = (110, 196, 206)
# (piece, left, top) on the rock: the light the grotto has
LAMPS = [('niche-lit', 58, 132), ('niche-lit', 300, 96), ('shrine', 196, 236)]


def open_parts(values):
    # the sea and sky seen through the mouth, and the grotto's own water: what must become rock
    left, top, right, bottom = MOUTH
    box = values[top:bottom, left:right]
    sea = (box[..., :3].mean(axis=2) > 110) & (box[..., 2] > box[..., 0] + 15)
    sea |= (box[..., 2] > box[..., 0] + 40) & (box[..., 1] > box[..., 0] + 30) & (box[..., :3].mean(axis=2) > 70)
    sea = ndimage.binary_dilation(sea | (box[..., :3].max(axis=2) < 30), iterations=3)
    mask = np.zeros(values.shape[:2], bool)
    mask[top:bottom, left:right] = ndimage.binary_fill_holes(ndimage.binary_closing(sea, iterations=4))
    side = values[500:, 600:]
    mask[500:, 600:] |= (side[..., 2] > side[..., 0] + 30) & (side[..., 1] > side[..., 0] + 25) & (side[..., :3].mean(axis=2) > 60)
    lower = values[900:]
    teal = (lower[..., 2] - lower[..., 0] > 45) & (lower[..., 1] - lower[..., 0] > 35)
    pale = lower[..., :3].min(axis=2) > 150
    mask[900:] |= ndimage.binary_closing(teal | pale, iterations=3)

    return ndimage.binary_dilation(mask, iterations=2)


def bounced(offset, span):
    # a coordinate run back and forth over a span, so the rock it reads never shows a seam
    turn = np.mod(offset, 2 * span)

    return np.where(turn < span, turn, 2 * span - 1 - turn)


def filled(values):
    # the open parts take the second painting's plain rock, a shade deeper, so the mouth reads as
    # a bay of rock going back, not a hole
    rock = array(painting('kr-shaft-grotto-b').convert('RGBA'))
    left, top, right, bottom = SOURCE
    mask = open_parts(values)
    ys, xs = np.nonzero(mask)
    stretch = (right - left) / (MOUTH[2] - MOUTH[0])
    source_x = left + bounced(((xs - MOUTH[0]) * stretch).astype(int), right - left)
    # down to the grotto's foot (painting row 1290), so no turn of the rock shows above it
    source_y = top + np.clip(((ys - MOUTH[1]) * (bottom - top) / (1290 - MOUTH[1])).astype(int), 0, bottom - top - 1)
    values[ys, xs, :3] = rock[source_y, source_x, :3] * 0.82
    values[..., 3] = 255

    return values


def lip_line(width, seed=17):
    rng = np.random.default_rng(seed)
    xs = np.arange(width)
    wander = LIP_SWING * np.sin(xs / 41 + 1.1) + 5 * np.sin(xs / 13.7)
    jag = np.convolve(rng.integers(-4, 5, width), np.ones(3) / 3, mode='same')

    return (LIP_ROW + wander + jag).astype(int)


def lipped(values):
    # one ragged foot of rock: nothing under it, no loose island, no hole, its edge lit by the sea
    line = lip_line(values.shape[1])
    for x, row in enumerate(line):
        values[row:, x, 3] = 0
    solid = values[..., 3] > 0
    labels, count = ndimage.label(solid)
    if count > 1:
        sizes = ndimage.sum(solid, labels, range(1, count + 1))
        solid = labels == (int(np.argmax(sizes)) + 1)
    solid = ndimage.binary_fill_holes(solid)
    values[..., 3] = np.where(solid, 255, 0)
    foot = solid & ~np.pad(solid, 1)[2:, 1:-1]
    values[foot, :3] = RIM
    above = np.roll(foot, -1, axis=0) & solid
    values[above, :3] = values[above, :3] * 0.5 + np.array(RIM) * 0.5

    return values, line


def drips(values, line, seed=19):
    # short drips hang off the lip, joined to it, catching the sea's light at their tips
    rng = np.random.default_rng(seed)
    for x in range(8, values.shape[1] - 8, int(rng.integers(14, 22))):
        x += int(rng.integers(-4, 5))
        length = int(rng.integers(3, 9))
        row = line[x] - 1
        for i in range(length):
            width = 2 if i < length - 2 else 1
            values[row + i, x:x + width, :3] = (54, 76, 86) if i < length - 1 else RIM
            values[row + i, x:x + width, 3] = 255


def lamps(values):
    dressing = 'kr-shaft-dressing'
    pictures = {
        'niche-lit': finished(piece(dressing, 3, 26), 'hill', 0.04, 32),
        'shrine': finished(piece('kr-tile-hill-dress-b', 3, 26), 'hill', 0.04, 32),
    }
    lit = []
    for name, left, top in LAMPS:
        values = placed(values, pictures[name], left, top)
        image = pictures[name]
        lit.append([left + image.width // 2, top + int(image.height * 0.55)])

    return values, lit


def grotto():
    values = filled(array(painting('kr-shaft-grotto').convert('RGBA')))
    top, bottom = GROTTO_ROWS
    fine = array(resized(picture(values[top:bottom]), GROTTO_SCALE))
    fine[..., 3] = 255
    full = near_walls(array(lifted(picture(fine), share=0.32)))
    full = array(shaded(lit_lip(full), 0.92, 0.06))
    full, lit = lamps(full)
    full, line = lipped(full)
    drips(full, line)
    print('shaft-grotto lip rows', int(line.min()), 'to', int(line.max()), 'lights', lit)

    return fold(picture(full), 64)
