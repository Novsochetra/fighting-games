"""The wall of the Drowned Causeway: old uneven masonry out of ../chatgpt/rework/cw-wall-b.png, and under the
water the same stones with their slime, weed and mussels out of cw-wall-wet.png, which lies on it stone for
stone. It is as wide as the zone, so that every stretch shows a part of the painting of its own; one passes
into the next only behind an arch, a pier or a step. np_kit_causeway.py lays it in the strip kit."""
import numpy as np
from PIL import Image

from np_settle import settled
from np_zone_causeway_painted import LAKE, LIGHT, LINE, cut, drowned, masonry, tinted

# a zone offset o lies in the pictures' column o + 4
WIDTH, HEIGHT, SHIFT = 1792, 272, 4
# no stone of the wall comes near the light of the kerb a man walks on
GLARE, KEPT = 140, 0.35
# the drowned stones in the jade of the piers beside them, their pale weed held down as it lies in a dark foot
WET_LIFT, WET_COLOUR = (0.97, 0.98, 0.99), 0.64
WET_GLARE = 118
# (the offset a stretch of wall begins at, the painting's column and row at the screen's upper left corner)
STRETCHES = [(-492, 40, 20), (-260, 120, 90), (-4, 30, 0), (236, 0, 60), (620, 10, 10), (1010, 150, 40)]
# before the weir the lake stands lower
WEIR = 156
# the dark of the deep, and how much of it lies over the screen's lowest row
DEEP, DEEPEST, FOOT = np.array((14, 46, 50)), 0.62, 216
# it deepens in so many steps, so its colours stay few
DEPTHS = 9


def pixels(picture):
    return np.asarray(picture.convert('RGBA'))


def dulled(picture, glare=GLARE):
    out = pixels(picture).astype(float)
    light = np.maximum((out[..., :3] @ LIGHT)[..., None], 1)
    out[..., :3] *= np.where(light > glare, (glare + (light - glare) * KEPT) / light, 1)

    return Image.fromarray(out.round().astype(np.uint8))


def dry_stone():
    """On the painter's own pixels: its joints, cracks and stains are what makes it old."""
    return pixels(settled(dulled(masonry('cw-wall-b', 256, colours=28, keyed=False)), 0.02))


def wet_stone():
    return pixels(settled(dulled(tinted(cut('rework/cw-wall-wet', 256, 32, False), WET_LIFT, WET_COLOUR), WET_GLARE)))


def wall(painted):
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    rows = np.arange(HEIGHT)
    for i, (start, column, row) in enumerate(STRETCHES):
        end = STRETCHES[i + 1][0] if i + 1 < len(STRETCHES) else STRETCHES[0][0] + WIDTH
        columns = np.arange(end - start)
        part = painted[(rows + row)[:, None] % painted.shape[0], (columns + column)[None] % painted.shape[1]]
        out[:, (columns + start + SHIFT) % WIDTH] = part

    return out


def deepened(picture, line):
    """The rows under the line go into the dark, the more the lower they lie."""
    share = np.interp(np.arange(HEIGHT), (line, FOOT), (0, DEPTHS), left=0).round()[:, None, None] * DEEPEST / DEPTHS
    out = picture.astype(float)
    out[..., :3] = out[..., :3] * (1 - share) + DEEP * share

    return out.round().astype(np.uint8)


def under_water():
    """The dry wall with its dark tide down to the water, then the wet one: from the lake's line before the
    weir, from the causeway's behind it."""
    dry, wet = wall(dry_stone()), wall(wet_stone())
    rows = np.arange(HEIGHT)[:, None, None]
    lake, line = (
        deepened(np.where(rows < at, pixels(drowned(Image.fromarray(dry), 0, at)), wet), at) for at in (LAKE, LINE)
    )
    offsets = (np.arange(WIDTH) - SHIFT + 492) % WIDTH - 492

    return np.where((offsets < WEIR)[None, :, None], lake, line)
