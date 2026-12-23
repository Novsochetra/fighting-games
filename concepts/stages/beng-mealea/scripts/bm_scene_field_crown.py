"""The great tree's boughs and its crown: leaves in clumps on every bough's end, lit from the upper left, with
gaps the gold air shows through. Drawn as light, 0 to 1."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_field_ferns import creeper
from bm_scene_field_leaves import clump
from bm_scene_field_roots import limb

CROWN = ramp('#143a33', '#1b4a36', '#265a38', '#3b6c34', '#587f2e', '#80982f', '#adb23b', '#d9cb59')


def boughs(size, ways, seed):
    """`ways`: each bough as (x, y, half its width) from the trunk out to its thin end."""
    width, height = size
    light = np.full((height, width), np.nan)
    for i, way in enumerate(ways):
        limb(light, way, seed + i, 0.58, contrast=0.4, grain=0.12, ink=0.06)

    return light


def leaves(size, masses, gaps, seed, day=None, distant=False):
    """`masses`: (x, y, half its width, half its height), the hindmost first; `gaps` are left open the same way.
    `day` is how light they are in all, a `distant` tree has smaller leaves and no creepers."""
    width, height = size

    def is_open(x, y):
        return any(((x - at) / wide) ** 2 + ((y - row) / tall) ** 2 < 1 for at, row, wide, tall in gaps)

    random = np.random.default_rng(seed)
    light = np.full((height, width), np.nan)
    radius, thick = ((3.6, 6.6), 6) if distant else ((3.4, 6.4), 9)
    for x0, y0, wide, tall in masses:
        count = int(wide * tall / thick)
        turn, far = random.uniform(0, 2 * np.pi, count), np.sqrt(random.uniform(0, 1, count))
        across, down = np.cos(turn) * far, np.sin(turn) * far
        lit = -(across * 0.5 + down * 0.8)
        # the day comes from the left, so the masses on the right stand in the others' shade
        lift = day or 0.42 - 0.16 * x0 / width
        # low ones first, so the lit leaves over them lap onto their shade
        for i in np.argsort(lit + random.uniform(-0.3, 0.3, count)):
            x, y = x0 + across[i] * wide, y0 + down[i] * tall
            if not is_open(x, y):
                tone = lift + 0.3 * lit[i] + random.uniform(-0.06, 0.08)
                clump(light, (x, y, random.uniform(*radius), tone), random, 0.24)

    return sprigs(light, random, 0 if distant else 0.03)


def sprigs(light, random, creepers):
    """Loose leaves and, wide apart, a creeper that hang from its underside, so no edge of it is one line."""
    height, width = light.shape
    foot = [rows[-1] if len(rows := np.flatnonzero(~np.isnan(light[:, x]))) else -1 for x in range(width)]
    for x in range(3, width - 4):
        if not 0 < foot[x] < height - 30:
            continue

        if random.random() < creepers:
            creeper(light, x, foot[x], int(random.integers(9, 26)), x, 0.36)
        elif random.random() < 0.2:
            row = foot[x] + 1
            light[row, x - 1:x + 2] = (0.4, 0.28, 0.16)
            light[row + 1, x + (x % 2)] = 0.22

    return light
