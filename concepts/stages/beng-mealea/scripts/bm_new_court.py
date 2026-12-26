"""The court of the Fallen Sanctuary, out of ChatGPT's finished screen `court-b`: the zone's one picture
(`dress/heap-road.png`), its two broken porches (each a lintel one stands on and the pillar her hair winds round) and
no gate, which is a door of its own (bm_new_court_gate.py). Every floor lies on the very row it has in the game."""
import numpy as np
from PIL import Image
from scipy import ndimage

from bm_new_faces import as_deep, as_wide
from bm_new_roofs import in_levels
from bm_new_sheet import keyed, picture, saved, trimmed

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
LEFT, RIGHT, HEIGHT = -240, 448, 216
WIDE = 384
RIM, STEP, FLOOR = 152, 168, 184
PALE = 400
# the rows of the screen on which the tree, the porches and the ground before the gate stand
TREE_FOOT, GATE_FOOT = 158, 157
# the great tree over the hoist's shaft: columns, and how far down it hangs beside the porch
TREE, CROWN, CROWN_ENDS = (0, 100), (100, 172), 60
SHAFT, SHAFT_WIDE = (0, 97), 104
# the rope of the box of stones, which goes down the shaft from its rim: `WEIGHT` in beng-mealea-hoist.js
ROPE_AT = 78
# the ground's end before the gate, whose blocks make the two steps of the court as well
SHOULDER, STEP_WIDE = (284, 384), 16
ALTAR = (176, 214), (156, 184)

# the left porch is painted wider than its lintel is walked on: (painted columns, from), each half's end and middle
LINTEL_LEFT, LINTEL_LEFT_AT = [(100, 102), (106, 132), (140, 166), (170, 172)], 107
LINTEL_LEFT_ROWS, LINTEL_LEFT_TOP, LINTEL_THICK = (123, 143), 128, 9
GABLE, GABLE_ROWS, GABLE_AT = (114, 160), (88, 123), 112
LEGS, LEG_ROWS, LEG_MIDDLES = [(105, 125), (149, 170)], (131, 184), (118, 154)
# the right one's lintel ends on a corner pier
LINTEL_RIGHT, LINTEL_RIGHT_AT = [(208, 236), (239, 259)], 216
LINTEL_RIGHT_ROWS, LINTEL_RIGHT_TOP = (135, 154), 144
# what hangs under each: the creepers' columns, from the row its underside ends on
CREEPERS = [((123, 132), [(125, 129), (146, 151)]), ((135, 146), [(212, 216), (242, 246)])]
STUMP, STUMP_ROWS, STUMP_MIDDLE = (216, 235), (146, 184), 226
PIER, PIER_ROWS, PIER_TOP, PIER_MIDDLE = (253, 284), (117, 184), 120, 255
# what of the lintel lies in the boxes of the two that carry it: (columns, rows)
IN_THE_WAY = [((253, 259), (117, 148))]


def opened(path):
    return np.asarray(Image.open(path).convert('RGBA')).astype(int)


def court(known={}):
    # what stands in front, in the very pixels of the finished screen: its cut lies on it to the pixel
    if not known:
        whole, solid = picture('court-b'), keyed('court-b-front')[..., 3] > 0
        # but for some of the moonlight on its edges, which the cut left out
        solid |= (whole.sum(axis=2) > PALE) & ndimage.binary_dilation(solid, np.ones((3, 3)))
        known['front'] = np.where(solid[..., None], np.dstack([whole, np.full(solid.shape, 255)]), 0)

    return known['front'].copy()


def cut(columns, rows):
    return court()[slice(*rows), slice(*columns)]


def lone(columns, rows, without=()):
    """A piece with nothing beside it that only touches its box."""
    whole = court()
    for own, levels in without:
        whole[slice(*levels), slice(*own)] = 0

    part = whole[slice(*rows), slice(*columns)]
    names, count = ndimage.label(part[..., 3] > 0, np.ones((3, 3)))
    sizes = ndimage.sum(part[..., 3] > 0, names, range(1, count + 1))
    part[names != 1 + int(np.argmax(sizes))] = 0

    return part


class Road:
    def __init__(self):
        self.values = np.zeros((HEIGHT, RIGHT - LEFT, 4), int)

    def lay(self, part, x, y):
        spot = self.values[y : y + part.shape[0], x - LEFT : x - LEFT + part.shape[1]]
        solid = part[: spot.shape[0], : spot.shape[1], 3] > 0
        spot[solid] = part[: spot.shape[0], : spot.shape[1]][solid]


def tree(road):
    over = TREE_FOOT - RIM
    road.lay(cut(TREE, (over, TREE_FOOT)), TREE[0], 0)
    road.lay(cut(CROWN, (over, CROWN_ENDS + over)), CROWN[0], 0)


def ground(road):
    shaft = as_wide(cut(SHAFT, (0, HEIGHT)), SHAFT_WIDE)
    road.lay(in_levels(shaft, [(TREE_FOOT, RIM), (HEIGHT, HEIGHT)]), 0, RIM)
    road.lay(cut((SHAFT_WIDE, WIDE), (FLOOR, HEIGHT)), SHAFT_WIDE, FLOOR)

    start = SHOULDER[0]
    step = as_deep(cut((start, start + STEP_WIDE), (GATE_FOOT, FLOOR)), FLOOR - STEP)
    road.lay(step[:, ::-1], SHAFT_WIDE, STEP)
    road.lay(step, 264, STEP)
    shoulder = as_wide(cut(SHOULDER, (0, HEIGHT)), WIDE - 280)
    road.lay(in_levels(shoulder, [(GATE_FOOT, RIM), (FLOOR, FLOOR)]), 280, RIM)


def standing(columns, rows, tall, without=()):
    """A pillar as tall as the porch it carries is over the floor."""
    part = lone(columns, rows, without)

    return in_levels(part, [(0, 0), (part.shape[0], tall)])


def lintel(columns, rows, creepers):
    whole = court()
    (_, under), hanging = creepers
    left = [column for own in hanging for column in range(*own)]
    whole[under : rows[1], [x for x in range(WIDE) if x not in left]] = 0

    return np.concatenate([whole[slice(*rows), slice(*own)] for own in columns], axis=1)


def porches(road):
    road.lay(lone(GABLE, GABLE_ROWS), GABLE_AT, LINTEL_LEFT_TOP - (GABLE_ROWS[1] - GABLE_ROWS[0]))
    under = LINTEL_LEFT_TOP + LINTEL_THICK - 1
    right_leg = standing(LEGS[1], LEG_ROWS, FLOOR - under)
    road.lay(right_leg, LEG_MIDDLES[1] - right_leg.shape[1] // 2, under)
    under = LINTEL_RIGHT_TOP + STUMP_ROWS[0] - LINTEL_RIGHT_ROWS[0]
    stump = standing(STUMP, STUMP_ROWS, FLOOR - under, IN_THE_WAY)
    road.lay(stump, STUMP_MIDDLE - stump.shape[1] // 2, under)
    road.lay(cut(*ALTAR), ALTAR[0][0], ALTAR[1][0])


def turned_ends(road):
    # what one sees of the court past its ends, while the hoist comes up: its own stones, turned round
    begins, ends = -LEFT, WIDE - LEFT
    road.values[:, :begins] = road.values[:, begins : 2 * begins][:, ::-1]
    beyond = RIGHT - WIDE
    road.values[:, ends:] = road.values[:, ends - beyond : ends][:, ::-1]


def pillars():
    leg = standing(LEGS[0], LEG_ROWS, FLOOR - LINTEL_LEFT_TOP - LINTEL_THICK + 1)
    pier = standing(PIER, PIER_ROWS, FLOOR - PIER_TOP, IN_THE_WAY)

    return [(leg, LEG_MIDDLES[0]), (pier, PIER_MIDDLE)]


def lintels():
    return [(lintel(LINTEL_LEFT, LINTEL_LEFT_ROWS, CREEPERS[0]), LINTEL_LEFT_AT, LINTEL_LEFT_TOP),
            (lintel(LINTEL_RIGHT, LINTEL_RIGHT_ROWS, CREEPERS[1]), LINTEL_RIGHT_AT, LINTEL_RIGHT_TOP)]


def rope(road):
    strand = opened(f'{GAME}/ride/hoist-rope.png')
    for y in range(RIM, HEIGHT, strand.shape[0]):
        road.lay(strand, ROPE_AT, y)


def road():
    whole = Road()
    tree(whole)
    ground(whole)
    rope(whole)
    porches(whole)

    return whole


def main():
    whole = road()
    turned_ends(whole)
    saved(whole.values, f'{GAME}/dress/heap-road.png')
    for index, (part, _) in enumerate(pillars()):
        saved(trimmed(part), f'{GAME}/dress/heap-pillar-{index}.png')

    for side, (part, _, _) in zip(('left', 'right'), lintels()):
        saved(part, f'{GAME}/decks/heap-lintel-{side}.png')


if __name__ == '__main__':
    main()
