"""How the near walls at both sides of the well's throat end over the ones that go on under them
(np_rides_near.py): whole stones, the last of them standing back one after another towards the screen's edge, and
in the lower wall's own blue-green by then, so that no level line parts the two."""
import numpy as np

from np_rides_near import COURSES, SHADES, strips

STONE_WIDE = 32
# what the last stones stand back of the wall's face, from the last one up, as shares of what is seen of it
BACK = (0.86, 0.62, 0.4, 0.2, 0.08)
# their undersides, column by column: rows broken off, over and over
CHIPS = (3, 1, 0, 0, 1, 2, 5, 4, 2, 0, 1, 1, 3)
# where it turns from the throat's brown shade to the green one, in rows from its foot
TURNS = (190, 24)


def stones(courses, tall):
    """`(strip, first course, last)` from the top down: whole stones only, till the wall would be over `tall`."""
    walls = strips()
    found = []
    for kind, first, last in courses:
        found += [walls[kind][COURSES[i]:COURSES[i + 1]] for i in range(first, last)]

    while sum(len(stone) for stone in found) > tall:
        found.pop()

    return found


def standing_back(stone, by):
    """The stone `by` columns nearer to the screen's edge, its own broken face as painted, its underside chipped."""
    out = np.zeros((len(stone), STONE_WIDE, 4))
    out[:, :stone.shape[1] - by] = stone[:, by:]
    if by:
        rows, chips = np.arange(len(stone))[:, None], np.resize(np.roll(CHIPS, by), STONE_WIDE)
        out[rows >= len(stone) - chips] = 0

    return out


def near_wall(courses, tall, shown, shade):
    """The wall in the throat's `shade`, handed over to the lower wall's towards its foot; `shown` of its columns
    are on the screen."""
    found = stones(courses, tall)
    backs = [round(shown * share) for share in BACK] + [0] * len(found)
    wall = np.concatenate([standing_back(stone, backs[len(found) - 1 - i]) for i, stone in enumerate(found)])
    multiply, deep = np.array(SHADES['well'])
    from_foot = len(wall) - np.arange(len(wall))
    share = np.clip((TURNS[0] - from_foot) / (TURNS[0] - TURNS[1]), 0, 1)[:, None, None]
    solid = wall[..., 3] > 0
    lit = wall[..., :3] * shade * (1 - share) + (wall[..., :3] * multiply + deep) * share
    wall[..., :3] = np.where(solid[..., None], lit, 0)

    return wall
