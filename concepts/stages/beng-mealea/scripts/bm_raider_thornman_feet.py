"""The Thorn Bearer's sandalled feet, drawn by hand, a brown strap over the instep of each: flat on the floor, its
heel off it, and carried through the air. The far one is in his shade."""
import numpy as np
from PIL import Image

from bm_raider_inks import CLEAR
from bm_raider_layers import stacked, swapped
from bm_raider_thornman_cloth import STAGE

KEY = dict(l='skin_light', o='skin', c='cream_shade', n='brown', k='line', b='breech')
SHADED = dict(skin_light='skin', skin='cream_shade')

# told from the ankle: how far the drawing's left top pixel stands from it
FEET = dict(
    flat=((-3, 0), '''
.olllo......
.olnnlo.....
.ollllnll...
oolnllnllll.
ooonnoollloo
bbbbbbbbbbbb
'''),
    push=((-3, 0), '''
..olllo.....
.oolnnlo....
noollllnl...
nnoolnlnlll.
.nnoonnoollo
...bbbbbbbbb
'''),
    hang=((-4, 2), '''
...ollo.
..oolllo
.nolnnlo
nnollnno
nnooollo
.nnoolo.
.nnnoll.
..nnolo.
...nnoo.
'''),
    swing=((-3, 1), '''
.olllo......
.olnnlo...o.
noollnlollll
nnoonnlllloo
.nnooooooonn
...bbbbbbb..
'''),
)


def swung(small, degrees, big=16):
    """A small drawing turned to the left, each pixel the ink that most of it has."""
    side = 2 * max(small.shape) + 1
    square = np.full((side, side), CLEAR)
    top, left = ((side - size) // 2 for size in small.shape)
    square[top : top + small.shape[0], left : left + small.shape[1]] = small
    large = Image.fromarray(np.kron(square + 1, np.ones((big, big), int)).astype(np.uint8)).rotate(degrees, Image.NEAREST)
    cells = np.asarray(large).reshape(side, big, side, big).swapaxes(1, 2).reshape(side, side, -1)

    return np.array([[np.bincount(cell).argmax() - 1 for cell in row] for row in cells])


def foot(kind, ankle, near):
    (left, top), rows = FEET[kind]
    layer = STAGE.painted(rows, round(ankle[0]) + left, round(ankle[1]) + top, KEY)

    return layer if near else swapped(layer, STAGE.inks, SHADED)


def kicked(ankle, degrees, near):
    """A flat foot in the air, turned with its leg round its ankle."""
    small = swung(STAGE.drawing(FEET['flat'][1], KEY), degrees)
    turn, middle = np.radians(degrees), small.shape[0] // 2
    # the ankle lies three pixels left of the drawing's middle and two over it
    along, up = 3 * np.cos(turn) + 2 * np.sin(turn), 3 * np.sin(turn) - 2 * np.cos(turn)
    layer = STAGE.placed(small, round(ankle[0] + along) - middle, round(ankle[1] + up) + middle)

    return layer if near else swapped(layer, STAGE.inks, SHADED)


def shod(layer, near, far):
    """A painted pose on drawn feet, told by where its ankles stand: the painter's far one shrinks to specks of the
    krama's red."""
    for ankle in (near, far):
        bare = STAGE.cut(layer, STAGE.box(ankle - 6, 6, ankle + 14, 8), ('skin_light', 'skin', 'red', 'red_shade')) != CLEAR
        layer = STAGE.without(layer, STAGE.box(ankle - 6, -4, ankle + 14, 5), bare)

    return stacked(foot('flat', (far, 5), False), foot('flat', (near, 5), True), layer)
