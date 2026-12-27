"""Cuts Krut's body out of the Krea pictures as the parts his rig turns, four pixels for their three.

The head, trunk, kilt and thighs are `pk-boss-fly-b`'s; the sash, arms, shanks and standing feet
`pk-boss-b`'s. Each part keeps its place in the standing picture, so a part that is not turned lies
where it was painted.
"""

import numpy as np
from PIL import Image, ImageDraw

from pk_krut_hands import hands
from pk_krut_jewels import finish
from pk_krut_mends import mend
from pk_krut_pixels import ID, OUT, blocks, eightfold, load, peeled, whole

STEP = 6
# where `pk-boss-b` lies over `pk-boss-fly-b`, both standing on the same trunk
B = (57, 5)

# name: (picture, outline in its pixels, pivot)
CUTS = {
    'head': ('f', [(115, 18), (118, 18), (121, 13), (123, 4), (126, 4), (129, 13), (132, 16), (135, 20),
                   (137, 25), (141, 28), (141, 36), (135, 36), (135, 41), (137, 44), (124, 44),
                   (110, 40), (111, 36), (114, 30)], (124, 42)),
    'trunk': ('f', [(108, 38), (113, 37), (124, 41), (135, 43), (140, 39), (142, 43), (141, 53),
                    (138, 55), (138, 67), (115, 67), (114, 56), (117, 53), (113, 48), (107, 48),
                    (104, 45), (106, 41)], (126, 66)),
    'kilt': ('f', [(114, 64), (138, 65), (140, 70), (145, 77), (146, 85), (136, 84), (135, 76),
                   (128, 75), (127, 80), (123, 84), (110, 88), (108, 82), (112, 77), (114, 74),
                   (113, 69)], (126, 72)),
    'sash': ('b', [(71, 71), (79, 72), (81, 91), (81, 97), (72, 99), (67, 96), (67, 88), (70, 82)],
             (75, 73)),
    'thigh': ('f', [(112, 84), (127, 81), (126, 92), (123, 98), (119, 104), (115, 109), (110, 109),
                    (106, 103), (109, 95), (110, 88)], (119, 85)),
    'open_hand': ('f', [(92, 70), (102, 70), (103, 82), (86, 85), (86, 77)], (97, 70)),
    'upper': ('b', [(43, 37), (47, 35), (53, 36), (58, 41), (57, 47), (55, 54), (52, 58), (49, 60),
                    (41, 60), (41, 50)], (51, 42)),
    'fore': ('b', [(40, 54), (46, 52), (50, 55), (51, 68), (51, 75), (41, 76), (40, 68), (38, 60)],
             (46, 57)),
    'fist': ('b', [(42, 74), (51, 73), (55, 76), (56, 86), (47, 87), (42, 84)], (47, 74)),
    'far_upper': ('b', [(80, 40), (86, 40), (88, 46), (87, 53), (89, 60), (82, 60), (81, 50)], (83, 42)),
    'far_fore': ('b', [(81, 53), (87, 53), (91, 58), (93, 66), (95, 68), (95, 75), (86, 75), (85, 70),
                       (82, 64)], (85, 56)),
    'far_fist': ('b', [(87, 74), (95, 73), (96, 85), (88, 87)], (91, 74)),
    'shank': ('b', [(47, 107), (53, 107), (53, 119), (45, 119), (46, 113)], (50, 107)),
    'foot': ('b', [(35, 119), (57, 119), (58, 127), (35, 127)], (49, 119)),
    'far_shank': ('b', [(71, 108), (80, 108), (84, 119), (78, 120), (75, 114)], (76, 108)),
    'far_foot': ('b', [(69, 119), (78, 117), (92, 118), (99, 119), (99, 126), (69, 126)], (81, 119)),
}
PICTURES = {'f': 'pk-boss-fly-b', 'b': 'pk-boss-b'}


def masked(grid, outline):
    """The painted pixels whose middle lies inside the outline, cut on the eightfold copy."""
    height, width = grid.shape
    mask = Image.new('1', (width * 8, height * 8))
    ImageDraw.Draw(mask).polygon([(x * 8, y * 8) for x, y in outline], fill=1)
    return np.array(mask)


def cut_parts():
    fine = {}
    for key, name in PICTURES.items():
        grid = load(name)
        grid[grid <= ID['t2']] = np.where(grid[grid <= ID['t2']] > 0, OUT, 0)
        fine[key] = (grid, eightfold(grid))
    parts = {}
    for name, (key, outline, pivot) in CUTS.items():
        grid, big = fine[key]
        part = peeled(blocks(np.where(masked(grid, outline), big, 0), STEP))
        parts[name] = placed(whole(part), pivot, B if key == 'b' else (0, 0))
    round_shoulder(parts['upper']['grid'])
    finish(parts)
    mend(parts)
    hands(parts)
    parts['far_open'] = {**parts['open_hand'], 'home': parts['far_fist']['home'],
                         'grid': parts['open_hand']['grid'][:, ::-1],
                         'pivot': mirrored_pivot(parts['open_hand'])}
    return parts


def round_shoulder(grid):
    """The painted shoulder carries the collar's fringe, which would turn with the arm: a plain
    muscle over the armband instead, lit from his front."""
    rows, cols = np.nonzero(grid[:17] > 0)
    gold = np.isin(grid[rows, cols], [ID[name] for name in ('g1', 'g2', 'g3', 'g4', 'g5', 'g6')])
    plain = (rows < 10) | ~gold
    rows, cols = rows[plain], cols[plain]
    x, y = cols - grid.shape[1] * 0.62, rows - 5.5
    tone = np.hypot(x / 11.5, y / 8.5) + 0.032 * (y - x)
    names = np.select([tone < 0.62, tone < 0.86, tone < 1.02], [ID['r6'], ID['r5'], ID['r4']], ID['r3'])
    names[(np.abs(y - 0.55 * x - 5.5) < 0.6) & (x > -8) & (x < 4)] = ID['r4']
    grid[rows, cols] = names


def mirrored_pivot(part):
    return part['grid'].shape[1] - 1 - part['pivot'][0], part['pivot'][1]


def placed(part, pivot, shift):
    """The part cut to its paint: its grid, its pivot in it, and the pivot's place in the picture."""
    rows, cols = np.nonzero(part)
    top, left = rows.min(), cols.min()
    grid = part[top:rows.max() + 1, left:cols.max() + 1]
    at = tuple(round(c * 8 / STEP) for c in pivot)
    home = tuple(round((c + s) * 8 / STEP) for c, s in zip(pivot, shift))
    return {'grid': grid, 'pivot': (at[0] - left, at[1] - top), 'home': home}
