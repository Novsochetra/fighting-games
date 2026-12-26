"""The whole ground of the Rubble Field with what is left of the temple on it, out of the four finished screens:
the zone's one road picture (`dress/field-road.png`). The faces under its floors are bm_new_faces.py's; here the
great things are set behind them, each at the height of its own floor."""
import numpy as np

from bm_new_faces import STRETCHES, faces
from bm_new_field_things import sized, toned
from bm_new_front import as_finished, front, unblushed
from bm_new_grade import graded
from bm_new_join import taller
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
LEFT, WIDTH, HEIGHT = -4, 1268, 216

# (screen, painted columns, painted rows, this many pixels to the right of the screen's own column 0 in the zone
# and down): what stands over the floors
LIBRARY = ('library', (41, 271), (56, 149), 630, 3)
BALCONY = ('library', (256, 306), (150, 178), 620, 2)
PAVILION = ('end', (160, 340), (14, 133), 884, -13)
LONE_DOOR = ('wood', (195, 366), (20, 141), 10, -5)
FERN = ('wood', (13, 38), (160, 180), 2, 5)
# the pavilion's wall goes on down behind the stair and to the lower roof: the same courses once more
UNDER = [((178, 216), 16), ((262, 340), 8)]
# left of its wall and under this row
WALL, RUBBLE_FROM, OVER = 178, 104, 4
# the tree on the painted screen, and where its last root lies before the wall of the hall there, whose own
# picture is the library's: (column, the root's upper edge)
TREE_RIGHT, TREE_DOWN, FIRST = 364, 12, 54
# down to this row its trunk is the one that was painted with its branches and leaves; those grow a little higher
CROWN, HIGHER = 100, (14, 12)
ROOT = [(346, 124), (352, 126), (358, 130), (364, 136), (370, 142), (375, 150)]


class Field:
    def __init__(self):
        self.values = np.zeros((HEIGHT, WIDTH, 4), int)

    def lay(self, part, x, y):
        left, top = x - LEFT, max(0, -y)
        part = part[top : HEIGHT - y, max(0, -left) : WIDTH - left]
        left, y = max(0, left), max(0, y)
        spot = self.values[y : y + part.shape[0], left : left + part.shape[1]]
        solid = part[..., 3] > 0
        spot[solid] = part[solid]


def over_floors(screen):
    # what is painted there over the floors one walks on
    painted = front(screen)
    for _, _, _, name, (left, right), floor, *_ in STRETCHES:
        if name == screen:
            painted[floor:, left:right] = 0

    return painted


def lay_thing(field, thing, columns=None, lower=0):
    screen, own, (top, foot), right, down = thing
    left, end = columns or own
    part = front(screen)[top:foot, left:end]
    field.lay(part, left + right, top + down + lower)


def pavilion():
    # without the loose blocks that lie on the painted stair, and up to the very top of the screen
    screen, (left, right), (top, foot), *_ = PAVILION
    wall = front(screen)[top:foot, left:right]
    wall[RUBBLE_FROM - top :, : WALL - left] = 0

    return taller(wall, 2 * OVER, OVER)


# what the lone door stands on, on its own sheet from the sill down: (columns, rows), its middle, how much smaller
# it is there, and the courses that come once more down to the old floor
BASE, BASE_MIDDLE, BASE_SHARE, COURSES = ((78, 306), (163, 210)), 193, 0.8, [(24, 16), (54, 13)]
SILL, DOOR_AT = 136, 296
# plain stone of the same screen, (columns, rows)
STONE = ((92, 146), (150, 200))


def lay_base(field):
    columns, rows = BASE
    part = unblushed(keyed('door-k'))[slice(*rows), slice(*columns)]
    part = graded(part, toned(part, STONE, 'wood-a'))
    part = sized(part, *(round(size * BASE_SHARE) for size in part.shape[1::-1]))
    for course in COURSES:
        part = taller(part, *course)

    field.lay(part, DOOR_AT - round((BASE_MIDDLE - columns[0]) * BASE_SHARE), SILL)


def leafy_ends(crown):
    # its leaves end in leaves at the sheet's two edges too: the lower edge of the forest's roof, stood on end
    roof = keyed('wood-roof-1')[..., 3] > 0
    ends = np.array([np.flatnonzero(column)[-1] for column in roof.T])[: len(crown)] - 34
    for row, end in enumerate(ends):
        crown[row, : max(0, end)] = 0
        crown[row, crown.shape[1] - max(0, ends[-1 - row]) :] = 0

    return crown


def lay_tree(field):
    tree = over_floors('tree')
    tree[:, :FIRST] = 0
    tree[:, ROOT[-1][0] :] = 0
    tree[ROOT[-1][1] :, ROOT[-1][0] - 16 :] = 0
    for column in range(ROOT[0][0], ROOT[-1][0]):
        tree[: int(np.interp(column, *zip(*ROOT))), column] = 0

    tree[:CROWN] = 0
    field.lay(tree, TREE_RIGHT, TREE_DOWN)
    crown = leafy_ends(as_finished(unblushed(keyed('tree-crown')), picture('tree-a')))[:CROWN]
    field.lay(taller(crown, *HIGHER), TREE_RIGHT, TREE_DOWN - HIGHER[1])


def main():
    field = Field()
    lay_thing(field, LIBRARY)
    lay_base(field)
    lay_thing(field, LONE_DOOR)
    lay_thing(field, FERN)
    for columns, lower in UNDER:
        lay_thing(field, PAVILION, columns, lower)

    field.lay(pavilion(), PAVILION[1][0] + PAVILION[3], PAVILION[2][0] + PAVILION[4] - OVER)
    lay_tree(field)
    for part, x, y in faces():
        field.lay(part, x, y)

    lay_thing(field, BALCONY)

    saved(field.values, f'{GAME}/dress/field-road.png')


if __name__ == '__main__':
    main()
