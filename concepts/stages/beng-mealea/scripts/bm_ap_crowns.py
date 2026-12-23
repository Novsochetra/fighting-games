"""The top of her skull drawn by hand where the painter's thrown hair hides it: one round from her brow to the
back of her head, a single dark line all over it, and the light on it in hard clusters that follow the round,
like the band on her upright head. Each is read as the maps of bm_ap_faces, but measured from the middle of her
face on a head already as big as the others: the first column, the first row and the map."""
import numpy as np

from bm_ap_curve import smooth
from bm_ap_cut import inside
from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS, LINE
from bm_ap_mass import beside
from bm_ap_tilt import turned

INK = {**dict(zip('01234567', HAIR_INKS)), **dict(zip('abcdef', FACE_INKS)), '_': CLEAR}

# thrown back it is her upright skull tipped with her face: the round of it from her brow over the top of her head to
# her nape, then back along her temple, as she looks ahead
ROUND = [(7, -19), (3, -25), (-3, -30), (-10, -33), (-18, -32), (-26, -27), (-32, -19), (-36, -9), (-37, 0), (-9, 0), (-8, -10)]
# where the ends of it lie over the locks that hang out of it, column by column
ENDS = (-3, -1, 0, -2, -5, -7, -6, -4, -6, -8, -5, -3)
# in profile, her hair before her: the hair of her far side goes down beside her brow in a thin strand
SWEEP = (-37, -34, [
    '_________________________________________________', '_____________________000000000___________________',
    '__________________00066553332200_________________', '________________006665322222201200_______________',
    '______________0066653222223320122300_____________', '_____________066632222222233220122330____________',
    '___________0066532222122222322012233200__________', '__________0666322222122222223220112332200________',
    '_________06663222221222222222322011223320________', '________0666322222212222222222322011223220_______',
    '________06632222221222222222223220011223320______', '_______066322222212222222222222320011223220______',
    '_______0632222221222222222222222320011223220_____', '______06532222222222622222222222230011122320_____',
    '______06322222632222622222232222212200111220_____', '_____063266616666622622322332221222300111220_____',
    '_____062266622465623361112223122222221100200____', '..........................................0100',
    '...........................................0200', '............................................020_',
    '.............................................20__', '.............................................10__',
    '.............................................10__', '.............................................10__',
    '.............................................0___',
])


def crowned(grid, middle, crown):
    ahead, up, rows = crown
    out = grid.copy()
    for y, row in enumerate(rows, start=middle[1] + up):
        for x, letter in enumerate(row, start=middle[0] + ahead):
            if letter != '.':
                out[y, x] = INK[letter]

    return out


def rounded(grid, middle, tips):
    """Her face alone, with the round of her skull behind it."""
    face = np.isin(grid, FACE_INKS)
    edge = smooth(turned(np.array([*ROUND, ROUND[0]], float), tips) + middle)
    skull = inside(grid.shape, [tuple(spot) for spot in edge.round().astype(int).tolist()]) & ~face
    out = np.where(skull & (grid == CLEAR), HAIR_INKS[2], grid)
    x, y = np.moveaxis(turned(np.dstack(np.mgrid[: grid.shape[0], : grid.shape[1]][::-1]) - middle, -tips), -1, 0)
    out[skull & (y > np.array(ENDS)[x.astype(int) % len(ENDS)])] = CLEAR
    out[skull & beside(face, (0, 1), (0, -1), (1, 0), (-1, 0))] = LINE

    return out
