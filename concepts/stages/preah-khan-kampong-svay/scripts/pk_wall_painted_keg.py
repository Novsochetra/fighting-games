"""The raiders' powder keg out of `wall-things-2`, in the game's own box: whole staves, whole rows of them and a length of its
fuse are left out, none is squeezed. Three frames, as every keg has: unlit, its fuse burning, and flashing as it is about to
blow."""
import numpy as np

from pk_wall_painted_cut import THINGS, keyed, lay_on, under
from pk_wall_painted_tones import toned

BARREL, FUSE = (311, 62, 338, 101), (322, 49, 333, 56)
STAVES_OUT = (4, 11, 13, 15, 16, 20, 22)
ROWS_OUT = (4, 7, 12, 16, 17, 19, 20, 22, 23, 25, 26, 32, 35)
WOOD = ((44, 29, 24), (70, 47, 36), (96, 66, 48), (122, 87, 62), (150, 110, 78), (196, 146, 98))
LIGHTS, FLASHES = (38, 62, 84, 106, 134), (30, 55, 75, 95, 118)
# where the fuse stands on the cut keg, and where its spark is, from the keg's left and the fuse's top
FUSE_AT, SPARK_AT = 9, (18, 0)
FRAME = (30, 36)
SPARK = {(0, 0): 'fff6d0', (1, 0): 'ffe27a', (0, -1): 'ffe27a', (-1, 0): 'ffb63c', (0, 1): 'ffb63c', (1, -1): 'fff6d0',
         (2, -2): 'ffb63c', (-1, -2): 'ffe27a', (3, 0): 'ff8a2a', (1, -4): 'ff8a2a', (-3, -1): 'ff8a2a'}
FLASH = ('c8501c', 'e87a24', 'f8a838', 'fcd05c', 'ffec98', 'fffbe0')


def rgb(code):
    return [int(code[i:i + 2], 16) for i in (0, 2, 4)]


def sparked(canvas, x, y):
    for (aside, down), code in SPARK.items():
        if 0 <= y + down < canvas.shape[0]:
            canvas[y + down, x + aside] = [*rgb(code), 255]

    return canvas


def frames():
    barrel, fuse = np.delete(np.delete(keyed(THINGS, BARREL), ROWS_OUT, 0), STAVES_OUT, 1), keyed(THINGS, FUSE)
    whole = under(lay_on(np.zeros((len(fuse), barrel.shape[1], 4)), fuse, FUSE_AT, 0), barrel)
    width, height = FRAME
    left, top = (width - whole.shape[1]) // 2, height - len(whole)
    made = []
    for ramp, lights, burns in ((WOOD, LIGHTS, False), (WOOD, LIGHTS, True), ([rgb(code) for code in FLASH], FLASHES, True)):
        on = lay_on(np.zeros((height, width, 4)), toned(whole, ramp, lights, 0), left, top)
        made.append(sparked(on, left + SPARK_AT[0], top + SPARK_AT[1]) if burns else on)

    return made


def sheet_of_kegs():
    """Every pixel two by two, as the sheet it goes on is drawn at half its size."""
    return np.concatenate(frames(), axis=1).repeat(2, 0).repeat(2, 1)
