"""Krut's hands and the joint of his near arm: hands with four fingers and a thumb, drawn as he shuts them and as he lays them
flat under the cornice, and a shoulder that grows out of his chest, under the collar, with no dark line between the two."""

import numpy as np

from pk_krut_pixels import ID, OUT, shaded

GOLD = [ID[f'g{step}'] for step in range(7)]
FLESH = [ID[f'r{step}'] for step in range(8)]
# digits are the rust ramp, and a 1 between two fingers the seam that parts them
FIST = ['....4566.......', '...3456665.....', '..345666665....', '.23456666665...', '.234566666655..',
        '.1355466546655.', '.2461461461556.', '.3561561561346.', '.3561561561.35.', '.2451451451....',
        '.1341341341....', '..22.12.12.....']
PALM = ['.45.456.456.45..', '3561561561561.4.', '4561561561561456', '.355355455455566', '...3445555566654',
        '.....344555654..', '.......3445566..', '........34456...', '........34456...']
WRIST, UNDER = (4, 1), (10, 8)
# how far from the joint the arm still belongs to his chest, and how far under the joint a crease begins
ROOT, ARMPIT = 17, 3


def drawn(rows):
    return np.array([[0 if mark == '.' else FLESH[int(mark)] for mark in row] for row in rows])


def mirrored(grid, pivot):
    return grid[:, ::-1], (grid.shape[1] - 1 - pivot[0], pivot[1])


def hands(parts):
    """The shut hand and the flat one of each side; the far ones stand in the shade."""
    fist, palm = drawn(FIST), drawn(PALM)
    far_fist, far_wrist = mirrored(shaded(fist, 1), WRIST)
    far_palm, far_under = mirrored(palm, UNDER)
    near, far = parts['fist']['home'], parts['far_fist']['home']
    parts['fist'] = {'grid': fist, 'pivot': WRIST, 'home': near}
    parts['palm'] = {'grid': palm, 'pivot': UNDER, 'home': near}
    parts['far_fist'] = {'grid': far_fist, 'pivot': far_wrist, 'home': far}
    parts['far_palm'] = {'grid': far_palm, 'pivot': far_under, 'home': far}


def joined(arm, canvas, chest, joint):
    """The arm's outlined layer as it lies on him: his collar over it, no line where it leaves the chest, and under the arm
    a crease two tones down instead of one."""
    rows, columns = np.indices(arm.shape)
    x, y = columns - joint[0], rows - joint[1]
    root = chest & (np.hypot(x, y) < ROOT)
    seam = root & (arm == OUT)
    arm = arm.copy()
    arm[root & np.isin(canvas, GOLD)] = 0
    crease = seam & (y > ARMPIT) & (canvas != OUT)
    arm[seam & ~crease] = 0
    arm[crease] = shaded(canvas, 2)[crease]

    return arm
