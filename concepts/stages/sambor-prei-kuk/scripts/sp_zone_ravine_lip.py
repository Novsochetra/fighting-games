"""The end of the Ravine's far rim (in `ravine-near.png`) carried on under its leafy tree: a broken lip of the same
rock, straw over its edge, back to the old cliff bed by bed, and the tree's outermost root turning down over it.
"""
import numpy as np

# the rim's top row, the layer's columns where the lip starts, and a stretch of the same rim with no root down it
TOP, START, CLEAN = 140, 440, 249
# (first row, last column) of each of its beds, then the old cliff's own edge
BEDS = [(140, 472), (145, 475), (149, 473), (153, 469), (157, 471), (160, 465), (164, 460), (168, 462), (171, 457), (174, 454)]
FOOT = 177
STRAW = [(220, 204, 165), (182, 176, 148), (159, 149, 125), (127, 118, 100)]
LIT, BARK, DIM, DARK = (164, 132, 103), (133, 108, 91), (106, 93, 84), (76, 75, 72)
SHADE, DEEP = np.array([96, 104, 104], float), (76, 75, 72)
# the flare of the painted tree past this line [(column, row)] goes: it stopped there on an upright edge
FLARE = [(452, 131), (456, 134), (459, 136), (462, 139)]
# (row, first column, last) of its last root as it leaves the trunk, goes over the lip and thins out
ROOT = [
    (134, 454, 457), (135, 455, 460), (136, 456, 463), (137, 458, 465), (138, 461, 468), (139, 463, 471), (140, 466, 473),
    (141, 469, 474), (142, 471, 475), (143, 472, 476), (144, 473, 476), (145, 473, 477), (146, 473, 476), (147, 472, 475),
    (148, 472, 475), (149, 471, 474), (150, 471, 473), (151, 470, 472), (152, 470, 472), (153, 469, 471), (154, 469, 471),
    (155, 469, 470), (156, 468, 469), (157, 468, 469), (158, 468, 469), (159, 469, 470), (160, 469, 470), (161, 469, 470),
    (162, 468, 469), (163, 468, 469), (164, 467, 468),
]
FORKS = [
    [(147, 475), (148, 476), (149, 476), (150, 477), (151, 477), (152, 477), (153, 476), (154, 476), (155, 476), (156, 477), (157, 477)],
    [(139, 462), (140, 462), (141, 461), (142, 461), (143, 460), (144, 460), (145, 460), (146, 461), (147, 461), (148, 460), (149, 459)],
    [(153, 471), (154, 472), (155, 472), (156, 473), (157, 473)],
]


def edge_at(row):
    return next(last for first, last in reversed(BEDS) if row >= first)


def rock(values, chance):
    for y in range(TOP, FOOT):
        last = edge_at(y) - int(chance.random() < 0.3)
        foot = next((first for first, _ in BEDS if first > y), FOOT)
        for x in range(START, last + 1):
            if y < TOP + 2 or values[y, x, 3] == 0 or y < 146:
                values[y, x] = values[y, CLEAN + x - START]

            # the sun comes from the left: the end of each bed turns away from it, and its foot lies in shade
            turned = x > last - 2 - (foot - y) % 3 or y == foot - 1 and x > edge_at(foot) - 3
            if turned and y > TOP + 4:
                values[y, x, :3] = values[y, x, :3] * 0.55 + SHADE * 0.33

        values[y, last, :3] = DEEP if y > TOP + 5 else values[y, last, :3]


def straw(values, chance):
    """it stands on the lip in tufts and hangs over its end, longest at the tip"""
    for x in range(START + 12, 477):
        tuft = (x * 7 // 5) % 6
        # none on the root where it goes over the edge
        for up in range(max(0, 4 - tuft - int(chance.integers(0, 2))) if x < 463 else 0):
            values[TOP - 1 - up, x + (up > 1)] = (*STRAW[2 - min(up, 2)], 255)

        near = max(0, x - 465)
        long = int(chance.integers(1, 3)) + near // 4 + (3 if tuft in (1, 2) else 0)
        for down in range(long):
            shade = min(3, 1 + down // 2 + int(chance.random() < 0.35) - int(tuft == 1 and down == 0))
            values[TOP + near // 4 + down, min(477, x + down // 4)] = (*STRAW[shade], 255)


def flare_cut(values):
    for row in range(FLARE[0][1], TOP + 6):
        last = round(np.interp(row, [y for _, y in FLARE], [x for x, _ in FLARE]))
        values[row, last + 1:START + 40] = 0


def root(values):
    for y, first, last in ROOT:
        for x in range(first, last):
            share = (x - first + 0.5) / (last - first)
            tone = LIT if share < 0.3 and y < 150 else BARK if share < 0.6 else DIM
            values[y, x] = (*tone, 255)

        if last - first > 1:
            values[y, last] = (*DARK, 255)

    for line in FORKS:
        for i, (y, x) in enumerate(line):
            values[y, x] = (*(BARK if i < 4 else DIM), 255)


def with_lip(values):
    chance = np.random.default_rng(12)
    flare_cut(values)
    rock(values, chance)
    straw(values, chance)
    root(values)

    return values
