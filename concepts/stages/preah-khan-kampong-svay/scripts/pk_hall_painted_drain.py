"""The water that runs out under the terrace of the water gate, out of its older pictures: only graded, from teal to the
brown of the galleries' pools, and a step darker at its left, where the culvert turns away from the evening. The darker half ends
where its own strokes end, so no edge is ruled.
`pk_hall_painted_road` saves it with the stones round it, for `pk_moat_painted_drain` to begin with: the game shows only what that makes."""
import numpy as np
from PIL import Image

from pk_sheet import ROOT, picture_of
from pk_wall_painted_save import written

PUT_AWAY = ROOT / 'concepts/stages/preah-khan-kampong-svay/build/rework/old'
OLD, MOAT = PUT_AWAY / 'galleries', PUT_AWAY / 'moat'
FILES = ('drain-water', *(f'drain-flow-{beat}' for beat in range(6)))
# the tones of the water and of the light on it, from dark to light; the last is the evening in it
LADDER = np.array(((27, 45, 50), (33, 58, 62), (40, 69, 72), (44, 74, 76), (52, 86, 90), (74, 104, 92), (130, 112, 78)))
# what each is here
BROWN = np.array(((46, 29, 22), (51, 33, 25), (59, 37, 27), (69, 42, 29), (85, 48, 32), (110, 66, 40), (138, 90, 52)))
# the column round which the darker half ends, and how far off a stroke's end may be for it
TURNS, REACH = 52, 12


def turn_of(row, before):
    """The end of a stroke that lies nearest; where there is none the row above says it."""
    ends = np.flatnonzero((row[1:] != row[:-1]).any(1)) + 1
    near = ends[abs(ends - TURNS) <= REACH]

    return near[abs(near - TURNS).argmin()] if near.size else before


def graded(water, turns):
    out = water.copy()
    off = abs(water[..., None, :3].astype(int) - LADDER).sum(-1)
    known = (off.min(-1) == 0) & (water[..., 3] > 0)
    darker = np.arange(water.shape[1]) < np.array(turns)[:, None]
    out[known, :3] = BROWN[np.maximum(off.argmin(-1) - darker, 0)][known]

    return out


def drained():
    pictures = {name: np.array(Image.open(OLD / f'{name}.png').convert('RGBA')) for name in FILES}
    turns, turn = [], TURNS
    for row in pictures[FILES[0]][..., :3]:
        turn = turn_of(row, turn)
        turns.append(turn)

    for name, water in pictures.items():
        written(picture_of(graded(water, turns)), MOAT / f'{name}.png')
