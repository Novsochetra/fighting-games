"""The raiders' oxen where they stand tied by the Dry Forest's barricade: the pair of `oxen` (sp_life.py) in the shade
of the last trees, so the raiders' sand-coloured cloth does not melt into their cream hides, the back of the far one
seen over the near one's.

    dress/fo-oxen-0..4.png

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_oxen.py
"""
import numpy as np
from PIL import Image

from sp_zone_forest_ink import ART, saved

SHADE = np.array([0.6, 0.63, 0.67])
# their hides drawn in toward one cool grey, so horns and legs alone are dark and the raiders stand out before them
HIDE, DRAWN_IN = np.array([112, 116, 114]), 0.34
# their backs keep a little of the sun
LIT_ROWS, SUN = 6, 1.2
OUTLINE = (28, 38, 44)
# the low sun along the tops of their backs and heads, two rows of it, so they part from the pale tower behind
RIM = [(236, 208, 152), (190, 172, 136)]
# no lower than their necks
RIM_ROWS = 26


def shaded(array):
    out = array.copy()
    solid = array[..., 3] > 0
    tone = np.where(array[..., :3].sum(axis=-1, keepdims=True) > 240, SHADE, 1.0)
    out[..., :3] = np.rint(array[..., :3] * tone)

    hide = solid & (array[..., :3].sum(axis=-1) > 240) & (np.ptp(array[..., :3].astype(int), axis=-1) < 90)
    out[hide, :3] = np.rint(out[hide, :3] * (1 - DRAWN_IN) + HIDE * DRAWN_IN)

    tops = np.where(solid.any(axis=0), solid.argmax(axis=0), array.shape[0])
    rows = np.arange(array.shape[0])[:, None]
    lit = solid & (rows < tops + LIT_ROWS) & (rows % 2 + rows - tops < LIT_ROWS)
    out[lit, :3] = np.clip(out[lit, :3] * SUN, 0, 255)
    out[solid & (out[..., :3].sum(axis=-1) < sum(OUTLINE)), :3] = OUTLINE

    return out


# the far one's back: the near one's own, from its rump to its yoke, seen over it a hand higher and farther along
BACK, HIGHER, ALONG = (slice(0, 24), slice(0, 23)), 4, 8
HAZE, FARTHER = np.array([176, 176, 156]), 0.36


def rimmed(array):
    """the first rows of hide under the outline where that has the open air over it"""
    out = array.copy()
    solid = array[..., 3] > 0
    hide = solid & (array[..., :3].sum(axis=-1) > 250) & (np.ptp(array[..., :3].astype(int), axis=-1) < 60)
    for y, x in np.argwhere(hide[:RIM_ROWS]):
        over = [y - up for up in range(1, 4) if y < up or not solid[y - up, x]]
        if over and not hide[max(0, over[0] + 1):y, x].sum() > 1:
            depth = int(hide[max(0, over[0] + 1):y, x].sum())
            out[y, x, :3] = RIM[depth]

    return out


def paired(array):
    out = array.copy()
    back = array[BACK]
    for y, x in np.argwhere(back[..., 3] > 0):
        spot = (y - HIGHER, x + ALONG)
        if spot[0] >= 0 and array[spot][3] == 0:
            out[spot] = (*np.rint(back[y, x, :3] * (1 - FARTHER) + HAZE * FARTHER), 255)

    return out


if __name__ == '__main__':
    for frame in range(5):
        herd = np.asarray(Image.open(ART / f'dress/oxen-{frame}.png').convert('RGBA'))
        saved(paired(rimmed(shaded(herd))), f'dress/fo-oxen-{frame}.png')
