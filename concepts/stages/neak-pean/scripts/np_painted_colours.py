"""One palette for a set of pictures: made by the owner's Pixelize out of the painter's own colours.
A pixel only ever gets a colour that a pixel of the painting has; none is moved or drawn."""
import sys

import numpy as np
from PIL import Image

from np_art import PIXELIZE
from np_settle import eyes

sys.path.append(str(PIXELIZE.parents[2] / 'src'))
from pixelize.merge import merged_palette  # noqa: E402

# so near in OKLab two tones are the same thing painted twice: a sprinkle, not an eye or a line
STRAY = 0.06
BESIDE = ((0, 1), (0, -1), (1, 0), (-1, 0))


def painted_colours(pictures, most, rare=()):
    """The painter's colours in all the pictures, the most alike ones merged, and the rare ones kept."""
    colours = np.concatenate([pixels[pixels[..., 3] > 0][:, :3] for pixels in pictures])
    merged = merged_palette(Image.fromarray(colours[None]), most - len(rare)).getpalette()
    found = merged[:(most - len(rare)) * 3] + [part for colour in rare for part in colour]
    palette = Image.new('P', (1, 1))
    # the rest of the table repeats the first colour, or black would be one more to choose
    palette.putpalette(found + found[:3] * (256 - most))

    return palette


def without_strays(index, palette):
    """A pixel like none beside it takes the tone of the one it is nearly the same as, if there is one."""
    seen = eyes(np.reshape(palette.getpalette(), (-1, 3)))
    out = np.pad(index, 1)
    while True:
        moved = 0
        for y, x in np.argwhere(out):
            here = out[y, x]
            beside = [out[y + down, x + across] for down, across in BESIDE]
            if here in beside or not any(beside):
                continue

            gap, tone = min((np.linalg.norm(seen[near - 1] - seen[here - 1]), near) for near in beside if near)
            if gap <= STRAY:
                out[y, x] = tone
                moved += 1

        if not moved:
            return out[1:-1, 1:-1]


def in_colours(pixels, palette):
    """Which colour of the palette each pixel is, from 1, and 0 where it is clear."""
    flat = Image.fromarray(pixels).convert('RGB')
    index = np.asarray(flat.quantize(palette=palette, dither=Image.Dither.NONE))

    return without_strays(np.where(pixels[..., 3] > 0, index + 1, 0).astype(np.uint8), palette)


def indexed(index, palette, most):
    out = Image.fromarray(index, 'P')
    out.putpalette([0, 0, 0, *palette.getpalette()[:most * 3]])
    out.info['transparency'] = 0

    return out
