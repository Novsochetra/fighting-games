"""The whole road of the Gallery Roofs, out of ChatGPT's four finished screens: the zone's one picture
(`dress/roofs-road.png`). Each roof with the hall under it is taken off its screen whole and set at the height its
floor has in the game (24-beng-mealea-roofs-ground.js); the floors in the halls go before it, each to its own."""
import numpy as np
from scipy import ndimage

from bm_new_faces import as_deep, as_wide
from bm_new_front import as_finished, unblushed
from bm_new_join import closer, grown, joined
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
LEFT, WIDTH, HEIGHT = -188, 1428, 216
WATER = 204
# each finished screen, what was cut out of it, and the row its water begins on
SCREENS = {'ridge': ('ridge-a', 'ridge-front', 195), 'fig': ('fig-a', 'fig-front', 196),
           'hearth': ('hearth-a', 'hearth-front', 199), 'porch': ('porch-b', 'porch-b-front', 199)}

# (screen, painted columns, from, to in the zone, [(painted row, row in the game), ...]): between two of the rows
# a wall gives or takes courses, so floors, eaves and sills all lie where the game has them
FOOT = {name: (row, WATER) for name, (_, _, row) in SCREENS.items()}
RIDGE_EAVES, FIG_EAVES = (127, 144), [(108, 122), (127, 140)]
SIDE_EAVES, THIRD_EAVES = [(138, 148), (147, 157)], (146, 150)
HALLS = [
    ('ridge', (0, 15), -188, -176, [(110, 128), RIDGE_EAVES, FOOT['ridge']]),
    ('ridge', (15, 112), -176, -64, [(114, 136), RIDGE_EAVES, FOOT['ridge']]),
    ('ridge', (112, 134), -64, -48, [(109, 128), RIDGE_EAVES, FOOT['ridge']]),
    ('ridge', (134, 286), -48, 112, [(103, 120), RIDGE_EAVES, FOOT['ridge']]),
    ('ridge', (286, 355), 112, 176, [(93, 104), RIDGE_EAVES, FOOT['ridge']]),
    ('ridge', (355, 379), 176, 192, [(103, 120), RIDGE_EAVES, FOOT['ridge']]),
    ('fig', (101, 341), 277, 517, [(84, 104), *FIG_EAVES, (171, 176), FOOT['fig']]),
    ('hearth', (0, 12), 512, 528, [(108, 120), SIDE_EAVES[1], (187, 196), (196, 200), FOOT['hearth']]),
    ('hearth', (12, 102), 528, 614, [(121, 136), *SIDE_EAVES, (187, 196), (196, 200), FOOT['hearth']]),
    ('hearth', (145, 176), 666, 688, [(126, 136), THIRD_EAVES, (187, 192), FOOT['hearth']]),
    ('hearth', (176, 201), 688, 720, [(117, 128), THIRD_EAVES, (187, 192), FOOT['hearth']]),
    ('hearth', (201, 370), 720, 886, [(111, 112), THIRD_EAVES, (187, 192), FOOT['hearth']]),
    ('porch', (187, 374), 944, 1131, [(147, 149), FOOT['porch']]),
    ('porch', (289, 334), 1131, 1176, [(147, 149), FOOT['porch']]),
    ('porch', (289, 353), 1176, 1240, [(147, 149), FOOT['porch']]),
]
# (screen, painted columns, painted floor's row, from, to in the zone, rise): the floors before the halls
FACES = [
    ('fig', (16, 31), 174, 192, 208, 0), ('fig', (31, 48), 162, 208, 224, 16), ('fig', (48, 74), 149, 224, 256, 32),
    ('fig', (74, 89), 162, 256, 272, 16), ('fig', (89, 174), 171, 272, 352, 8), ('fig', (175, 191), 180, 352, 368, -8),
    ('fig', (191, 239), 189, 368, 416, -16), ('fig', (239, 254), 181, 416, 432, -8), ('fig', (254, 270), 176, 432, 448, 0),
    ('fig', (270, 336), 171, 448, 512, 8),
    ('fig', (104, 140), 171, 608, 640, 0), ('hearth', (124, 138), 167, 640, 656, 16),
    ('fig', (140, 157), 171, 656, 672, 0), ('hearth', (162, 179), 192, 672, 688, -16),
    ('hearth', (180, 308), 187, 688, 816, -8), ('hearth', (309, 356), 192, 816, 880, -16),
    ('porch', (111, 128), 165, 880, 896, 8), ('porch', (128, 142), 142, 896, 912, 40),
    ('porch', (142, 187), 119, 912, 976, 64),
]
# the ridge that sags, thinner than the other roofs: (painted columns, painted floor's row, from, to, rise)
RIDGE = [((345, 384), 126, 976, 992, 56), ((187, 215), 133, 992, 1008, 48), ((192, 306), 133, 1008, 1088, 40),
         ((310, 345), 133, 1088, 1104, 48), ((345, 384), 126, 1104, 1176, 56), ((345, 384), 126, 1176, 1240, 56)]
RIDGE_UNDER, RIDGE_DEEP = 147, 17
# the bay in the second roof whose stones are loose: what lies on it is a picture of its own (bm_new_roofs_breaks.py),
# and under that one looks into the dark of the vault, from this row down to the hall's wall
BAY, VAULT, VAULT_SHADE = (448, 496), (104, 110, 142), 0.62
# the pillar of the last gallery that her light goes by behind: its columns and rows
PILLAR = (1045, 1059), (149, WATER)
CROWN, CROWN_ROWS, CROWN_SLOPE, CROWN_OVER, FIG_FROM = (70, 170), 96, 0.9, 60, 99
FIG_ROWS = [(0, 0), (46, 72), (90, 110)]
# what stands on the roofs, beside the fig: (screen, painted columns, left edge in the zone, [(painted
# row, row in the game), ...]). The tower's cornice and the porch's feet are walked or
# seen at their own rows
ABOVE = [
    ('hearth', (163, 203), 682, [(0, 11), (61, 72), (117, 131)]),
    ('hearth', (203, 318), 722, [(0, 11), (61, 72), (112, 115)]),
    ('porch', (190, 308), 989, [(0, 11), (136, 147)]),
]


# the grass on the ridge between the porch's pillars: it would hang there once the ridge has gone
TUFT = (slice(120, 138), slice(236, 263))


class Road:
    def __init__(self):
        self.values = np.zeros((HEIGHT, WIDTH, 4), int)

    def lay(self, part, x, y):
        left, top = x - LEFT, max(0, -y)
        part = part[top : HEIGHT - y, max(0, -left) : WIDTH - left]
        left, y = max(0, left), max(0, y)
        spot = self.values[y : y + part.shape[0], left : left + part.shape[1]]
        solid = part[..., 3] > 0
        spot[solid] = part[solid]


def unspecked(part, whole):
    """No red of the magenta it was cut from on thin roots and grass: those take the finished screen's colour."""
    red, green = part[..., 0], part[..., 1]
    pink = (part[..., 3] > 0) & (red > green * 1.62) & (red > 70)
    part[pink, :3] = whole[pink]

    return part


def cut(name, known={}):
    if name not in known:
        whole, front, _ = SCREENS[name]
        known[name] = unspecked(as_finished(unblushed(keyed(front)), picture(whole)), picture(whole))

    return known[name].copy()


def in_rows(part, wanted):
    rows = part.shape[0]
    if rows == wanted:
        return part

    turned = part.swapaxes(0, 1)
    if rows > wanted:
        return closer(turned, (0, rows), rows - wanted, 3).swapaxes(0, 1)

    return joined(turned, turned, wanted, min(rows // 2, 2 * rows - wanted, 8)).swapaxes(0, 1)


def in_levels(part, rows):
    return np.concatenate([in_rows(part[first:last], to - at) for (first, at), (last, to) in zip(rows, rows[1:])])


def hall(screen, columns, start, end, rows):
    part = as_wide(cut(screen)[:, slice(*columns)], end - start)

    return in_levels(part, rows), start, rows[0][1]


def with_bay(part, start, top):
    """The hall under the fig, its roof open where the loose stones lie."""
    edge, inside, wall = (row - top for row in VAULT)
    bay = part[:, BAY[0] - start : BAY[1] - start]
    dark = bay[wall : wall + wall - inside][::-1].copy()
    dark[..., :3] = dark[..., :3] * VAULT_SHADE
    bay[edge:inside], bay[inside:wall] = 0, dark

    return part, start, top


def face(screen, columns, floor, start, end, rise):
    body = as_wide(cut(screen)[floor : SCREENS[screen][2], slice(*columns)], end - start)

    return as_deep(body, WATER - 184 + rise), start, 184 - rise


def ridge(columns, floor, start, end, rise):
    body = as_wide(cut('porch')[floor:RIDGE_UNDER, slice(*columns)], end - start)

    return as_deep(body, max(RIDGE_DEEP, 150 - 184 + rise)), start, 184 - rise


def leafy_end(crown):
    """Its left side ends in leaves, as its underside does, and not where the screen ended; it hangs less far out
    the lower it is, and no spray floats alone."""
    hang = np.array([np.flatnonzero(column).max(initial=0) for column in (crown[..., 3] > 0).T])[130:200]
    ragged = ndimage.uniform_filter1d(hang.max() - hang, 3)
    row = np.arange(crown.shape[0])
    inward = np.resize(ragged, len(row)) + row * CROWN_SLOPE
    crown[np.arange(crown.shape[1]) < inward[:, None]] = 0

    names, count = ndimage.label(crown[..., 3] > 0, np.ones((3, 3)))
    crown[(names > 0) & ~np.isin(names, names[0])] = 0

    return crown


def fig():
    """The great tree on its roof, from the top of the screen: its crown whole, the right end the left one turned
    round, and none of the log and the pier that stand beside it."""
    tree = cut('fig')
    tree[CROWN[0] :, :FIG_FROM] = 0
    tree = in_levels(tree, FIG_ROWS)
    crown = leafy_end(tree[:CROWN_ROWS, : CROWN[1]].copy())
    tree[:CROWN_ROWS, : CROWN[1]] = crown

    whole = np.zeros((tree.shape[0], tree.shape[1] + CROWN[1] - CROWN_OVER, 4), int)
    whole[:CROWN_ROWS, -CROWN[1] :] = crown[:, ::-1]
    known = whole[:, : tree.shape[1]]
    known[tree[..., 3] > 0] = tree[tree[..., 3] > 0]

    return whole, 176, 0


def above(screen, columns, start, rows):
    body = cut(screen)
    if screen == 'porch':
        body[TUFT] = 0

    return in_levels(body[:, slice(*columns)], rows), start, rows[0][1]


def main():
    road = Road()
    road.lay(*fig())
    for part in ABOVE:
        road.lay(*above(*part))

    for part in HALLS:
        laid = hall(*part)
        road.lay(*(with_bay(*laid) if part[0] == 'fig' else laid))

    for part in FACES:
        road.lay(*face(*part))

    for part in RIDGE:
        road.lay(*ridge(*part))

    saved(road.values, f'{GAME}/dress/roofs-road.png')
    columns, rows = PILLAR
    saved(road.values[slice(*rows), columns[0] - LEFT : columns[1] - LEFT], f'{GAME}/dress/roofs-last-pillar.png')


if __name__ == '__main__':
    main()
