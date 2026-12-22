"""What time has done to the far bank's niche: two corners of its frame broken off, the stones of it parted and each a tone
of its own, its sill cracked, a creeper let down over one side; and its candles' light on the edges round the opening.
Called by sp_zone_raft_niche.py.
"""
import numpy as np

OPENING = np.s_[3:15, 4:16]
JOINT, GOUGE = (52, 58, 60), (72, 74, 70)
# row: the columns gone from it, at the upper left and the lower right, and a bite out of the left side
BROKEN = {0: (4, 5, 6, 7), 1: (2, 3, 4), 2: (1, 2), 3: (0,), 10: (0,), 11: (0,), 14: (19,), 15: (18, 19), 16: (16, 17, 18, 19), 17: (13, 14, 15, 16, 17, 18, 19)}
# the lines its stones meet on, and the crack down its sill: (column, row)
JOINTS = [(0, 8), (1, 8), (2, 7), (3, 7), (16, 5), (17, 5), (18, 6), (19, 6), (16, 12), (17, 12), (18, 12), (19, 12), (12, 0), (12, 1), (11, 2)]
CRACK = [(7, 15), (8, 15), (8, 16), (9, 16), (9, 17)]
# (columns, rows, how much lighter or darker): a stone of the frame each
STONES = [((0, 4), (8, 17), 0.88), ((12, 20), (0, 6), 0.93), ((16, 20), (6, 12), 1.07), ((16, 20), (12, 18), 0.84), ((9, 20), (15, 18), 0.92)]
AMBER = np.array((255.0, 190.0, 108.0))
# from its first row over the frame down to its last leaf over the opening: (column, row), tones from the sun to the shade
STEM = [(16, -5), (16, -4), (17, -3), (17, -2), (16, -1), (16, 0), (15, 1), (15, 2), (14, 3), (14, 4), (14, 5), (13, 6)]
LEAVES = [(18, -4, 0), (14, -3, 1), (18, -1, 1), (13, 0, 0), (16, 2, 1), (12, 3, 0), (15, 5, 2), (11, 6, 1)]
GREEN, WOOD = [(168, 166, 84), (118, 124, 62), (62, 78, 58)], (96, 82, 58)


def parted(out):
    for (left, right), (top, foot), much in STONES:
        out[top:foot, left:right, :3] *= much

    for x, y in JOINTS:
        out[y, x, :3] = JOINT

    for i, (x, y) in enumerate(CRACK):
        out[y, x, :3] = JOINT
        if i % 2:
            out[y, x - 1, :3] = GOUGE


def broken(out):
    # behind a break the stone shows its darker inside
    gone = np.zeros(out.shape[:2], bool)
    for y, columns in BROKEN.items():
        gone[y, list(columns)] = True

    inner = (np.roll(gone, 1, axis=0) | np.roll(gone, 1, axis=1) | np.roll(gone, -1, axis=1)) & ~gone & (out[..., 3] > 0)
    inner[OPENING] = False
    out[inner, :3] = GOUGE
    out[gone] = 0


def warmed(out):
    # the sill most, then the lower half of either side, the lintel's underside least
    share = np.zeros(out.shape[:2])
    share[15, 4:16], share[16, 5:15] = 0.62, 0.3
    share[7:15, 3], share[7:15, 16], share[9:15, 2], share[9:15, 17] = 0.6, 0.6, 0.24, 0.24
    share[2, 6:14] = 0.34
    share[out[..., 3] == 0] = 0
    light = np.clip(out[..., :3].mean(axis=-1, keepdims=True) / 150, 0.45, 1)
    out[..., :3] += (AMBER * light - out[..., :3]) * share[..., None]


def aged(niche):
    glow = niche[OPENING].copy()
    parted(niche)
    niche[OPENING] = glow
    warmed(niche)
    broken(niche)

    return niche


def overgrown(out, margin):
    def put(x, y, tone):
        out[y + margin, x + margin] = (*tone, 255)

    for x, y in STEM:
        put(x, y, WOOD)

    for x, y, tone in LEAVES:
        for dx, dy, deeper in ((0, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 1), (2, 1, 1)):
            put(x + dx, y + dy, GREEN[min(2, tone + deeper)])

    return out
