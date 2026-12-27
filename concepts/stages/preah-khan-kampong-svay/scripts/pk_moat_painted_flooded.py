"""The flooded court behind the Fallen Galleries an hour later (`moat/flooded-court`, and its strokes that rock, `-ripple`): the picture
`gallery/evening-court` as it is, in the tones of the Lily Moat, so that on both sides of the last tower it is one evening. The way of
light on it goes, as the sun is then behind the tower; other water of the same rows lies there.

    ~/flux3-env/bin/python pk_moat_painted_flooded.py
"""
import numpy as np
from PIL import Image

from pk_hall_painted_court import RIPPLES, ripple
from pk_moat_painted_keep import MOAT, kept, reduced
from pk_moat_painted_tones import FAR, graded, strokes_at, water_at
from pk_wall_painted_cut import LUMA

COURT = MOAT.parent / 'gallery' / 'evening-court.png'
# the row its water begins on and that of ours: from there to the screen's foot its rows have the tones of all of ours
SHORE, OURS, FOOT = 113, 135, 216
# the light's own columns, and how far off lies the water that takes its place, row by row
LIT, BESIDE = slice(268, 346), (-90, 104, -118, 92, 131, -101)
# the two waters meet between two strokes: where, for some columns, both are at most so much off the plain water of the row
STILL, CALM = 5, 3
# how much lighter than the plain water of its row a stroke is that has the whole of our stroke's colour, and what each has at the most
WHOLE, MOST = 34, 0.62
TONES, COLOURS = 14, 56


def court():
    return np.array(Image.open(COURT).convert('RGBA')).astype(float)


def meeting(line, other, column, way):
    """From this column on that way, the first one where no stroke of either is cut."""
    off = np.maximum(*(np.abs(light - np.median(light)) for light in (line[..., :3] @ LUMA, other[..., :3] @ LUMA)))
    while off[column - CALM:column + CALM].max() > STILL and abs(column - LIT.start) < 200:
        column += way

    return column


def water(art):
    out = art.copy()
    for row, line in enumerate(art):
        other = np.roll(line, -BESIDE[(row // 2) % len(BESIDE)], 0)
        first, past = meeting(line, other, LIT.start, -1), meeting(line, other, LIT.stop, 1)
        out[row, first:past] = other[first:past]

    light = out[..., :3] @ LUMA
    share = np.clip((light - np.median(light, 1, keepdims=True)) / WHOLE, -0.12, 1)[..., None] * MOST
    rows = np.interp(np.arange(len(art)), (0, len(art)), (OURS, FOOT))
    still, stroke = water_at(rows)[:, None], strokes_at(rows)[:, None]

    return np.dstack([still + (stroke - still) * share, art[..., 3]])


def flooded():
    art = court()

    return reduced(np.concatenate([graded(art[:SHORE], FAR, TONES, rounds=0), water(art[SHORE:])]), COLOURS)


if __name__ == '__main__':
    whole = kept('flooded-court', flooded())
    assert whole.shape[0] == FOOT and RIPPLES[0] > SHORE
    kept('flooded-court-ripple', ripple(whole))
