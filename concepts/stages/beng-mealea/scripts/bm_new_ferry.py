"""The raiders' camp and their ferry, out of ChatGPT's sheet `camp-e`: the cooking fire, the lamp in the bay, what
they hide behind, the gong and the raft; and the great tree behind the stage, off `tree-f`."""
import numpy as np

from bm_new_grade import cooled, graded, like_screen
from bm_new_join import joined
from bm_new_sheet import keyed, pieces, saved, smaller

GAME = 'apps/web/games/steel-and-dust-2/assets'
PLACE = f'{GAME}/backdrops/beng-mealea'
LIGHT = np.array([0.86, 0.9, 0.92])
# rows of the fire's three poles over its pot, that it is no higher than the beams beside it
SHORTER = [9, 12, 15, 18, 21, 24]
LAMP_ROWS = 27
BUNDLE_STEP = 10
# the tree as far down as the water before it
TREE_COLUMNS, TREE_FOOT = (40, 340), 204

# on the raft as it is painted: its deck's row, and what stands on it, [columns]
DECK = 57
STONES, POST, BOARDS = (10, 60), (70, 118), (106, 156)
RAFT, TOP = (148, 83), 57


def fires(parts):
    # one tripod with one pot, and only the flames under it change
    first = parts[0].copy()
    frames = [first]
    for part in parts[1:]:
        frame = first.copy()
        frame[44:, 10:43] = part[44:, 10:43]
        frames.append(frame)

    return [np.delete(frame, SHORTER, axis=0) for frame in frames]


def bundle(part):
    small = smaller(part, 0.72)
    rows, columns = small.shape[:2]
    both = np.zeros((rows, columns + 2 * BUNDLE_STEP, 4), int)
    for left in (2 * BUNDLE_STEP, 0):
        spot = both[:, left : left + columns]
        spot[small[..., 3] > 0] = small[small[..., 3] > 0]

    return both


def laid(sheet, part, left, top):
    rows, columns = part.shape[:2]
    spot = sheet[top : top + rows, left : left + columns]
    solid = part[..., 3] > 0
    spot[solid] = part[solid]


def raft(part):
    # its canes and boards shorter, and each load where the game has it
    width, height = RAFT
    sheet = np.zeros((height, width, 4), int)
    hull = np.delete(part[DECK:], [10, 13, 22, 25, 28, 31, 32], axis=0)
    laid(sheet, joined(hull, hull, width), 0, TOP)
    stones = np.delete(part[DECK - 29 : DECK, slice(*STONES)], [15, 18, 21, 24, 26], axis=0)
    laid(sheet, joined(stones, stones, 43, 10), 4, TOP - 24)
    boards = part[DECK - 17 : DECK, slice(*BOARDS)]
    laid(sheet, joined(boards, boards, 36, 10), 95, TOP - 17)
    laid(sheet, part[DECK - TOP : DECK, slice(*POST)], 49, 0)

    return sheet


def main():
    parts = [part for _, _, part in pieces('camp-e')]
    gong, _, *burning, _, ferry, canes, lintel, lamp, _ = parts
    lit = lambda part: graded(part, lambda values: values * LIGHT)
    for index, frame in enumerate(fires(burning)):
        saved(lit(frame), f'{PLACE}/dress/moat-hearth-{index}.png')

    stone = like_screen(lintel[4:28, 4:52], (316, 360), (153, 171), 'camp-a')
    saved(graded(lintel, stone), f'{PLACE}/dress/moat-hide-lintel.png')
    saved(lit(bundle(canes)), f'{PLACE}/dress/moat-hide-bamboo.png')
    saved(cooled(lamp)[-LAMP_ROWS:], f'{PLACE}/dress/moat-lamp-bay.png')
    saved(lit(gong), f'{PLACE}/dress/moat-gong-stand.png')
    saved(lit(raft(ferry)), f'{GAME}/sprites/boats/bm-raft.png')

    tree = keyed('tree-f')[:TREE_FOOT, slice(*TREE_COLUMNS)]
    saved(lit(tree), f'{PLACE}/moat-fig.png')


if __name__ == '__main__':
    main()
