"""The Lower Tiers' front layer: the forest's crowns standing up from the screen's foot, nearer than
the fighters.
Writes `out/sheets/tiers-treetops.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import resized, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_paths import SHEETS  # noqa: E402
from kk_ramps import RAMPS, leafed, rgb  # noqa: E402

pv_cut.keyed = kk_key.keyed

def treetops(top=44, rows=64):
    # the forest's crowns standing up from the screen's foot, nearer than the fighters: every crown
    # in the leaf ramp by its own light and shade, darker than the play plane, the bare dead trees
    # that stand over the crowns taken out
    sea = trimmed(resized(kk_key.keyed('kk-canopy-sea'), 504 / 1568))
    values = np.asarray(sea).copy()
    stout = ndimage.binary_opening(values[..., 3] > 0, structure=np.ones((5, 9)))
    values[~stout] = 0
    paint = leafed(values[stout][:, :3].astype(float)) * 0.74 + np.array(rgb(RAMPS['teal'][0])) * 0.1
    values[stout, :3] = np.clip(paint, 0, 255).astype(np.uint8)
    out = np.asarray(Image.fromarray(values, 'RGBA').crop((0, top, sea.width, top + rows))).copy()
    for column in range(out.shape[1]):
        solid = out[:, column, 3] > 0
        # the crown's top is where 8 rows of paint begin: loose paint over it goes, and what is
        # clear under it is filled with deep leaf, so no sky shows under a crown
        runs = np.convolve(solid, np.ones(8), 'valid') == 8
        first = int(np.argmax(runs)) if runs.any() else out.shape[0]
        out[:first, column] = 0
        clear = out[first:, column, 3] == 0
        out[first:, column][clear] = (*rgb(RAMPS['leaf'][0]), 255)
    # a stub left standing over the crown line (what is left of a pale tree) is cut down to it
    tops = np.array([int(np.argmax(out[:, column, 3] > 0)) for column in range(out.shape[1])])
    for column in range(out.shape[1]):
        around = np.median(tops[max(0, column - 12):column + 13])
        if tops[column] < around - 6:
            out[:int(around), column] = 0

    return Image.fromarray(out, 'RGBA')


def main():
    SHEETS.mkdir(parents=True, exist_ok=True)
    tops = treetops()
    tops.save(SHEETS / 'tiers-treetops.png')
    print(tops.size)


if __name__ == '__main__':
    main()
