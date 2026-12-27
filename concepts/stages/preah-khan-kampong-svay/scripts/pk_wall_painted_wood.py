"""The raiders' scaffold and hoist of wall-scene-c, taken apart at their lashings and put together again at the game's
heights."""
import numpy as np

from pk_wall_painted_cut import LUMA, WORKS, cut, flip, lay, longer, painting, sheet, solid_rows, there_and_back, under
from pk_wall_painted_works import (
    BOARDS, BRACES, ENDS, GUY, HOIST, LASHED, LEG, LEGS, LOOKOUT_POLES, POLES, POST, POST_LASHED, SCAFFOLD_POLES)

# the light tone of the hoist's own wood; no wood has so much blue beside its red
WOOD_LIGHT, PINK = (136, 94, 67), 0.44


def behind():
    """What shows between the poles, row by row: the sky, the strip beside the scaffold, the field."""
    art = painting(WORKS)

    return np.concatenate([
        np.median(art[:105, 150:245], 1), np.median(art[105:149, 131:137], 1), np.median(art[149:, 84:122], 1)])


def off_sky(box, limit, whole=True):
    """What stands before the sky in the box; `whole`: a beam or a pole, with no holes in a row."""
    x0, y0, x1, y1 = box
    piece = cut(WORKS, box)
    mask = np.abs(piece[..., :3] - behind()[y0:y1, None]).max(-1) > limit
    piece[..., 3] = (solid_rows(mask) if whole else mask) * 255.0

    return piece


def pole(on, which, column, row, foot, lashings):
    top, shaft = cut(WORKS, POLES[which]['top']), cut(WORKS, POLES[which]['shaft'])
    lay(on, under(top)[:foot - row], column, row)
    lay(on, shaft[there_and_back(len(shaft), max(foot - row - len(top), 0))], column, row + len(top))
    for name, at in lashings:
        lay(on, cut(WORKS, LASHED[name]), column - 1, at)


def leg(on, column, row, foot, mirrored):
    piece = longer(off_sky(LEG, 44), foot - row)
    lay(on, flip(piece) if mirrored else piece, column, row)


def deck(on, name):
    """Boards of a deck; under the last row the light shows between them."""
    box, to = BOARDS[name]
    boards = cut(WORKS, box)
    boards[-1, boards[-1, :, 0] > 110, 3] = 0
    lay(on, off_sky(ENDS[name][0], 40), *ENDS[name][1])
    lay(on, boards, *to)
    lay(on, off_sky(BRACES[name][0], 34 if name == 'high' else 44), *BRACES[name][1])


def scaffold():
    on = sheet()
    leg(on, *LEGS['scaffold'])
    pole(on, *SCAFFOLD_POLES[0])
    deck(on, 'low')
    pole(on, *SCAFFOLD_POLES[1])

    return on


def lookout():
    on = sheet()
    leg(on, *LEGS['lookout'])
    pole(on, *LOOKOUT_POLES[0])
    deck(on, 'high')
    for one in LOOKOUT_POLES[1:]:
        pole(on, *one)

    return on


def guy():
    """The rope from the beam down to the foot of the post, where it is tied."""
    line = 296.5 + (np.arange(50, 104) - 50) * 0.3
    rope = off_sky((294, 50, 314, 104), 24, whole=False)
    rope[..., 3] *= np.abs(np.arange(294, 314) - line[:, None]) <= 2

    return longer(rope, 70)


def post():
    """The post alone: the stay behind it is a piece of its own."""
    piece = off_sky((314, 41, 324, 105), 26)
    lashed = np.zeros(piece.shape[0], bool)
    for first, past in POST_LASHED:
        lashed[first:past] = True
    piece[~lashed, :POST[0]] = piece[~lashed, POST[1]:] = 0

    return under(piece[:57], piece[37:54], piece[57:])


def stay():
    """The one behind the post. The evening's pink had come into its light side."""
    piece = off_sky((321, 83, 330, 105), 40)
    pink = (piece[..., 2] > PINK * piece[..., 0]) & (piece[..., :3] @ LUMA > np.dot(WOOD_LIGHT, LUMA))
    piece[pink, :3] = WOOD_LIGHT

    return piece


def hoist():
    on = sheet()
    rope = guy()
    for column, first, last in GUY:
        lay(on, rope[first:last], column, 48 + first)
    leaning, beam = off_sky((246, 49, 259, 105), 26), off_sky((249, 41, 327, 49), 26, whole=False)
    beam[3:, 1:, 3] = 255
    lay(on, off_sky((295, 49, 316, 70), 40, whole=False), *HOIST['brace'])
    lay(on, longer(leaning, HOIST['leg'][2]), *HOIST['leg'][:2])
    lay(on, stay(), *HOIST['back'])
    lay(on, beam, *HOIST['beam'])
    lay(on, post(), *HOIST['post'][:2])

    return on
