"""The raiders' shore under the Fig Ruin's pier (`topples/sp-pier-shore.png`): one plain round timber with its
bark on, its head sawn square with one corner off where it bears on the pier's side, its foot let into a square
footing stone on the ground; standing, its foot knocked out from under it, and down (where it has no room to lie,
`sp_zone_fig_shore_over.py` follows). Three frames of FRAME, the block's foot at FOOT (sambor-prei-kuk-topples.js).

    python3 sp_zone_fig_shore.py [--look]
"""
import math

import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice
from sp_zone_fig_draw import EARTH, MORTAR, MOSS, blank, dot, looked, only_looking, tuft

FRAME, FOOT = (96, 100), (48, 96)
LENGTH = 68
# how thick at its foot and at its head: a pole tapers, a plank or an oar does not
THICK = (8.2, 6.2)
# across the trunk, from its sunlit side to its shaded one
BARK = [(212, 180, 132), (180, 144, 100), (148, 114, 80), (116, 88, 66), (88, 70, 58), (64, 60, 58), (46, 52, 56)]
CUT = [(236, 210, 160), (206, 172, 120), (158, 122, 84)]
EDGE = (34, 36, 40)
# the footing stone, its lit top and left side, its face and its shade
BLOCK = [(204, 188, 150), (168, 154, 124), (140, 130, 108), (112, 106, 94), (80, 82, 80), (52, 60, 64)]
WIDE, HIGH = 23, 7
# its angle from upright: raking against the pier, its foot kicked out this far, down
ANGLES, KICKED = (-14, -21, 90), 7
# the pier's side leans over it, and the corner that bears on it is sawn along that lean, this far in
SAWN, CORNER = math.radians(11), 2.2


class Timber:
    def __init__(self, values, foot, angle):
        turn = math.radians(angle)
        self.values, self.foot, self.raking = values, foot, angle < 0
        self.up, self.across = (math.sin(turn), -math.cos(turn)), (math.cos(turn), math.sin(turn))

    def beyond_cut(self, dx, dy):
        """past the corner sawn off its head, which stands as the pier's side does"""
        if not self.raking:
            return False

        head = [self.up[i] * LENGTH for i in (0, 1)]

        return (dx - head[0]) * math.cos(SAWN) + (dy - head[1]) * math.sin(SAWN) < -CORNER

    def cells(self):
        for y in range(self.values.shape[0]):
            for x in range(self.values.shape[1]):
                dx, dy = x + 0.5 - self.foot[0], y + 0.5 - self.foot[1]
                u = dx * self.up[0] + dy * self.up[1]
                thick = np.interp(u, (0, LENGTH), THICK)
                share = (dx * self.across[0] + dy * self.across[1]) / thick + 0.5
                if 0 <= u <= LENGTH and 0 <= share < 1 and not self.beyond_cut(dx, dy):
                    yield x, y, u, share


def barked(timber, rng):
    furrow = rng.random((LENGTH // 7 + 3, 7))
    knots = ((24, 0.35), (47, 0.6))
    for x, y, u, share in timber.cells():
        band = min(6, int(share * 7))
        row = furrow[int(u + share * 3) // 7, band]
        step = band + (1 if row > 0.76 and band < 5 else -1 if row < 0.16 and band > 0 else 0)
        tone = BARK[step]
        for at, across in knots:
            away = math.hypot(u - at, (share - across) * 7)
            tone = BARK[5] if away < 1 else BARK[max(0, step - 1)] if away < 2.2 else tone

        dot(timber.values, x, y, tone)


def sawn(timber):
    """the pale wood of its sawn head"""
    for x, y, u, share in timber.cells():
        if u > LENGTH - 2.4:
            dot(timber.values, x, y, CUT[0 if share < 0.35 else 1 if share < 0.75 else 2])


def edged(values):
    solid = values[..., 3] > 0
    near = np.zeros_like(solid)
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    values[near & ~solid] = (*EDGE, 255)


def block(values, x, y, rng):
    """a low squared footing stone let into the ground, wider than it is high, or with the timber on it it is a
    hammer; `y` is the ground"""
    left, top = x - WIDE // 2, y - HIGH + 1
    pits = rng.random((HIGH, WIDE))
    for row in range(HIGH):
        for column in range(WIDE):
            tone = 0 if row == 0 else 1 if row == 1 or column == 0 else 4 if row == HIGH - 1 or column > WIDE - 3 else 2 + (column > WIDE * 0.6)
            tone += int(pits[row, column] > 0.86 and tone in (1, 2, 3))
            dot(values, left + column, top + row, BLOCK[tone])

        dot(values, left - 1, top + row, EDGE)
        dot(values, left + WIDE, top + row, EDGE)

    # a corner gone, the crack that runs from it, moss on its lit edge
    for column, row, tone in ((WIDE - 1, 0, None), (WIDE - 2, 0, 3), (WIDE - 1, 1, 4), (WIDE - 6, 1, 4), (WIDE - 7, 2, 4), (WIDE - 7, 3, 5), (WIDE - 8, 4, 5)):
        dot(values, left + column, top + row, EDGE if tone is None else BLOCK[tone])

    for column in (*range(0, 5), *range(15, 19)):
        dot(values, left + column, top, MOSS[column % 2])
        if column % 3:
            dot(values, left + column, top + 1, MOSS[2])

    for column in range(-3, WIDE + 4):
        dot(values, left + column, y + 1, MORTAR if 0 <= column < WIDE + 2 else EARTH[1 + column % 2])
        if 1 <= column < WIDE + 1:
            dot(values, left + column, y + 2, EARTH[3])

    for column in (-2, 4, WIDE - 3, WIDE + 1):
        tuft(values, left + column, y + 1, rng, MOSS)


def frame(angle):
    rng, values = dice('pier-shore'), blank(*FRAME)
    x, y = FOOT
    if angle > 80:
        lying = blank(*FRAME)
        timber = Timber(lying, (x - 25, y - 3), angle)
    else:
        lying = values
        kicked = KICKED if angle == ANGLES[1] else 0
        timber = Timber(lying, (x + kicked, y - HIGH + 3 + kicked // 2), angle)

    barked(timber, dice('pier-shore-bark'))
    sawn(timber)
    edged(lying)
    if angle > 80:
        for column in range(x - 24, x + 42):
            dot(values, column, y + 1, EARTH[3])

        values[lying[..., 3] > 0] = lying[lying[..., 3] > 0]

    block(values, x, y, rng)

    return values


def strip():
    return Image.fromarray(np.concatenate([frame(angle) for angle in ANGLES], axis=1), 'RGBA')


def main():
    made = {'sp-pier-shore': strip()}
    looked(made, 5)
    if not only_looking():
        art.save(made['sp-pier-shore'], 'backdrops/sambor-prei-kuk/topples/sp-pier-shore.png')


if __name__ == '__main__':
    main()
