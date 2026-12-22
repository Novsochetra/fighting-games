"""The houses the fight runs over: the long house's lit front and the straw roof one walks on, and the
duck house in the gap."""
import numpy as np

from pd_zone_village_matter import (
    BOARD, CANE, FIRE, INK, STRAW, blank, boards, box, cane, glow_on, inked, lashing, lay, letters, thatch,
)
from pd_zone_village_plants import moss, vine
from pd_zone_village_rooms import doorway, hearth_room, window

LONG = 160
EAVE = 14


def slope(canvas, out, height):
    """Cuts a roof's two ends to a slant that runs `out` columns from the ridge to the eave."""
    for row in range(canvas.shape[0]):
        bite = round(out * max(0, 1 - row / height) ** 1.25)
        canvas[row, :bite] = 0
        canvas[row, canvas.shape[1] - bite:] = 0

    return canvas


def ridge(canvas, left, right, row, rng):
    """The bamboo that holds the ridge down: its light row is where the feet are, its ties hang over
    the straw."""
    cane(canvas, left, row, right, row + 3, 3, 13)
    for x in range(left + 7, right - 5, 19):
        shift = int(rng.integers(-2, 3))
        lashing(canvas, x + shift, row, 3, 3)
        length = int(rng.integers(3, 6))
        box(canvas, x + shift, row + 3, x + shift + 1, row + 3 + length, CANE[1])
        box(canvas, x + shift + 2, row + 3, x + shift + 3, row + 2 + length, CANE[0])


def combed(canvas, rng):
    """The eave's ends: here and there a stalk longer than the rest, and the roof's own shade behind."""
    foot = [np.nonzero(canvas[:, x, 3])[0].max(initial=-1) for x in range(canvas.shape[1])]
    for x, last in enumerate(foot):
        if last < 0:
            continue
        longer = int(rng.choice([0, 0, 0, 1, 2, 3]))
        for row in range(last + 1, min(last + 1 + longer, canvas.shape[0])):
            canvas[row, x] = (*STRAW[int(rng.integers(3, 7))], 255)
        if last + 1 + longer < canvas.shape[0]:
            canvas[last + 1 + longer, x] = (*(INK if longer else STRAW[0]), 255)
        if not longer and last + 2 < canvas.shape[0] and x % 4:
            canvas[last + 2, x] = (*INK, 255)


def straw_roof(width, seed, courses, out, bright=4.4):
    rng = np.random.default_rng(seed)
    straw = thatch(rng, width + out * 2, courses, bright)
    slope(straw, out, sum(courses))
    canvas = blank(straw.shape[1] + 2, straw.shape[0] + 3)
    lay(canvas, straw, 1, 1)
    combed(canvas, rng)
    for row in range(canvas.shape[0]):
        columns = np.nonzero(canvas[row, :, 3])[0]
        if len(columns) and row < canvas.shape[0] - 4:
            canvas[row, columns[0]] = (*STRAW[7 if row % 3 else 5], 255)
            canvas[row, columns[-1]] = (*STRAW[0], 255)

    return canvas, rng


# the ridge's tied ends stand this far over the row that is walked on
HORNS = 9


def patch(canvas, left, top, wide, tall, rng):
    """New straw let into a course of the old roof, a shade paler, its stalks lost among the old ones
    toward both ends."""
    fresh = thatch(rng, wide, (tall,), 5.2, 0.6, 3)
    for x in range(wide):
        if rng.random() < min(x + 1, wide - x) / 6:
            lay(canvas, fresh[:, x:x + 1], left + x, top)


def horns(canvas, x, foot):
    """The ridge pole's end between two bamboos crossed over it and tied, each of its own length."""
    for start, end, level in (((x - 5, foot + 6), (x + 6, foot - 8), 3), ((x + 5, foot + 7), (x - 5, foot - 6), 4)):
        steps = 24
        for i in range(steps + 1):
            column = round(start[0] + (end[0] - start[0]) * i / steps)
            row = round(start[1] + (end[1] - start[1]) * i / steps)
            for across, tone_ in enumerate((INK, CANE[level], CANE[level - 1], INK)):
                if across in (1, 2) or canvas[row, column + across, 3] == 0:
                    canvas[row, column + across] = (*tone_, 255)
    lashing(canvas, x - 1, foot - 1, 6, 4)


def long_roof():
    """The straw roof over the veranda, walked along its ridge, `HORNS` rows down in the picture. The
    gourds and the straws that hang loose are in `pd_zone_village_wind.py`, as they move."""
    canvas, rng = straw_roof(LONG, 21, (9, 9, 10), EAVE)
    middle = slice(EAVE + 1, EAVE + 1 + LONG)
    canvas[0, middle] = (*INK, 255)
    patch(canvas, 82, 9, 27, 9, np.random.default_rng(7))
    moss(canvas, rng, [(24, 10, 9), (31, 11, 5), (58, 20, 11), (118, 19, 8), (139, 9, 12)])
    vine(canvas, [(180, 26), (178, 23), (175, 19), (168, 17), (164, 12), (156, 9), (172, 26)], rng)
    ridge(canvas, EAVE - 1, EAVE + LONG + 3, 0, rng)
    raised = np.concatenate([blank(canvas.shape[1], HORNS), canvas])
    # the ridge pole sags a little where no post stands under it
    for left, right in ((52, 92), (126, 154)):
        raised[HORNS + 1:, left:right] = raised[HORNS:-1, left:right].copy()
        raised[HORNS, left:right] = 0
    for x in (EAVE + 3, EAVE + LONG - 5):
        horns(raised, x, HORNS)

    return raised


POST = 5
WALL = (148, 42)


def upright(canvas, left, top, bottom, wide=POST):
    """A round house post, light on its left."""
    levels = [7, 6, 5, 3, 1][:wide]
    for i, level in enumerate(levels):
        box(canvas, left + i, top, left + i + 1, bottom, BOARD[level])
    box(canvas, left - 1, top, left, bottom, INK)
    box(canvas, left + wide, top, left + wide + 1, bottom, INK)
    for row in range(top + 6, bottom - 3, 9):
        box(canvas, left + 1 + row % 3, row, left + 2 + row % 3, row + 3, BOARD[4])


CLOTH = {'a': (150, 40, 34), 'b': (198, 66, 50), 'c': (226, 190, 158), 'k': (62, 20, 26)}


def krama(width, height, folds=5):
    """A red check cloth hanging: checks of two threads, darker in its folds."""
    out = blank(width, height)
    for y in range(height):
        for x in range(width):
            across, down = x // 2 % 2, y // 2 % 2
            key = 'c' if across and down else 'a' if not across and not down else 'b'
            colour = np.array(CLOTH[key], float)
            colour *= (0.62, 0.84, 1, 0.94, 0.78)[x % folds]
            out[y, x] = (*colour.round().astype(np.uint8), 255)

    return out


def shutter(rng, height):
    leaf = boards(rng, 7, height, 4.6, 0, wide=(3, 4))
    leaf[0], leaf[-1] = (*BOARD[2], 255), (*BOARD[1], 255)
    leaf[2:4] = (*BOARD[6], 255)
    leaf[-4:-2] = (*BOARD[6], 255)

    return inked(np.pad(leaf, ((1, 1), (1, 1), (0, 0))))


def opening(canvas, inside, left, top):
    """An opening in the wall in its frame, its lintel in the shade and its sill lit."""
    height, width = inside.shape[:2]
    box(canvas, left - 3, top - 3, left + width + 3, top + height + 1, INK)
    box(canvas, left - 2, top - 2, left + width + 2, top, BOARD[5])
    box(canvas, left - 2, top - 2, left, top + height, BOARD[5])
    box(canvas, left + width, top, left + width + 2, top + height, BOARD[3])
    lay(canvas, inside, left, top)


def columns(canvas, left, right):
    there = np.zeros(canvas.shape[:2], bool)
    there[:, left:right] = True

    return there


CORN = ['..k..', '.kyk.', 'kyyyk', 'kyoyk', 'kyyok', 'kyoyk', '.kyk.', '..k..']
MAIZE = {'k': (52, 34, 30), 'y': (214, 168, 84), 'o': (176, 120, 58)}


def long_wall():
    """The long house's front, from its floor up into its own eave: the doorway, a shuttered
    window, the open room with the hearth. Its last row stands on the deck."""
    rng = np.random.default_rng(77)
    width, height = WALL
    canvas = boards(rng, width, height, 3.9, 15)
    opening(canvas, doorway(rng), 12, height - 34)
    opening(canvas, window(rng, 15, 14), 53, 15)
    for left in (43, 70):
        lay(canvas, shutter(rng, 14), left, 14)
    hearth = hearth_room(rng)
    opening(canvas, hearth, 88, height - 33)
    for i, left in enumerate((139, 135)):
        lay(canvas, letters(CORN, MAIZE), left - 1, 13 + i * 3)
    for left in (1, 36, 80, width - 6):
        upright(canvas, left, 0, height)
    box(canvas, 42, height - 2, 80, height, BOARD[1])
    box(canvas, 42, height - 3, 80, height - 2, BOARD[5])
    # the wall round the bay takes the fire's light, never the bay's own back wall, or the fight before it is lost
    room = columns(canvas, 88, 88 + hearth.shape[1])
    room[:height - 33] = False
    glow_on(canvas, (103, 34), 46, 0.45, only=~room)
    # the fire's rim on the two posts that stand beside its bay
    for left, inner in ((80, 84), (width - 6, width - 6)):
        glow_on(canvas, (104, 34), 60, 0.5, only=columns(canvas, left, left + POST))
        box(canvas, inner, 14, inner + 1, height - 2, FIRE[3])
        box(canvas, inner, 5, inner + 1, 14, FIRE[1])
    glow_on(canvas, (60, 22), 20, 0.25)
    canvas[:, 0], canvas[:, -1] = (*INK, 255), (*INK, 255)

    return canvas


FLAME = [
    ['.....r......', '....rm......', '...rmmr..r..', '..rmhmmrrr..', '.rmhhhmmmmr.', '.rmhwwhhmmr.', 'rmhwwwwhhmmr'],
    ['......r.....', '..r..rmr....', '..rr.rmmr...', '.rmmrmhmmr..', '.rmhmmhhmmr.', 'rmhhwhwhhmr.', 'rmhwwwwwhmmr'],
    ['............', '...r....r...', '..rmr..rmr..', '..rmmrrmmr..', '.rmhhmmhhmr.', '.rmhwhhwhmmr', 'rmhwwwwwwhmr'],
    ['....r.......', '....mr...r..', '..r.mmr.rr..', '..rrmhmrmr..', '.rmmhhhmmmr.', '.rmhwwhwhmr.', 'rmhhwwwwhhmr'],
]
FLAME_INKS = {'r': (214, 88, 38), 'm': (246, 148, 54), 'h': (255, 204, 104), 'w': (255, 242, 196)}


def hearth_fire(frame):
    """The fire under the kettle, twelve wide, its foot on the tray's lit edge."""
    return letters(FLAME[frame], FLAME_INKS)
