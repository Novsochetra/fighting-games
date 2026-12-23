"""The fall at the end of the Gallery Roofs: the ridge breaks, and he drops through the gallery under it
and a hall nobody has seen since it was buried, out of the gold and down to the next gallery's day.

`section` is all of it, painted once; the game shows it in three cuts, the hole in the road he leaves, the
way from there down and its foot (src/data/backdrops/beng-mealea-fall.js)."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, onto, palette_of, pieces, snapped
from bm_scene_fall_drain import drain
from bm_scene_fall_floors import ceiling, laid_wall, over_the_joint, over_the_vault, paving, ragged_foot, under_the_camp
from bm_scene_fall_hall import PALE, colonnade, lit_window, standing, tones
from bm_scene_fall_light import FLOOR, GALLERY, HALL, LEFT, NEXT, RIDGE, SCREEN, TOP, WIDE, box, grid, lit, strength
from bm_scene_fall_lotus import set_lotus
from bm_scene_fall_roots import roots
from bm_scene_fall_stones import DEEP, GALLERY_ENDS, HALL_ENDS, SHADY, SLATE, broken_ends
from bm_scene_fall_water import soaked
from bm_scene_roofs_courses import COLD, SUNLIT, doors
from bm_scene_roofs_sea import beside, middle
from bm_scene_roofs_tones import CHATGPT
from bm_scene_roofs_last import TOP as BAY_TOP, bay
from bm_scene_roofs_weak import ridge

GREY = np.array([0.3, 0.59, 0.11])
# where the layers behind the roofs lie as the ridge breaks: the column of each under his feet
BEHIND = ((middle, 720), (beside, 943))
# the far side of the ridge, broken too, right through the steps of the gate: [from his column, the row its
# stones end on]
FAR_RIM = ((-64, 155), (-55, 158), (-46, 162), (-37, 159), (-29, 163), (-16, 160), (-9, 162), (3, 158), (14, 163), (22, 160), (34, 162), (43, 157), (54, 154))


def section():
    x, y = grid()
    light = strength()
    dark = tones()
    behind_floors(dark)
    rgb = lit(dark, light, y).astype(float)
    own = (y >= SCREEN) & (y < NEXT)
    own[box(-52, RIDGE, 52, 168)] = True
    own[box(-64, 168, 64, GALLERY)] = True
    own[box(-46, GALLERY, 50, SCREEN)] = True
    open_ridge(rgb)
    set_lotus(rgb, light)
    furnish(rgb, light)
    masses(rgb, own)
    ragged_foot(rgb, own)
    roots(rgb, own, light)
    ridge_ends(rgb, own)

    return rgb, own


def behind_floors(dark):
    """What is seen between the ends of each broken floor: the coursed wall behind it, deep in the shade,
    and paler down where the next gallery's day comes up."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-bm-pass.png').convert('RGB')).astype(float) @ GREY
    y = grid()[1]
    for top, bottom, base, more in ((RIDGE, HALL + 6, 1.1, 0.5), (FLOOR + 2, TOP + dark.shape[0], 1.9, 3.4)):
        area = box(LEFT, top, LEFT + WIDE, bottom)
        stones = np.tile(fill, (2, 1))[top % 200:top % 200 + bottom - top, 40:40 + WIDE]
        down = np.clip((y[area] - top) / 70, 0, 1)
        dark[area] = base + (stones - stones.mean()) / 34 * (1 - down * 0.75) + down * more

    # the gallery he has looked down into, its columns from the one this picture has under his feet
    seen = np.asarray(bay(whole=False))[160 - BAY_TOP:GALLERY - BAY_TOP, 64:192, :3].astype(float) @ GREY
    dark[box(-64, 160, 64, GALLERY)] = np.interp(seen, (28, 62, 80, 100, 122, 152, 188, 225), range(8))


def open_ridge(rgb):
    """Through the broken ridge the evening trees go on behind it, down to the far side's own torn edge."""
    for make, column in BEHIND:
        layer = np.asarray(make())
        part = layer[RIDGE:172, column - 64:column + 64]
        area = rgb[box(-64, RIDGE, 64, 172)]
        over = (part[..., 3] > 0) & (np.arange(RIDGE, 172)[:, None] < far_rim()[None])
        area[over] = part[over][:, :3]
        edge = np.arange(RIDGE, 172)[:, None] - far_rim()[None]
        for row, tone in ((0, 3), (1, 2), (2, 1)):
            area[edge == row] = SUNLIT[tone]


def far_rim():
    steps = np.zeros(128, int)
    for start, row in FAR_RIM:
        steps[max(0, start + 64):] = row

    return steps


def furnish(rgb, light):
    fallen = pieces(snapped(CHATGPT / 'heap-props.png'))
    standing(rgb, fallen[0][1], -104, FLOOR, light, DEEP, 7)
    for name, middle in (('heap-stones-1', -152), ('hide-lintel', -196), ('heap-drums', -66), ('pass-pedestal', 84), ('heap-stones-2', 64)):
        thing = Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')
        standing(rgb, thing.crop((0, 0, thing.width, thing.height - 2)), middle, FLOOR, light, DEEP, 7)

    doors(rgb, (146 - LEFT, 328 - TOP, 196 - LEFT, FLOOR - 10 - TOP), COLD[3:6])
    lit_window(rgb, (230, 300), (52, 62), PALE)
    row = colonnade()
    pixels = np.asarray(row)
    area = rgb[box(116, FLOOR - row.height, LEFT + WIDE, FLOOR)]
    there = pixels[:, :area.shape[1], 3] > 0
    area[there] = pixels[:, :area.shape[1], :3][there]


def masses(rgb, own):
    inner = rgb.copy()
    laid_wall(rgb, 'roof', (GALLERY, HALL), GALLERY)
    laid_wall(rgb, 'pass', (FLOOR, NEXT), 256 - (NEXT - FLOOR), SLATE)
    for top, bottom, left, right in ((GALLERY, HALL, -44, 48), (FLOOR, NEXT, -46, 53)):
        rgb[box(left, top, right, bottom)] = inner[box(left, top, right, bottom)]

    under_the_camp(rgb)
    ceiling(rgb, own, -52, 58)
    paving(rgb, (LEFT, -52), FLOOR - 2, DEEP, 4.4, 5)
    paving(rgb, (58, LEFT + WIDE), FLOOR - 2, DEEP, 4.6, 6)
    over_the_vault(rgb, own)
    over_the_joint(rgb, own, -52, 60)
    broken_ends(rgb, own, GALLERY_ENDS, 4, (SHADY,))
    broken_ends(rgb, own, HALL_ENDS, 7, (SLATE,))
    drain(rgb, own)
    soaked(rgb, own)


def ridge_ends(rgb, own):
    """The capping stones that stay, from the picture of the ridge that breaks (bm_scene_roofs_weak.py)."""
    ends = np.asarray(ridge()[3])
    for part, left in ((ends[:, :24], -62), (ends[:, 56:], 38)):
        spot = box(left, RIDGE, left + part.shape[1], RIDGE + part.shape[0])
        there = part[..., 3] == 255
        rgb[spot][there] = part[there][:, :3]
        own[spot] |= there


@lru_cache
def cuts():
    """The hole in the road, its walk line on its row 10; all from under the roofs' own screen down to the
    next gallery's; and what of it hangs down over that gallery's top."""
    rgb, own = section()
    whole = Image.fromarray(np.dstack([rgb, np.where(own, 255, 0)]).round().astype(np.uint8))
    whole = onto(whole, palette_of([whole], 96))
    hole = whole.crop((-64 - LEFT, RIDGE - 10 - TOP, 64 - LEFT, SCREEN - TOP))

    return hole, whole.crop((0, SCREEN - TOP, WIDE, NEXT - TOP)), whole.crop((0, NEXT - TOP, WIDE, whole.height))
