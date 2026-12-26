"""The great tree's leaves in dapples of shade on the Island's paving, `dress/is-dapple-*`: they thin out to
the right and stir with the crown.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_shade.py
"""
import numpy as np

from np_art import save
from np_zone_island_kit import TALL, picture_of, values_of
from np_zone_island_stone import WIDE, stone
from np_zone_island_tree import roots

DAPPLES = (20, 128, 137, 157)
LEAVES = [((0, 1, 4), (1, 0, 6), (2, 1, 5)), ((0, 2, 3), (1, 0, 5), (2, 0, 4), (3, 1, 2)), ((0, 0, 4), (1, 1, 5)),
          ((0, 1, 2), (1, 0, 4), (2, 1, 2))]
# where the crown stands on each of its four beats, and how much of the stone its shade takes
SWAY, STRENGTH = (0, 1, 1, 0), 92
UNDER_LEAVES = (40, 30, 44)


def leaves(frame):
    """Which pixels the crown keeps the sun from on a beat: small leaf shapes, close under the trunk and
    few at the far end, some of them turning out of the way."""
    rng = np.random.default_rng(29)
    left, right, top, foot = DAPPLES
    shade = np.zeros((TALL, WIDE), bool)
    for i in range(150):
        far = rng.random() ** 1.5
        x, y = int(left + far * (right - left)), int(rng.integers(top, foot))
        shape = LEAVES[int(rng.integers(0, 4))]
        if (rng.random() < far * 0.55) or (i % 9 == frame):
            continue

        for down, start, wide in shape:
            shade[y + down, x + start + SWAY[(frame + i % 2) % 4]:][:wide] = True

    return shade


def dapples(frame, stone):
    """The shade of one beat, on the paving's own stone and nothing that lies before it."""
    out = np.zeros((TALL, WIDE, 4))
    left, right, top, foot = DAPPLES
    hit = leaves(frame) & stone
    out[hit] = (*UNDER_LEAVES, STRENGTH)

    return picture_of(out).crop((left, top, right + 8, foot))


def build(stone):
    """`stone` is where the paving is bare, on the screen's rows."""
    for frame in range(4):
        save(dapples(frame, stone), f'dress/is-dapple-{frame}.png')


if __name__ == '__main__':
    build((values_of(stone())[..., 3] > 0) & (values_of(roots())[..., 3] == 0))
