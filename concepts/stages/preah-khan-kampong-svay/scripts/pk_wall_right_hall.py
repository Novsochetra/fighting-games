"""The hall under the roof that falls, at the Outer Wall's right end: its far wall in the dusk with the barred window, and the
broken wall it ends at."""
import numpy as np

from pk_wall_painted_cut import FIRST, GATE_RUIN, GATE_SCENE, LUMA, cut, keyed, lay, solid
from pk_wall_painted_lay import wall_of
from pk_wall_painted_roof import SHADE, far_wall
from pk_wall_painted_sheets import calm
from pk_wall_painted_tones import toned
from pk_wall_right_courses import END, HALL, WORLD, on_screen
from pk_wall_right_scene import hall_wall
from pk_wall_right_tones import LOW_SUN, SHADED, SKY_LIGHT, edges, in_shade, softer, topped
from pk_wall_right_walls import closed

# the scene's own far wall, and where its window is in it
SCENE_AT, WINDOW, WINDOW_AT = (4638, 136), (305, 129, 348, 167), (4681, 144)
# the rows and columns of the window with its bars, the sky between them so light and so red, and what of its box is wall. Along
# a bar and along the sill a pixel has the middle light of those beside it
BETWEEN, SKY, SKY_RED, BESIDE = (slice(7, 33), slice(8, 38)), 150, 190, (slice(7, 33), (0, 1, 42))
ALONG, GOLD_ROW = 4, 33
WINDOW_TONES = ((34, 26, 22), (58, 41, 31), (82, 58, 41), (104, 74, 50), (130, 94, 62), (214, 150, 84))
WINDOW_LIGHTS = (36, 56, 72, 88, 125)
# the broken wall end of the sheet, on the wall in the open
BROKEN, BROKEN_AT, SUNLIT = (110, 8, 205, 67), (4741, 51), 60
# a crumb of joint that stands alone against the sky
CRUMB = (slice(26, 28), 8)
# what is wall there and no stone is joint
FAR_BEHIND, END_BEHIND = ((116, 232, 4649, 4748),), ((108, 232, 4747, 4836),)


def smoothed(piece, axis):
    beside = np.stack([np.roll(piece, step, axis) for step in range(-ALONG, ALONG + 1)])
    light = np.ma.median(np.ma.masked_array(beside[..., :3] @ LUMA, ~solid(beside)), 0).filled(0)

    return np.dstack([light, light, light, piece[..., 3]])


def window():
    raw = cut(GATE_SCENE, WINDOW)
    raw[BESIDE] = 0
    inside = raw[BETWEEN]
    inside[(inside[..., :3] @ LUMA > SKY) | (inside[..., 0] > SKY_RED)] = 0
    calm_one = smoothed(raw, 1)
    calm_one[BETWEEN[0]] = smoothed(raw, 0)[BETWEEN[0]]
    calm_one[GOLD_ROW] = raw[GOLD_ROW]

    return toned(calm_one, WINDOW_TONES, WINDOW_LIGHTS, 0)


def hall():
    """What the roof hides until it falls is laid of the plain wall's stones, the rest is the scene's."""
    on = closed(far_wall(on_screen(HALL), lambda _column, _row: 0), FAR_BEHIND, SHADE[1])
    lay(on, hall_wall(), SCENE_AT[0] - WORLD, SCENE_AT[1])
    piece = window()
    column, row = WINDOW_AT
    inside = np.zeros((*piece.shape[:2], 4))
    inside[BETWEEN] = 1
    left = column - WORLD - FIRST
    on[row:row + len(piece), left:left + piece.shape[1]][inside[..., 3] > 0] = 0

    return lay(on, piece, column - WORLD, row)


def end():
    on = closed(in_shade(wall_of(on_screen(END))), END_BEHIND)
    column, row = BROKEN_AT
    piece = edges(calm(keyed(GATE_RUIN, BROKEN), SHADED), LOW_SUN, slice(SUNLIT - row))
    piece[CRUMB] = 0

    return softer(lay(on, topped(edges(piece, SKY_LIGHT)), column - WORLD, row))
