"""The Gallop's morning: the painted sky `np-sky-baray` under one warm wash that is thickest at the
horizon, so its clouds keep one lighter top and nothing in it is white (`notes/taste.md`), and what
stands still before those clouds, the sun's glare and the far woods."""
import numpy as np
from PIL import Image

from np_fit import folded
from np_layers_water_kit import TALL, rgb
from np_layers_water_shore import GALLOP_HORIZON, far_shore, pixels_of

WIDE = 400
# how much of the painter's light and dark is left once the haze lies before the clouds
CLEAR = 0.68
# the wash by row: what the painting is multiplied with at the top of the screen, at the clouds' tops
# and on the horizon
WASH = [(0, (0.70, 0.71, 0.65)), (34, (0.80, 0.775, 0.66)), (74, (0.90, 0.81, 0.65)), (95, (0.95, 0.83, 0.62))]
# so near the haze's own tone that no crown over them reads as a roof
WOODS = ('#9ca891', '#b2b498')
# where they stand on the horizon: first column, first column of the painting, how long; the painting's own
# quiet stretches, one or two palms over each
STANDS = [(0, 40, 70), (176, 150, 96), (372, 200, 96)]
# how many rows higher the woods may be with each column in from their ends
RISE = 0.42
# a crown whose stem is lost at this size: its columns, and the row the hills under it reach
LOST = (slice(33, 39), 90)
GLARE = '#f3dfb4'
SUN = (88, 22)


def washed(picture):
    """Rows of the painted sky in the morning's haze."""
    rows, tones = zip(*WASH)
    at = np.arange(len(picture))
    wash = np.stack([np.interp(at, rows, [tone[channel] for tone in tones]) for channel in range(3)], axis=1)
    level = picture.mean(axis=1, keepdims=True)

    return (level + (picture - level) * CLEAR) * wash[:, None]


def painted_sky():
    return washed(pixels_of('sky-baray', WIDE)[116 - GALLOP_HORIZON:116])


def gallop_sky():
    """The clouds over the raft, for drifting: the painted sky and then its mirror, so its ends meet."""
    sky = painted_sky()
    both = np.concatenate([sky, sky[:, ::-1]], axis=1).round().astype(np.uint8)

    return folded(Image.fromarray(both).convert('RGBA'), 26)


def gallop_woods(plate):
    """They run out to nothing on the water at both ends of each stand."""
    bare = np.full_like(plate, -1.0)
    far_shore(bare, GALLOP_HORIZON, STANDS, WOODS)
    for at, _, wide in STANDS:
        for x in range(wide):
            high = 1 + int(min(x if at else wide, wide - 1 - x) * RISE)
            bare[:GALLOP_HORIZON - high, at + x] = -1

    columns, row = LOST
    bare[:row, columns] = -1
    grown = bare[..., 0] >= 0
    plate[grown] = bare[grown]


def gallop_shore():
    """The glare goes out in steps too small to show an edge."""
    height, width = GALLOP_HORIZON, 472
    yy, xx = np.mgrid[:height, :width]
    across, down = xx - SUN[0], (yy - SUN[1]) * 1.3
    turn = np.arctan2(down, across)
    far = np.hypot(across, down) / (98 + 9 * np.sin(turn * 3 + 1) + 5 * np.sin(turn * 7))
    glare = np.zeros((height, width, 4), np.uint8)
    glare[..., :3] = rgb(GLARE)
    glare[..., 3] = np.ceil(np.clip(1.1 - far, 0, 1) * 9) * 8

    woods = np.full((TALL, width, 3), -1.0)
    gallop_woods(woods)
    trees = woods[:height, :, 0] >= 0
    glare[trees] = np.concatenate([woods[:height][trees], np.full((trees.sum(), 1), 255)], axis=1)

    return Image.fromarray(glare)


if __name__ == '__main__':
    from np_art import save

    save(gallop_sky(), 'gallop-sky.png')
    save(gallop_shore(), 'gallop-shore.png')
