"""The far bank of the old moat behind the ruins, one bank from end to end of the ride: no bush stands twice, the wood
opens on reeds and the wider water behind it, a wall has come down in steps, and its foot goes into the water
unevenly, over roots, stones and its own broken shade. Called by sp_layers_west_raft.py (`raft_mid`).
"""
import numpy as np

from sp_layers_west_kit import hazed, image
from sp_zone_raft_bushes import EMBER, OLIVE, RUST, SAGE, STRAW, TEAL, bush, creeper, fallen_wall, young_palm
from sp_zone_raft_leaves import put, settled
from sp_zone_raft_plants import bent_reeds, sedge

# rows of the strip over the water line, and under it
OVER, UNDER = 52, 10
FOOT = OVER - 1
AIR = (190, 208, 206)
# (x of its middle, half its width, its height, its leaves, how far its crown leans, flowers), the furthest first
BACK = [
    (18, 30, 20, TEAL, 0, 0), (66, 36, 23, TEAL, 0, 0), (122, 28, 19, TEAL, 0.1, 0), (208, 30, 25, SAGE, -0.1, 0), (254, 28, 17, TEAL, 0, 0),
    (318, 32, 18, TEAL, 0, 0), (400, 34, 24, SAGE, 0, 0), (446, 34, 27, TEAL, 0, 0), (536, 30, 20, TEAL, 0, 0), (596, 26, 17, TEAL, 0, 0),
    (668, 34, 24, TEAL, 0, 0), (726, 34, 22, SAGE, 0, 0), (780, 30, 27, TEAL, 0, 0),
]
FRONT = [
    (4, 24, 26, OLIVE, 0, 0), (44, 25, 21, RUST, 0.1, 0), (86, 30, 31, EMBER, -0.12, 0), (124, 19, 15, OLIVE, 0, 0), (222, 36, 27, OLIVE, 0.16, 0),
    (268, 21, 13, STRAW, 0, 0), (296, 17, 19, OLIVE, -0.1, 0), (328, 27, 15, RUST, 0, 0), (402, 32, 30, RUST, -0.08, 9),
    (440, 20, 17, SAGE, 0.1, 0), (470, 24, 25, OLIVE, 0, 0), (526, 20, 17, SAGE, 0, 0), (590, 20, 13, RUST, 0.2, 0), (554, 21, 25, TEAL, 0, 0), (570, 15, 21, OLIVE, 0.1, 0), (543, 11, 8, STRAW, 0, 0),
    (612, 17, 23, EMBER, 0, 0), (690, 34, 32, OLIVE, -0.1, 0), (664, 12, 13, STRAW, 0, 0), (728, 20, 17, RUST, 0, 0), (762, 26, 24, SAGE, 0, 7),
    (792, 20, 20, EMBER, 0, 0),
]
# where the bank lies low and the water behind it is seen: only silt, dry grass and reeds
OPEN = [(143, 172), (347, 372), (489, 507), (626, 645)]
# reeds at the water, on the bank and off it: (x, how tall, lean, seed, rows it stands below the water line)
REEDS = [
    (30, 15, 5, 1, 2), (108, 18, -6, 2, 3), (146, 21, 7, 3, 2), (160, 15, -4, 4, 4), (240, 14, 5, 5, 3), (284, 17, -5, 6, 4), (350, 23, 8, 7, 2),
    (364, 16, -6, 8, 4), (377, 12, 4, 9, 2), (425, 13, 6, 10, 4), (493, 19, -7, 11, 3), (503, 13, 5, 12, 4), (570, 11, 4, 13, 3), (629, 22, -8, 14, 3),
    (641, 14, 6, 15, 4), (672, 13, 5, 16, 3), (710, 18, -5, 17, 4), (748, 14, 6, 18, 2),
]
SEDGES = [(153, 9, 1), (178, 11, 2), (358, 8, 3), (498, 8, 4), (544, 9, 5), (568, 8, 6), (634, 9, 7), (739, 10, 8)]
# stones that lie in the water at its foot: (x, how wide, how high)
STONES = [(70, 9, 4), (136, 7, 3), (202, 10, 4), (258, 6, 3), (338, 8, 4), (386, 6, 2), (455, 11, 5), (512, 8, 3), (604, 9, 4), (648, 7, 3), (706, 10, 4), (775, 7, 3)]
ROCK = [(59, 74, 83), (91, 100, 98), (134, 132, 112), (194, 178, 140)]
WET = [(66, 83, 87), (76, 102, 104), (91, 116, 112)]


def bank(out, rng):
    # silt and dry grass along the water, a row or three of it, lower where the wood is open
    high = 2.4 + 1.2 * np.sin(np.arange(out.shape[1]) * 0.11) + rng.uniform(-0.6, 0.6, out.shape[1])
    for x, rise in enumerate(high):
        for up in range(max(1, round(rise))):
            put(out, x, FOOT - up, STRAW[4] if up == round(rise) - 1 and x % 5 < 3 else STRAW[2] if up else TEAL[1])


def stone(out, x, wide, tall):
    for dx in range(wide):
        u = (dx + 0.5) / wide * 2 - 1
        top = round(tall * (1 - u * u) ** 0.4)
        for up in range(top + 1):
            tone = 3 if up == top and u < 0.4 else 2 if u < -0.1 else 1 if u < 0.6 else 0
            put(out, x + dx, FOOT + 2 - up, ROCK[tone if up else 0])


def given_back(out, rng):
    """what stands on the bank lies under it on the water in level dashes, thinner the further from it, so the foot of
    the wood is never one line"""
    width = out.shape[1]
    for down in range(1, UNDER - 1):
        x = int(rng.integers(0, 6))
        while x < width:
            long, gap = int(rng.integers(3, 12)), int(rng.integers(1, 3 + down * 3))
            if out[max(0, FOOT - down * 3), min(x, width - 1), 3] or down < 2:
                for column in range(x, min(width, x + long)):
                    if not out[FOOT + down, column, 3]:
                        put(out, column, FOOT + down, WET[min(2, down // 2 + int(rng.random() < 0.3))])

            x += long + gap


def placed(picture, name, x, sunk):
    picture.alpha_composite(name, (max(0, x - name.width // 2), FOOT + 1 + sunk - name.height))


def grown_bank(width):
    """the whole bank, `OVER` rows over the water line and `UNDER` rows below it"""
    out, rng = np.zeros((OVER + UNDER, width, 4)), np.random.default_rng(31)
    for number, (x, half, tall, leaves, lean, _) in enumerate(BACK):
        bush(out, (x, FOOT), (half, tall), leaves, 40 + number, lean)

    out[..., :3] = np.rint(out[..., :3] + (np.array(AIR) - out[..., :3]) * 0.16 * (out[..., 3:] > 0))
    for left, right in OPEN:
        out[:, left:right] = 0

    bank(out, rng)
    fallen_wall(out, (164, FOOT), [(-6, 34), (-2, 30), (4, 28), (13, 25)], 3)
    fallen_wall(out, (636, FOOT), [(-5, 26), (2, 24), (6, 17)], 8)
    creeper(out, 181, FOOT - 18, 11, 1)
    young_palm(out, 509, FOOT, 25)
    for number, (x, half, tall, leaves, lean, flowers) in enumerate(FRONT):
        bush(out, (x, FOOT + number % 2), (half, tall), leaves, 70 + number, lean, flowers)

    out = settled(out)
    for x, wide, tall in STONES:
        stone(out, x, wide, tall)

    picture = image(out)
    for x, tall, lean, seed, sunk in REEDS:
        placed(picture, hazed(bent_reeds(tall, lean, seed + 50, 8), AIR, 0.2), x, sunk)

    for x, tall, seed in SEDGES:
        placed(picture, hazed(sedge(tall, seed + 20, 11), AIR, 0.16), x, 0)

    values = np.asarray(picture).astype(float).copy()
    given_back(values, rng)

    return image(values)
