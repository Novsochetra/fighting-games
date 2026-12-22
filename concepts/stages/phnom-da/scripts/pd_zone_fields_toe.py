"""The foot of the last bank, where its face has slid into the flood: a toe of loose clods against it, moss
along the water's mark, a root laid bare, and reeds that have taken hold there and bend with the wind."""
import numpy as np

from pd_kit_fields import CLAY, GRASS, ROOT
from pd_kit_matter import noise
from pd_zone_fields_clay import mossed
from pd_zone_fields_dike import dike, toned
from pd_zone_fields_piers import stepped
from pd_zone_fields_tools import blank, picture

# its left end in the world, its first row there, and the walk line over it
WORLD, FIRST, WALK = 1446, 164, 152
WIDE, TALL, HEAD = 66, 36, 12
# the slide's own surface under its first row, column by column: over the washed-out bank's upright end,
# ten columns in, it is as high as the hole
SLOPE = ((0, 35), (4, 28), (8, 16), (12, 10), (22, 9), (30, 11), (38, 16), (48, 22), (57, 27), (66, 34))
# each reed clump: its root's column, how many blades, how tall
REEDS = ((5, 6, 13), (49, 9, 22), (57, 5, 13))


def surface():
    x = np.arange(WIDE)
    clods = np.repeat(stepped(WIDE, 12, -2, 2, (3, 7)), 1)

    return np.round(np.interp(x, *zip(*SLOPE)) + clods * 0.8).astype(int)


def slide():
    """Clods lit along their tops, each a shade darker than the face it lies against, dark at its foot."""
    top = surface()
    rows = np.arange(TALL)[:, None]
    mask = (rows >= top[None]) & (rows < TALL)
    broad = noise((96, 64), (6, 5), 14)[:TALL, :WIDE]
    under = rows - top[None]
    change = np.select([under == 0, under == 1, under < 4], [0.34, 0.18, 0.06], -0.1 - under * 0.006) + broad * 0.16
    out = toned(dike((WORLD, FIRST), (WIDE, TALL), WALK), change)
    out[~mask] = 0
    left = np.pad(mask, ((0, 0), (1, 0)))[:, :-1]
    out[mask & ~left, :3] = CLAY[4]
    for column in range(1, WIDE):
        # the shade of a clod on the lower one at its right
        if top[column] > top[column - 1] + 1:
            out[top[column]:top[column] + 3, column, :3] = CLAY[1]
    out = mossed(out, 22, 16, patches=3)
    for step in range(21):
        row, column = 11 + step // 2 + round(np.sin(step * 0.6)), 24 + step
        if out[row, column, 3]:
            out[row, column, :3] = ROOT[2 if step % 5 else 3]
            out[row + 1, column, :3] = CLAY[0]

    return out


def reeds(out, bend, seed=33):
    """Blades from one root, the tall ones in the middle, straw at their tips, bent right by `bend`."""
    random = np.random.default_rng(seed)
    top = surface()
    for root, count, tall in REEDS:
        for i in range(count):
            side = (i / (count - 1) - 0.5) * 2
            long = int(tall * (1 - 0.4 * abs(side)) * random.uniform(0.8, 1.05))
            for step in range(long):
                share = step / long
                x = round(root + side * 1.8 + side * share ** 1.7 * long * 0.36 + bend * share ** 2 * long / 16)
                y = HEAD + top[root] + 2 - step
                if 0 <= x < WIDE and 0 <= y < HEAD + TALL:
                    out[y, x] = (*GRASS[int(np.clip(round(1.2 + share * (4.4 if i % 2 else 2.6)), 1, 6))].astype(int), 255)

    return out


def toe(bend):
    return picture(reeds(np.concatenate([blank(WIDE, HEAD), slide()]), bend))


def toe_pieces():
    return {f'fields-toe-{i}': toe(bend) for i, bend in enumerate((0, 1.6, 3.2))}
