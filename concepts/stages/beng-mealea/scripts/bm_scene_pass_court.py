"""The court outside, as it is seen through a door, a hole or a window of the dark gallery: brightest at the
top where the sky is, a pillar that leans, a root over the wall, leaves in the opening's corners and the
grass on what fell. A few values of the same aqua, all of them under the shafts' own white."""
import numpy as np

from bm_kit_matter import noise, ramp

# from the leaves right before the opening to the open air
AIR = ramp('#24505a', '#33676e', '#4a8286', '#6a9d9b', '#8db8b0', '#b0d0c3', '#d0e3d3')
LEAF_SHAPE = (((0, 0), 5, 2), ((4, 2), 4, 2), ((-4, 1), 4, 2), ((1, 4), 3, 2), ((7, -1), 3, 2), ((-7, -2), 3, 1))


def blob(tones, x, y, wide, tall, tone):
    rows, columns = np.indices(tones.shape)
    tones[((columns - x) / wide) ** 2 + ((rows - y) / tall) ** 2 <= 1.05] = tone


def leaves(tones, spots, tone, seed):
    """Clusters of leaves, each leaf a flat stroke, a few lit on their upper side."""
    random = np.random.default_rng(seed)
    for x, y in spots:
        for (across, down), wide, tall in LEAF_SHAPE:
            left, top = x + across + random.integers(-1, 2), y + down + random.integers(-1, 2)
            blob(tones, left, top, wide * random.uniform(0.7, 1.1), tall, tone)
            blob(tones, left - 1, top - 1, wide * 0.45, 0.7, tone + 1)


def pillar(tones, foot, top, lean, wide=9):
    """A square pillar of the court, its left face in the light, two bands round it and its head gone."""
    x, last = foot
    for y in range(top, last):
        left = round(x + (last - y) * lean)
        broken = top + (left % 5) - 1
        for i in range(wide):
            if 0 <= left + i < tones.shape[1] and 0 <= y < tones.shape[0] and y >= broken + (i * 7 % 5):
                tones[y, left + i] = 4.6 if i < 2 else 3.4 if i < wide - 3 else 2.3

        if (y - top) in (9, 10, 15):
            tones[y, max(0, left - 1):max(0, left + wide + 1)] = 4.6 if (y - top) == 9 else 2.2


def trunk(tones, x, wide, seed, tone=2.2):
    """A tree a little way off, its roots spread on the ground."""
    height = tones.shape[0]
    bend = 2.6 * noise((height, 16), (28, 16), seed)[0]
    for y in range(height):
        half = wide / 2 + max(0, y - height * 0.72) ** 1.35 * 0.09
        left, right = round(x + bend[y] - half), round(x + bend[y] + half)
        tones[y, max(0, left):max(0, right)] = tone
        if left >= 0 and left < tones.shape[1]:
            tones[y, left:min(tones.shape[1], left + max(1, round(half * 0.5)))] = tone + 1


def court(width, height, seed=1, foot=(0.5, 0.95), lean=0.16, tree=0.14, top_leaves=((0.02, 0.0), (0.95, 0.03))):
    """Tones on AIR: `foot` is where the pillar stands and `tree` where the trunk does, shares of the opening."""
    y, x = np.mgrid[0:height, 0:width].astype(float)
    haze = noise((width, height), (13, 9), seed)
    tones = 5.6 - 2.1 * (y / height) ** 0.8 + 0.45 * haze
    # crowns far off, then the ground: fallen stones with the light on them
    far = 0.34 * height + 4 * noise((max(width, 16), 16), (9, 16), seed + 1)[0][:width]
    tones[(y > far[None]) & (y < height * 0.62)] -= 0.9
    nearer = 0.5 * height + 5 * noise((max(width, 16), 16), (6, 16), seed + 7)[0][:width]
    tones[(y > nearer[None]) & (y < height * 0.8)] -= 0.8
    if tree is not None:
        trunk(tones, tree * width, max(5, width * 0.2), seed + 2, 1.9)

    if foot is not None:
        pillar(tones, (round(foot[0] * width), round(foot[1] * height)), round(height * 0.24), lean, max(7, min(10, width // 3)))

    ground = height * 0.86 + 2.4 * noise((max(width, 16), 16), (7, 16), seed + 3)[0][:width]
    fallen = y > ground[None]
    tones[fallen] = np.where(y - ground[None] < 1.2, 4.6, 2.7 + 0.8 * haze)[fallen]
    leaves(tones, [(round(left * width), round(top * height)) for left, top in top_leaves], 1.1, seed + 4)

    return tones


def view(width, height, **look):
    return AIR[np.clip(court(width, height, **look).round().astype(int), 0, len(AIR) - 1)]
