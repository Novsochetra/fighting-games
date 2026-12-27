"""The single stones of the court, each cut whole out of the scene `gal-court` or its sheet `gal-court-parts` along its own dark
joint, in the tones of the dusk: its marks, its worn corners and its light edge stay as painted."""
from functools import cache

import numpy as np

from pk_hall_painted_east_tones import in_tones
from pk_hall_painted_roof_stones import largest
from pk_sheet import keyed
from pk_wall_painted_cut import LUMA, flip, painting
from pk_wall_painted_fitted import fitted

# in the scene and on the sheet: first column, first row, past the last
SCENE = {
    # what is walked on, from its light edge down
    'top-a': (90, 138, 106, 146), 'top-b': (106, 138, 129, 146), 'top-c': (129, 138, 146, 146), 'top-d': (145, 138, 166, 146),
    'top-e': (165, 138, 186, 146), 'top-f': (185, 138, 198, 146), 'top-g': (197, 138, 213, 146), 'top-h': (212, 138, 224, 146),
    'top-i': (223, 138, 240, 146), 'top-j': (239, 138, 254, 146), 'top-k': (253, 138, 269, 146), 'top-l': (268, 138, 288, 146),
    'top-m': (287, 138, 305, 146),
    'step-a': (75, 144, 93, 153), 'step-b': (47, 153, 60, 162), 'step-c': (58, 153, 77, 162), 'step-d': (302, 146, 320, 154),
    'step-e': (316, 153, 333, 162), 'step-f': (331, 160, 348, 168), 'low-a': (12, 165, 34, 173), 'low-b': (32, 165, 50, 173),
    'low-c': (346, 165, 367, 173),
    # both arches: what lies over them, and what carries that at either side, from the top
    'great-over-a': (122, 146, 145, 156), 'great-over-b': (143, 146, 162, 156), 'great-left-a': (117, 154, 132, 162),
    'great-left-b': (112, 160, 128, 168), 'great-left-c': (110, 167, 124, 174), 'great-left-d': (106, 173, 121, 186),
    'great-left-e': (106, 185, 121, 193), 'great-right-a': (152, 154, 166, 162), 'great-right-b': (156, 160, 171, 168),
    'great-right-c': (160, 167, 175, 174), 'great-right-d': (164, 173, 178, 186), 'great-right-e': (164, 185, 178, 193),
    'small-over-a': (237, 158, 254, 167), 'small-over-b': (252, 158, 267, 167), 'small-left-a': (233, 166, 246, 173),
    'small-left-b': (231, 172, 242, 179), 'small-left-c': (231, 178, 241, 186), 'small-left-d': (231, 185, 241, 193),
    'small-right-a': (258, 166, 271, 173), 'small-right-b': (262, 172, 273, 179), 'small-right-c': (263, 178, 273, 186),
    'small-right-d': (263, 185, 273, 193),
    # the wall between them
    'sand-long': (64, 161, 99, 178), 'sand-low': (77, 177, 107, 192), 'sand-wide': (178, 177, 208, 192), 'sand-high': (212, 152, 233, 168),
    'sand-square': (282, 159, 304, 176), 'sand-broken': (324, 173, 358, 191), 'sand-left': (2, 173, 29, 188),
    'rust-tall': (49, 161, 66, 178), 'rust-flat': (77, 152, 99, 162), 'rust-long': (179, 146, 203, 159), 'rust-big': (172, 158, 194, 178),
    'rust-small': (239, 146, 257, 159), 'rust-square': (283, 146, 304, 160), 'rust-low': (273, 175, 295, 192), 'rust-thin': (207, 185, 232, 192),
    'wine-small': (93, 146, 112, 156), 'wine-flat': (161, 147, 179, 159), 'wine-square': (200, 146, 214, 159), 'wine-high': (193, 158, 214, 177),
    'wine-big': (210, 166, 233, 186), 'wine-flat-b': (256, 146, 284, 159), 'wine-long': (303, 161, 333, 176), 'wine-low': (294, 175, 325, 192),
    'wine-a': (28, 177, 53, 192), 'wine-b': (52, 177, 77, 192), 'wine-tall': (98, 162, 110, 177), 'bit-a': (269, 155, 284, 169),
    'bit-b': (301, 154, 317, 162), 'bit-c': (213, 146, 228, 153),
}
PARTS = {
    'p-top-a': (176, 8, 190, 17), 'p-top-b': (189, 8, 206, 17), 'p-top-c': (206, 8, 221, 17), 'p-top-d': (220, 8, 237, 17),
    'p-top-e': (236, 8, 249, 17), 'p-top-f': (248, 8, 265, 17), 'p-top-g': (167, 88, 176, 96), 'p-top-h': (175, 88, 189, 96),
    'p-top-i': (187, 88, 199, 96), 'p-top-j': (198, 88, 230, 96), 'p-step-a': (160, 20, 178, 29), 'p-step-b': (150, 30, 165, 38),
    'p-step-c': (228, 96, 243, 107), 'p-step-d': (240, 108, 263, 118), 'p-step-e': (259, 120, 290, 129),
    'p-sand-long': (152, 38, 184, 54), 'p-sand-low': (164, 54, 186, 71), 'p-sand-square': (246, 48, 263, 65), 'p-sand-high': (212, 112, 230, 130),
    'p-sand-up': (211, 97, 229, 112), 'p-sand-tall': (163, 111, 172, 130), 'p-rust-big': (150, 129, 171, 150), 'p-rust-tall': (203, 129, 221, 150),
    'p-rust-arch': (201, 107, 212, 128), 'p-rust-top': (243, 17, 263, 31), 'p-rust-mid': (242, 31, 255, 47), 'p-rust-flat': (165, 29, 183, 39),
    'p-rust-bit': (229, 107, 241, 118), 'p-wine-a': (150, 54, 165, 71), 'p-wine-b': (150, 109, 164, 128), 'p-wine-c': (229, 117, 252, 131),
    'p-wine-d': (220, 130, 246, 150), 'p-wine-e': (177, 17, 195, 30), 'p-wine-f': (254, 30, 264, 47),
    'p-left-a': (185, 53, 198, 63), 'p-left-b': (185, 62, 198, 71), 'p-left-c': (187, 42, 198, 53), 'p-right-a': (234, 53, 246, 62),
    'p-right-b': (234, 61, 246, 71), 'p-jamb-a': (170, 133, 180, 143), 'p-jamb-b': (170, 142, 180, 151), 'p-jamb-c': (194, 133, 203, 143),
    'p-jamb-d': (194, 142, 203, 151),
}
# a stone is so much of its own middle light at the least, and no joint is so light
OWN, JOINT_LIGHT = 0.6, 34
# a line at its rim that is painted over less than this share of its length is no edge of its own, but the dark of the joint
FULL = 0.55


@cache
def whole(name):
    """The painted stone alone: no joint, no corner of its neighbours, no magenta."""
    x0, y0, x1, y1 = (SCENE | PARTS)[name]
    art = painting('gal-court-parts' if name in PARTS else 'gal-court')[y0:y1, x0:x1]
    piece = keyed(art) if name in PARTS else np.dstack([art, np.full(art.shape[:2], 255.0)])
    light = np.where(piece[..., 3] > 0, piece[..., :3] @ LUMA, 0)
    middle = np.median(light[2:-2, 2:-2])
    there = largest(np.pad(light > max(JOINT_LIGHT, OWN * middle), 3))[3:-3, 3:-3]
    rows, columns = (np.flatnonzero(there.sum(axis) > FULL * there.sum(axis).max()) for axis in (1, 0))
    box = slice(rows[0], rows[-1] + 1), slice(columns[0], columns[-1] + 1)

    return np.dstack([piece[..., :3], there * 255.0])[box]


@cache
def picked(name, kind, wider=0, higher=0):
    """`-` before a name: turned over. So many columns wider and rows higher, or fewer of them."""
    piece = whole(name.lstrip('-'))
    piece = in_tones(piece, (piece[..., 3] > 0).astype(int), (kind,))
    piece = fitted(piece, wider, higher) if wider or higher else piece

    return flip(piece) if name.startswith('-') else piece
