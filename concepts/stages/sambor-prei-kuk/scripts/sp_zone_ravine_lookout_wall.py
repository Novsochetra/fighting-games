"""The rock the raiders' fire bowl on the Ravine's lookout stands in (`dress/ra-lookout-wall.png`): blocks heaped up on
both sides of it under the straw of their shelf, down to the step at its left. The shade is each stone's own, so it
gives way along the joints, and the fire lies on the sides that look at it.
"""
import numpy as np

from sp_dress_kit import folded
from sp_layers_west_kit import image, rgba
from sp_zone_ravine_hems import block

WIDE, TALL = 72, 57
# the fire, in the picture
FLAME = (28, 13)
COOL, AMBER = np.array([20, 46, 60], float), np.array([232, 158, 80], float)
# (stone, x, foot row, light, turned, upside down), the farthest first
STONES = [
    ('hump', 6, 57, 0.78, False, False), ('nub', 5, 57, 0.86, True, False),
    ('low', 1, 41, 0.76, True, False), ('chip', 9, 27, 0.74, False, False), ('nub', 3, 15, 0.7, True, True),
    ('wedge', 12, 16, 0.62, False, True), ('nub', 16, 41, 0.86, True, False), ('nub', 5, 29, 0.84, False, False),
    ('chip', 38, 15, 0.62, True, True), ('nub', 33, 14, 0.66, False, True), ('low', 33, 41, 0.72, False, False),
    ('chip', 40, 28, 0.74, True, False), ('nub', 34, 27, 0.7, True, False), ('nub', 50, 41, 0.86, False, False),
]


def shaded(one, spot, over):
    """darker the further it is from the fire; the ones out at the left have the sun on them"""
    left, top = spot
    rows, columns = np.indices(one.shape[:2])
    x, y = columns + left - FLAME[0], rows + top - FLAME[1]
    middle = np.hypot(x.mean() / 1.2, y.mean())
    share = np.clip((middle - 8) / 30, 0, 1) * (0.5 if over else 0.14 if x.mean() < -14 else 0.4)
    one[..., :3] = one[..., :3] * (1 - share) + COOL * share

    # on its upper face and the side toward the bowl alone
    near = np.floor(np.clip(1.15 - np.hypot(x / 1.3, y) / 26, 0, 1) * 5) / 5 * 0.44
    bright = one[..., :3].mean(axis=2) > 44
    near = np.where(bright, near, near * 0.3)[..., None]
    one[..., :3] = one[..., :3] * (1 - near) + AMBER * near

    return one


def lookout_wall():
    values = np.zeros((TALL, WIDE, 4), float)
    for i, (name, x, foot, light, over, hanging) in enumerate(STONES):
        one = rgba(block(name, light, over, hanging, i + 3))
        top, left = foot - one.shape[0], x
        one = one[max(0, -top):, max(0, -left):WIDE - left]
        spot = max(0, left), max(0, top)
        one = shaded(one, spot, hanging)
        part = values[spot[1]:spot[1] + one.shape[0], spot[0]:spot[0] + one.shape[1]]
        part[one[..., 3] > 0] = one[one[..., 3] > 0]

    return folded(image(values), 24)


def build():
    return {'ra-lookout-wall': lookout_wall()}
