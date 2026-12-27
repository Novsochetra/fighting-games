"""What the raiders have set up on the gate's walk: their hide in its frame, the shadow of the man behind it, and the
barricade, all out of `gate-things`."""
import numpy as np
from PIL import Image

from pk_sheet import OUT, onto, palette_of, picture_of
from pk_wall_painted_cut import GATE_THINGS, PAINTINGS, keyed, lay_on, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import picked
from pk_wall_painted_pieces import tidied, trimmed
from pk_wall_painted_save import written
from pk_wall_painted_sheets import ROPE, WOOD
from pk_wall_painted_tones import toned

WOOD_LIGHTS, ROPE_LIGHTS = (44, 66, 92, 124, 164), (62, 104, 150)

# the hide's box, as large as its shadow's pictures. The skin hangs in these rows and columns of it, but for its laces
HIDE, SKIN, SKIN_COLOURS = (118, 8, 179, 61), (slice(10, 50), slice(8, 53)), 12
LACES = [(slice(10, 12), slice(24, 25)), (slice(10, 12), slice(36, 37)), (slice(19, 21), slice(50, 53)),
         (slice(27, 30), slice(50, 53)), (slice(38, 40), slice(50, 53)), (slice(46, 50), slice(50, 53)),
         (slice(20, 22), slice(8, 10)), (slice(31, 33), slice(8, 11))]
# how many columns each length of it goes to the left, from the top down: at rest, as it breathes, and in a gust
HANGS = {'': (0, 0, 0, 0, 0), '-1': (0, 0, 0, 1, 1), '-2': (0, 1, 1, 1, 0), '-3': (0, 1, 2, 2, 1), '-4': (0, 0, 1, 2, 2)}
LENGTH = 8
# his outline is that of the old pictures
OLD = PAINTINGS.parents[1] / 'build' / 'rework' / 'old' / 'ends-right'
# the two darkest of the skin's own tones, for whoever stands behind it
SHADOW = ((50, 30, 24), (62, 36, 28))

# the barricade: poles, their rope between these rows, boards and the heap they end as
CROSSES, ROPE_ROWS = ((192, 9, 220, 52), (234, 9, 262, 52)), (17, 25)
# its poles are four rows shorter than painted, so that they end well under the window of the tower behind them
SHORTER = (5, 8, 11, 14)
BOARDS = ((9, 100, 58, 106), (71, 100, 119, 106), (132, 100, 182, 106))
HEAP = (195, 101, 258, 116)
# a stone of the wall itself leans on it at its left, as those of the sheet are as smooth as card. Its right side is free: the
# step up to the roof is behind it
STONE = 45
WIDE, HIGH = 72, 46
# the three states of it, the hindmost first: (what, which, column, row of its foot)
STATES = [
    [('stone', 0, 1, 46), ('board', 0, 11, 22), ('board', 2, 10, 39), ('cross', 0, 6, 46),
     ('cross', 1, 38, 46), ('board', 1, 12, 31)],
    [('stone', 0, 1, 46), ('cross', 0, 6, 46), ('board', 2, 20, 33), ('heap', 0, 9, 46)],
    [('heap', 0, 5, 46), ('board', 1, 18, 38)],
]


def wood(box):
    return toned(tidied(keyed(GATE_THINGS, box)), WOOD, WOOD_LIGHTS, 0)


def cross(box):
    out = wood(box)
    rope = slice(*ROPE_ROWS)
    out[rope] = toned(keyed(GATE_THINGS, box)[rope], ROPE, ROPE_LIGHTS, 0)

    return np.delete(out, SHORTER, 0)


def hide():
    """The skin, and the frame it is laced to."""
    whole = keyed(GATE_THINGS, HIDE)
    skin = np.zeros_like(whole)
    skin[SKIN] = whole[SKIN]
    for lace in LACES:
        skin[lace] = 0
    frame = whole.copy()
    frame[solid(skin)] = 0

    return onto(skin, palette_of([skin], SKIN_COLOURS)), toned(frame, WOOD, WOOD_LIGHTS, 0)


def hanging(skin, frame, columns):
    on = np.zeros_like(skin)
    for i, by in enumerate(columns):
        rows = slice(SKIN[0].start + i * LENGTH, SKIN[0].start + (i + 1) * LENGTH)
        on[rows] = np.roll(skin[rows], -by, 1)
    on[solid(frame)] = frame[solid(frame)]

    return on


def shadow(old, skin):
    """His outline as it was, on the skin alone."""
    light = old[..., :3].sum(-1)
    on = solid(old) & solid(skin)
    out = np.zeros_like(old)
    out[on] = [(*SHADOW[int(more)], 255) for more in light[on] > np.median(light[on])]

    return out


def piece_of(what, which):
    if what == 'stone':
        return edged(picked(STONE))
    if what == 'cross':
        return cross(CROSSES[which])

    return wood(HEAP if what == 'heap' else BOARDS[which])


def barricade():
    states = []
    for parts in STATES:
        on = np.zeros((HIGH, WIDE, 4))
        for what, which, column, foot in parts:
            piece = trimmed(piece_of(what, which))
            lay_on(on, piece, column, foot - len(piece))
        states.append(on)

    return np.concatenate(states, 1)


def saves():
    """The hide, the shadow on it and the barricade, into the game."""
    skin, frame = hide()
    for name, columns in HANGS.items():
        written(picture_of(hanging(skin, frame, columns)), OUT / 'wall' / f'hide-windbreak{name}.png')
    for i in range(3):
        old = np.array(Image.open(OLD / f'tell-shadow-{i}.png').convert('RGBA'), float)
        written(picture_of(shadow(old, skin)), OUT / 'wall' / f'tell-shadow-{i}.png')
    written(picture_of(barricade()), OUT.parents[1] / 'sprites' / 'lake' / 'pk-barricade.png')
