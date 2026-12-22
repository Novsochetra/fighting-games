"""What hangs under the Dig's ground (`fringe-sp-dig.png`) came with sawn stubs of timber in it, dark down their length
with a flat pale foot, so that over dark earth nothing but the foot was seen, a chip in the air. Each is a root here:
one brown from top to tip, thinner and thinner. One more stub, stuck in a lump, is made stone as the lump is.
Laid twice it changes nothing.

Run after sp_kits.py dig: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_fringe.py
"""
import os

import numpy as np
from PIL import Image

from sp_zone_dig_draw import ART

FRINGE = os.path.join(ART, 'fringe-sp-dig.png')
# its rows and columns, and the stone's own tones: the edge that looks to the light, and its face
STUB = (slice(14, 24), slice(207, 214))
EDGE, FACE = (76, 72, 62), (55, 45, 40)
# lit side, body, shade
BROWN = [(128, 104, 74), (104, 84, 60), (66, 56, 48)]
# where each sawn stub was (left, right, the first row of it under its stone, its last), and the root in its place
# (the column it comes out at, its length, how far aside its tip is)
SAWN = [
    ((3, 9, 16, 28), (5, 21, -2)),
    ((11, 17, 17, 29), (13, 14, 2)),
    ((93, 98, 28, 38), (94, 11, 2)),
    ((102, 107, 15, 24), (103, 17, -2)),
    ((143, 149, 19, 23), (147, 15, -1)),
    ((154, 159, 24, 28), (156, 8, 1)),
    ((110, 120, 24, 39), (117, 14, -6)),
    ((240, 248, 9, 22), (244, 20, 1)),
    ((336, 344, 23, 30), (340, 13, -2)),
]
STONE_FOOT = (20, 30, 38)


def mended(values):
    out = values.copy()
    part = out[STUB]
    red, blue = part[..., 0].astype(int), part[..., 2].astype(int)
    pale = (part[..., 3] > 0) & (red > 85) & (red > blue + 20)
    part[pale, :3] = FACE
    part[pale & (red > 150) & (np.arange(part.shape[0])[:, None] < 5), :3] = EDGE

    return out


def grown(out, top, root, seed):
    """A root out of the stone's foot at `top`: three wide, then two, its last third one pixel, bending as it goes."""
    left, long, aside = root
    random = np.random.default_rng(seed)
    bend = random.uniform(0, 6)
    before = left
    for i in range(min(long, out.shape[0] - top)):
        share = i / long
        x = int(round(left + aside * share ** 1.4 + 0.8 * np.sin(bend + i / 3.1) - 0.8 * np.sin(bend)))
        tones = BROWN if share < 0.34 else BROWN[:2] if share < 0.66 else BROWN[1:2] if share < 0.88 else BROWN[2:]
        for j, tone in enumerate(tones):
            if 0 <= x + j < out.shape[1]:
                out[top + i, x + j] = (*tone, 255)

        # a bend in the thin of it keeps both columns for a row
        if len(tones) == 1 and x != before:
            out[top + i, before] = (*BROWN[2], 255)

        before = x


def rooted(values):
    out = values.copy()
    for at, ((left, right, top, foot), root) in enumerate(SAWN):
        out[top:foot + 1, left:right + 1] = 0
        solid = out[top - 1, left:right + 1, 3] > 0
        out[top - 1, left:right + 1][solid] = (*STONE_FOOT, 255)
        grown(out, top - 1, root, 40 + at)

    return out


if __name__ == '__main__':
    whole = np.asarray(Image.open(FRINGE).convert('RGBA'))
    Image.fromarray(rooted(mended(whole)), 'RGBA').save(FRINGE, optimize=True)
