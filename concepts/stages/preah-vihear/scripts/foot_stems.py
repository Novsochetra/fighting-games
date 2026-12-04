"""The stems the Cliff Foot's rock shelves balance on (design ruling F2): boulders behind the
fighters, no collision, standing on the ground and tucked 2 px into the shelf's underside, so no
shelf floats. Cut from `pv-foot-boulders-fix`, lit on the right like every piece at the foot.
"""
import numpy as np
from PIL import Image

from pv_cut import array, despeckled, fold, picture, rim_lit, sheet_pieces, trimmed
from ramps import toward_ramps

RIM = (244, 184, 96)
WARM = (176, 112, 64)


def boulder(index, width, height):
    piece = trimmed(sheet_pieces('pv-foot-boulders-fix')[index][1])

    return despeckled(piece.resize((width, height), Image.Resampling.LANCZOS), 6)


def finished(image):
    # the boulders take the warm earth's light, never the slate
    values = array(image)
    values[..., :3] = values[..., :3] * 0.7 + np.array(WARM) * 0.3

    return toward_ramps(fold(rim_lit(picture(values), RIM, ring=0), 32), 0.2)


def stack(width, height):
    # two boulders, the narrower on top
    out = Image.new('RGBA', (width, height))
    lower = boulder(2, width, height // 2 + 2)
    upper = boulder(0, width * 2 // 3, height // 2 + 2)
    out.alpha_composite(upper, ((width - upper.width) // 2, 0))
    out.alpha_composite(lower, (0, height - lower.height))

    return out


def pieces():
    return {
        'stem-slab': finished(boulder(0, 32, 10)),
        'stem-depot': finished(boulder(2, 32, 18)),
        'stem-stack': finished(stack(40, 34)),
    }
