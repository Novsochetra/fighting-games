"""The four pillars of the two low halls, out of ChatGPT's second scene: head and foot as painted, the shaft some painted rows
shorter. `pk_hall_painted_halls.py` saves them. Columns and rows are those of the painting."""
import numpy as np

from pk_wall_painted_cut import LUMA, cut, flip, solid
from pk_wall_painted_tones import calmed

SCENE = 'gal-scene-2'
# dark to light, and the light each next tone begins at: the warm sandstone of the first scene's
SANDSTONE = ((30, 18, 13), (52, 32, 22), (78, 48, 32), (104, 64, 41), (121, 75, 47), (131, 82, 51), (141, 89, 55), (155, 99, 61),
             (178, 115, 70), (210, 143, 84))
SANDSTONE_LIGHTS = (30, 46, 62, 78, 90, 100, 109, 118, 134)
# the first and last column of a pillar, from each row on
OUTLINES = {
    'tall-west': ((118, 89, 109), (123, 91, 108), (127, 93, 107), (129, 94, 106), (181, 93, 107), (182, 93, 108), (185, 92, 109),
                  (189, 91, 110), (190, 90, 111)),
    'tall-east': ((118, 162, 181), (123, 164, 180), (127, 165, 179), (129, 166, 178), (181, 165, 179), (182, 165, 180),
                  (184, 164, 180), (185, 164, 181), (189, 162, 181), (190, 162, 183)),
    'short-west': ((134, 293, 311), (138, 295, 311), (139, 295, 310), (141, 296, 308), (181, 296, 309), (182, 295, 310),
                   (184, 295, 311), (185, 294, 312), (189, 293, 313)),
    'short-east': ((134, 354, 372), (138, 356, 370), (141, 357, 369), (181, 357, 370), (182, 356, 370), (184, 356, 371),
                   (185, 355, 372), (189, 354, 373)),
}
# past its foot is the kerb. The rows of the plain shaft, and how high a pillar stands under its roof
PAST, SHAFTS, HEIGHTS = 195, {'tall': (132, 179), 'short': (146, 179)}, {'tall': 66, 'short': 50}
# a line beside it no lighter than this is its own shadow on the wall, and parts it from the stones
SHADOW = 48
# a creeper hangs over the head of this one: it takes that of the other, turned over, by its first rows
OVERGROWN, HEAD_FROM, HEAD_ROWS = 'tall-east', 'tall-west', 11


def whole(name):
    """The pillar as painted, with the dark line round it."""
    ends = OUTLINES[name]
    top, left, past = ends[0][0], min(first for _, first, _ in ends) - 1, max(last for _, _, last in ends) + 1
    piece = cut(SCENE, (left, top, past, PAST))
    light = piece[..., :3] @ LUMA
    for row in range(len(piece)):
        first, last = [end[1:] for end in ends if end[0] <= row + top][-1]
        inside = np.zeros(piece.shape[1], bool)
        inside[first - left:last - left] = True
        beside = np.zeros_like(inside)
        beside[[first - left - 1, last - left]] = True
        piece[row, ~(inside | beside & (light[row] < SHADOW))] = 0

    return piece


def shorter(piece, first, past, by):
    """So many rows of the shaft left out where those that then meet are most alike."""
    shaft = piece[first:past, :, :3]
    at = first + min(range(1, len(shaft) - by), key=lambda row: np.abs(shaft[row - 1] - shaft[row + by - 1]).sum())

    return np.concatenate([piece[:at], piece[at + by:]])


def headed(piece, other):
    """The other's head, turned over, on the middle of this one."""
    head = flip(other[:HEAD_ROWS])
    middles = [np.flatnonzero(solid(part[HEAD_ROWS]))[[0, -1]].sum() // 2 for part in (piece, flip(other))]
    out = piece.copy()
    out[:HEAD_ROWS] = 0
    at = middles[0] - middles[1]
    columns = np.arange(max(0, at), min(out.shape[1], at + head.shape[1]))
    out[:HEAD_ROWS, columns] = head[:, columns - at]

    return out


def in_sandstone(piece, first, past):
    """The speckle goes off the smooth shaft; the mouldings are thin lines and keep every pixel."""
    tones = np.searchsorted(SANDSTONE_LIGHTS, piece[..., :3] @ LUMA)
    shaft = slice(first, past)
    tones[shaft] = calmed(tones[shaft], (piece[shaft][..., :3] @ LUMA > SHADOW).astype(int), rounds=1)
    out = piece.copy()
    out[..., :3] = np.array(SANDSTONE, float)[tones] * solid(piece)[..., None]

    return out


def pillar(name):
    piece, kind = whole(name), name.split('-')[0]
    if name == OVERGROWN:
        piece = headed(piece, whole(HEAD_FROM))
    first, past, by = *(row - OUTLINES[name][0][0] for row in SHAFTS[kind]), len(piece) - HEIGHTS[kind]

    return in_sandstone(shorter(piece, first, past, by), first, past - by)
