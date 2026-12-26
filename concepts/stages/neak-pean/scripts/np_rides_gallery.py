"""The old laterite wall half way down the hoist's shaft, `wall()`: a broken relief, and the two lamp-lit
galleries the raiders wait in. Put together from ChatGPT's paintings: the pools' brick (`rework/o-wall-b`),
the `relief`, the vault of `rework/o-pit`, an arch of `rework/d-arches` and ledges of `rework/d-kit`.
Once `rework/o-shaft-c` is painted, which is this wall in one picture, it only has to be cut in here."""
import numpy as np

from np_art import MISSION, grown, painting, pieces
from np_rides_edges import blurred
from np_rides_paint import GREY, REWORK, cheapest_way, deplumed, whole

WIDE, TALL = 660, 256
# the galleries' floor in this wall, and the middle of each (neak-pean-hoist.js, `lurk`)
FLOOR, LEFT_GALLERY, RIGHT_GALLERY = 150, 244, 420
# how each painting is laid: the vault at 7.6 px to a game px, the arches and the kit at their own 4
VAULT_WIDE, ARCHES_WIDE, KIT_WIDE = 202, 384, 384
RELIEF_WIDE, RELIEF_AT = 230, (66, 26)
# the carved panel in the relief's picture without its frame of laterite, and the columns it breaks off in
PANEL, BROKEN, BREAKS = (16, 26, 190, 94), 138, (34, 48, 30, 44, 26, 14, 24, 8)
# the kit's hanging course, and the lengths of it that make a ledge: (first column, last)
COURSE_ROWS, LEDGES = (152, 184), ((124, 198), (198, 287))
# the arches' and the ledges' laterite is a little rose
EARTHEN = np.array((1.0, 1.0, 0.82))
# and the relief has lain in the ground
WORN = np.array((0.74, 0.74, 0.74))
# where a brick is missing: darker than this, by so much of the pixels round it, and how much of its back
# is let be seen
HOLLOW, ALL_DARK, SHOWN = 46, 0.8, 1.7
# the light on the water in the arch, which would be a loose dash here: its rows and columns, and what is left of it
GLEAM, GONE = (slice(54, 60), slice(28, 58)), 0.3
# the candles of the left gallery stand on a shelf as thin as a brick in its painting and ran out over it: the stone
# ledge of the right one, as (rows, columns) of this wall, goes under them, and where
LEDGE_UNDER_LAMP, LEDGE_AT = (slice(132, 137), slice(430, 449)), (131, 234)
# two flames light its edge, and the wall under it lies in its shadow, row by row
LIT_BY_TWO, SHADED = 1.3, (0.42, 0.6, 0.8)


def laid(sheet, stone, left, top):
    stone = stone if isinstance(stone, np.ndarray) else np.asarray(stone)
    solid = stone[..., 3] > 0
    sheet[top:top + stone.shape[0], left:left + stone.shape[1]][solid] = stone[solid][:, :3]


def panel():
    """The carved stones of the relief, broken off along their own edges at the right."""
    picture = painting(str(MISSION / 'chatgpt/relief.png'), width=RELIEF_WIDE)
    stone = np.asarray(picture.crop(PANEL)).copy()
    end = stone[:, BROKEN:]
    wanted = np.repeat(np.array(BREAKS), -(-len(end) // len(BREAKS)))[:len(end)]
    away = np.abs(np.arange(end.shape[1])[None] - wanted[:, None])
    cost = 1 + np.clip(end[..., :3] @ GREY - 40, 0, 90) * 0.2 + away * 0.6
    end[~cheapest_way(cost.T).T] = 0

    return stone


def gallery(sheet, arch, middle, ledge):
    """An arch with its floor on `FLOOR`, and the ledge the raiders step out on under it."""
    laid(sheet, arch, middle - arch.shape[1] // 2, FLOOR - arch.shape[0] + 5)
    kit = painting(str(REWORK / 'd-kit.png'), width=KIT_WIDE)
    course = np.asarray(kit.crop((ledge[0], COURSE_ROWS[0], ledge[1], COURSE_ROWS[1])))
    laid(sheet, deplumed(course, EARTHEN), middle - course.shape[1] // 2, FLOOR)


def ledged(sheet):
    """The left gallery's candles on a ledge like the right one's."""
    stone, (top, left) = sheet[LEDGE_UNDER_LAMP].copy(), LEDGE_AT
    foot, right = top + stone.shape[0], left + stone.shape[1]
    sheet[top:foot, left:right] = stone * LIT_BY_TWO
    sheet[foot:foot + len(SHADED), left + 1:right - 1] *= np.array(SHADED)[:, None, None]


def hollowed(sheet):
    """No missing brick is a black slot in the shaft's dark: the back of each is seen."""
    dark = sheet @ GREY < HOLLOW
    deep = blurred(dark * 1.0, 2) > ALL_DARK
    sheet[grown(deep, 2) & dark] *= SHOWN


def wall():
    brick = whole('o-wall-b', 384, 28).astype(float)
    sheet = np.concatenate([brick, brick], 1)[:TALL, :WIDE].copy()
    hollowed(sheet)
    laid(sheet, deplumed(panel(), WORN), *RELIEF_AT)
    vault = pieces(painting(str(REWORK / 'o-pit.png'), width=VAULT_WIDE))[1]
    arch = pieces(painting(str(REWORK / 'd-arches.png'), width=ARCHES_WIDE))[0]
    gallery(sheet, deplumed(np.asarray(vault), EARTHEN), LEFT_GALLERY, LEDGES[0])
    right = deplumed(np.asarray(arch), EARTHEN)
    gleam = right[GLEAM][..., :3] @ GREY > 40
    right[GLEAM][gleam, :3] *= GONE
    gallery(sheet, right, RIGHT_GALLERY, LEDGES[1])
    ledged(sheet)

    return sheet
