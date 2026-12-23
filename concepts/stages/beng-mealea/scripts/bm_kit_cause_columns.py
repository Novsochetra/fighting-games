"""The columns the road stands on: round shafts told by three planes with broken edges, never by a slope of light.
Their drums are of different heights; one has a carved ring, one has split, all are green where the water stands."""
import numpy as np

from bm_kit_atlas import CELL, HALF

WATER_LINE = 196
# the light of the three planes, from the lit side to the one in shade
PLANES = (4.9, 3.5, 1.9)
# and of a joint across them: the light washes it out on the lit side
JOINT = (3.6, 2, 0.6)
RING = (5.8, 3.2, 5.4, 4.4, 0.8)


def shafts(ground):
    """The left side and the first row of every wall one column wide between two openings."""
    lefts = {edge.x: edge.top for edge in ground.sides if edge.hand == 'l' and edge.foot - edge.top > 30}
    rights = {edge.x: edge.top for edge in ground.sides if edge.hand == 'r' and edge.foot - edge.top > 30}

    return [(x, max(top, rights[x + CELL])) for x, top in sorted(lefts.items()) if x + CELL in rights]


def drums(tall, random):
    out, last = [], 0
    while sum(out) < tall:
        size = int(random.choice([one for one in (6, 8, 11, 14, 17) if abs(one - last) > 2]))
        out.append(size)
        last = size

    return out


def drum(wall, spot, tall, kind):
    """One drum, `spot` its first column and row; its lower joint is its last row."""
    left, top = spot
    height, width = wall.tones.shape
    for down in range(min(tall, height - top)):
        for i in range(1, CELL - 1):
            rough = wall.small[top + down, (left + i) % width]
            plane = int(np.digitize(i + rough * 1.3, (5.2, 9.8)))
            tone = PLANES[plane] + np.select([rough > 0.55, rough < -0.6], [0.6, -0.8], 0)
            tone += 0.9 if down == 0 and plane < 2 else 0
            tone = JOINT[plane] if down == tall - 1 else tone - 0.8 * (down == tall - 2)
            wall.tones[top + down, (left + i) % width] = tone

    columns = np.arange(left + 1, left + CELL - 1) % width
    if kind == 'ring' and tall > 7:
        for down, tone in enumerate(RING):
            wall.tones[top + 1 + down, columns] = tone - np.digitize(np.arange(1, CELL - 1), (5, 10)) * (1.1 if tone > 2 else 0.1)

    if kind == 'split':
        for down in range(tall - 1):
            at = (left + 8 + (down * 3 // 5) % 3 - down // 4) % width
            wall.tones[top + down, at] = 0.4
            wall.tones[top + down, (at + 1) % width] += 0.9


def bearing(wall, spot):
    """Under a floor only half a block thick a smaller stone lies on the shaft, as the game keeps the shaft's own
    sides open there; the shaft's upper face is in the light round it."""
    left, top = spot
    columns = (left + np.arange(4, CELL - 4)) % wall.tones.shape[1]
    tones = np.repeat(np.array((1.2, 2.6, 3.4, 3.2, 3.4, 2.8, 1.6, 0.4))[:, None], len(columns), 1)
    tones[1:-1, 0] += 1.1
    tones[1:-1, -2:] -= 1.3
    wall.tones[top:top + HALF, columns] = tones


def columns(wall, ground):
    random = np.random.default_rng(17)
    for i, (left, top) in enumerate(shafts(ground)):
        floors = [top - edge.y for edge in ground.tops if edge.y < top and edge.left <= left < edge.right]
        if min(floors, default=CELL) < CELL:
            bearing(wall, (left, top))
            top += HALF

        for turn, tall in enumerate(drums(len(wall.tones) - top, random)):
            kind = {(0, 1): 'ring', (1, 2): 'split', (2, 1): '', (3, 1): 'ring', (4, 1): 'split'}.get((i % 5, turn), '')
            drum(wall, (left, top), tall, kind)
            top += tall
