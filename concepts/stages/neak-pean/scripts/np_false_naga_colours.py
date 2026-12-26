"""The one palette of the False Naga: made by the owner's Pixelize out of the painter's own colours. A pixel
only ever gets a colour that a pixel of the paintings has; none is moved or drawn."""
import sys

import numpy as np
from PIL import Image

from np_art import PIXELIZE
from np_settle import eyes

sys.path.append(str(PIXELIZE.parents[2] / 'src'))
from pixelize.merge import merged_palette  # noqa: E402

# so near in OKLab two tones are the same thing painted twice: a grain in the bone, not a sign or a line
STRAY = 0.08
BESIDE = ((0, 1), (0, -1), (1, 0), (-1, 0))
# of a painting's pixels one in so many is enough to know its colours
SAMPLE = 7


def painted_colours(pictures, most, rare=()):
    """The painter's colours in all the pictures, the most alike ones merged, and the rare ones kept."""
    seen = np.concatenate([rgb[solid][::SAMPLE] for rgb, solid in pictures]).astype(np.uint8)
    merged = merged_palette(Image.fromarray(seen[None]), most - len(rare)).getpalette()
    wanted = np.array([*np.reshape(merged[:(most - len(rare)) * 3], (-1, 3)), *rare])
    # a merged colour is a middle of several: the painted one nearest to it stands for them
    painted = np.unique(seen, axis=0).astype(int)

    return np.array([painted[((painted - colour) ** 2).sum(1).argmin()] for colour in wanted])


def in_colours(rgb, solid, colours):
    """The number of the nearest colour for each pixel of a painting, from 1, and 0 where it is clear."""
    table = Image.new('P', (1, 1))
    # the rest of the table repeats the first colour, or black would be one more to choose
    table.putpalette([*colours.ravel(), *np.tile(colours[0], 256 - len(colours))])
    flat = Image.fromarray(rgb.astype(np.uint8)).quantize(palette=table, dither=Image.Dither.NONE)
    index = np.asarray(flat).astype(int)

    return np.where(solid, np.where(index < len(colours), index, 0) + 1, 0)


def without_strays(index, colours, kept):
    """A pixel like none beside it takes the tone of the one it is nearly the same as, if there is one. The
    colours in `kept`, its light, stay where they are."""
    seen = eyes(colours)
    out = np.pad(index, 1)
    while True:
        moved = 0
        for y, x in np.argwhere(out):
            here = out[y, x]
            beside = [out[y + down, x + across] for down, across in BESIDE]
            if kept[here - 1] or here in beside or not any(beside):
                continue

            gap, tone = min((np.linalg.norm(seen[near - 1] - seen[here - 1]), near) for near in beside if near)
            if gap <= STRAY:
                out[y, x] = tone
                moved += 1

        if not moved:
            return out[1:-1, 1:-1]


def indexed(index, colours):
    out = Image.fromarray(index.astype(np.uint8), 'P')
    out.putpalette([0, 0, 0, *colours.ravel()])
    out.info['transparency'] = 0

    return out
