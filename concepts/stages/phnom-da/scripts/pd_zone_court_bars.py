"""Bars of low cloud across the court's gold break, torn into long lying scraps with the sun behind
them, so the bright sky never ends on the edge of what stands before it (the raiders' shear legs and
their stay)."""
import numpy as np

# from the thin edge of a scrap to the shade in its thick, and the light along under it
TONES = ((244, 208, 134), (234, 184, 100), (222, 162, 84), (202, 142, 86))
UNDER = (255, 241, 200)
# how thick the noise is before there is a scrap, and before each darker tone
LEVELS = (0.0, 0.05, 0.12, 0.21)
# [how wide, how tall, how much it counts]
OCTAVES = ((46, 5.5, 1.0), (17, 2.8, 0.5), (6, 1.5, 0.26))
# rows from clear to thick to clear again, and the columns they thin out over, to the right
ROWS, ROW_SHARE = (66, 74, 90, 104, 112), (0, 1, 0.72, 1, 0)
COLUMNS, COLUMN_SHARE = (0, 150, 220, 290), (1, 0.9, 0.55, 0)
# they lie as the storm over them does, a row lower every so many columns
FALL = 24
# darker than this is cloud, and so few pixels of it are none
CLOUD, CRUMB = 200, 16
# nor is a flat bar one or two rows tall, up to so many
BAR = 48


def lattice(shape, scale, rng):
    """Smooth noise from -1 to 1, its lumps `scale` (wide, tall) pixels."""
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]].astype(float)
    down, across = (rows - columns / FALL) / scale[1] + 40, columns / scale[0]
    grid = rng.uniform(-1, 1, (256, 128))
    y, x = np.floor(down).astype(int), np.floor(across).astype(int)
    fy, fx = (part * part * (3 - 2 * part) for part in (down - y, across - x))
    top = grid[y, x] * (1 - fx) + grid[y, x + 1] * fx
    foot = grid[y + 1, x] * (1 - fx) + grid[y + 1, x + 1] * fx

    return top * (1 - fy) + foot * fy


def thickness(shape, seed):
    rng = np.random.default_rng(seed)
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]].astype(float)
    cloud = sum(lattice(shape, (wide, tall), rng) * share for wide, tall, share in OCTAVES)
    there = np.interp(rows - columns / FALL, ROWS, ROW_SHARE) * np.interp(columns, COLUMNS, COLUMN_SHARE)

    return cloud * 0.6 - 0.62 + there * 0.55


def speck_at(cloud, start):
    """Every pixel of the cloud that hangs together with the one at `start`, taken off `cloud`."""
    speck, waiting = [], [start]
    cloud[start] = False
    while waiting:
        row, column = waiting.pop()
        speck.append((row, column))
        for at in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= at[0] < cloud.shape[0] and 0 <= at[1] < cloud.shape[1] and cloud[at]:
                cloud[at] = False
                waiting.append(at)

    return speck


def is_crumb(speck):
    rows = [row for row, _ in speck]
    column = np.mean([column for _, column in speck])
    small = len(speck) <= CRUMB or (max(rows) - min(rows) < 2 and len(speck) <= BAR)

    return small and ROWS[0] - 6 < np.mean(rows) < ROWS[-1] and column < COLUMNS[-1]


def crumbs_gone(sky):
    """A speck of cloud a few pixels big reads as a mark on the picture, not as sky."""
    cloud = sky[..., :3] @ np.array([0.3, 0.59, 0.11]) < CLOUD
    left = cloud.copy()
    for start in zip(*(part.tolist() for part in np.nonzero(cloud))):
        speck = speck_at(left, start) if left[start] else []
        if speck and is_crumb(speck):
            rows, columns = zip(*speck)
            near = np.s_[min(rows) - 2:max(rows) + 3, max(0, min(columns) - 2):max(columns) + 3]
            sky[rows, columns, :3] = np.median(sky[near][~cloud[near]][:, :3], axis=0)


def bars(sky, seed=5):
    """Only over the break itself: the clouds over it and on the horizon stay as they are painted."""
    thick = thickness(sky.shape[:2], seed)
    light = sky[..., :3] @ np.array([0.3, 0.59, 0.11])
    open_sky = light > 196
    for level, tone in zip(LEVELS, TONES):
        sky[open_sky & (thick > level), :3] = tone

    scrap = open_sky & (thick > LEVELS[1])
    lit = np.roll(scrap, 1, axis=0) & ~scrap & open_sky & (thick < LEVELS[0])
    sky[lit, :3] = UNDER
    crumbs_gone(sky)
