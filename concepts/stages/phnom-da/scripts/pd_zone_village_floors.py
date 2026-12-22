"""The floors that are not the kit's sawn boards: split bamboo over the yard, and the landing's old dark
planks, one of them gone and one patched. Each lies over the rim of its deck, its first row walked on."""
import numpy as np

from pd_kit_village import top
from pd_zone_village_matter import INK, blank, box
from pd_zone_village_posts import OLD

WALK = 16
RIM = 7
# the wet dark the boards have under them, and the flood seen through a gap
GAP = [(26, 24, 30), (62, 82, 92), (92, 114, 122)]
FRESH = [(222, 206, 172), (190, 168, 132), (170, 146, 112), (150, 126, 96), (116, 94, 74), (76, 60, 52)]


def cane_floor(width, seed):
    """Canes laid side by side and cut off level, their round ends seen, one long cane tied along under them."""
    rng = np.random.default_rng(seed)
    canvas = blank(width, RIM)
    x = 0
    while x < width:
        wide = min(int(rng.choice([3, 3, 4])), width - x)
        own = int(rng.choice([0, 0, 0, 1, -1]))
        for across in range(wide):
            lit = (1, 0, -1, -2)[across] + own
            for row, level in enumerate((5, 4, 3, 2)):
                canvas[row, x + across] = (*OLD[int(np.clip(level + lit, 0, 5))], 255)
        # a split here and there, where the end has opened
        if rng.random() < 0.4 and wide > 2:
            canvas[2:4, x + 1] = (*OLD[0], 255)
        canvas[1:4, x + wide - 1] = (*OLD[0], 255)
        x += wide
    for x in range(width):
        ring = (x + seed) % 13
        canvas[4, x] = (*OLD[4 if ring != 0 else 1], 255)
        canvas[5, x] = (*OLD[2 if ring != 0 else 0], 255)
    for x in range(6, width - 3, 15):
        for row in range(3, 6):
            box(canvas, x, row, x + 2, row + 1, OLD[3 if row % 2 else 1])
    box(canvas, 0, 6, width, 7, INK)

    return canvas


def old_floor(width, seed, gap, patch):
    """The kit's boards a third darker and wet, the one at `gap` broken away, a new one nailed on at `patch`."""
    canvas = top(width, seed)[WALK:WALK + RIM].copy()
    canvas[..., :3] = (canvas[..., :3] * np.array((0.66, 0.68, 0.72))).round()
    canvas[0, :, :3] = np.minimum(canvas[0, :, :3] * 1.18, 255).round()

    box(canvas, gap, 0, gap + 6, 6, GAP[0])
    box(canvas, gap + 1, 3, gap + 5, 5, GAP[1])
    box(canvas, gap + 2, 4, gap + 4, 5, GAP[2])
    for x, deep in ((gap, 3), (gap + 1, 1), (gap + 5, 2)):
        box(canvas, x, 0, x + 1, deep, (112, 98, 84))

    for row, colour in enumerate(FRESH):
        box(canvas, patch, row, patch + 13, row + 1, colour)
    for x in (patch - 1, patch + 13):
        box(canvas, x, 0, x + 1, 6, INK)
    for x in (patch + 2, patch + 10):
        canvas[2, x] = (*INK, 255)

    return canvas


FLOORS = {
    'floor-cane-48': lambda: cane_floor(48, 4),
    'floor-cane-32': lambda: cane_floor(32, 9),
    'floor-old-48': lambda: old_floor(48, 131, 34, 9),
    'floor-old-64': lambda: old_floor(64, 137, 18, 40),
}
