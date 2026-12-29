"""What he sees in the long folds halfway down the fall, each for a heartbeat: a grotto with a pool and
light behind its columns, a pocket of amber crystals, bowls of drip stone that run over, mint crystals.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_rides_fall_hollows.py look.png   (a look at it alone)
"""
import sys

import numpy as np
from PIL import Image

from pb_kit_cave_matter import noise
from pb_layers_cave_kit import read
from pb_rides_fall_ledges import hung_off, ledge, shade_of, spill

# the grotto and the pocket: from column, to column, first row, last row
GROTTO = (22, 178, 284, 372)
POCKET = (402, 500, 404, 462)
MINT = np.array([(0x0c, 0x22, 0x2e), (0x12, 0x36, 0x42), (0x1f, 0x52, 0x5a), (0x3a, 0x7c, 0x78), (0x72, 0xb4, 0xa0), (0xb8, 0xe2, 0xc4)])
AMBER = np.array([(0x12, 0x1e, 0x28), (0x26, 0x28, 0x2c), (0x4a, 0x30, 0x26), (0x86, 0x4a, 0x24), (0xc8, 0x78, 0x2c), (0xf0, 0xb0, 0x50)])
RIM, UNDER = (0xd8, 0xd8, 0xae), (0x10, 0x2c, 0x38)
# pieces of the paintings: the sheet, its width, and the piece's box on it
PIECES = {
    'column': ('columns', 543, (7, 6, 75, 172)),
    'twisted': ('columns', 543, (138, 6, 190, 172)),
    'spires': ('columns', 543, (191, 48, 270, 172)),
    'pool': ('rimstone', 543, (388, 108, 532, 142)),
    'bowl': ('rimstone', 543, (150, 86, 214, 142)),
    'small bowl': ('rimstone', 543, (78, 100, 134, 142)),
    'mint': ('crystals', 418, (94, 68, 142, 154)),
    'little mint': ('crystals', 418, (250, 98, 294, 154)),
    'amber': ('crystals', 418, (49, 100, 87, 154)),
    'cream': ('crystals', 418, (152, 92, 196, 154)),
    'hung amber': ('crystals', 418, (302, 84, 346, 142)),
}


def piece(name, share=1, tint=(1, 1, 1), add=(0, 0, 0)):
    sheet, wide, box = PIECES[name]
    part = read(sheet, wide, keyed=True, colours=40).crop(box)
    if share != 1:
        part = part.resize((round(part.width * share), round(part.height * share)), Image.Resampling.NEAREST)
    values = np.asarray(part).copy().astype(float)
    values[..., :3] = values[..., :3] * tint + np.array(add) * (values[..., 3:] > 0)

    return values.clip(0, 255).astype(np.uint8)


def put(picture, part, left, foot, within=None):
    """A piece with its foot on a row, and only where `within` lets it show."""
    top = foot - part.shape[0]
    shown = part[..., 3] > 0
    if within is not None:
        shown = shown & within[top:foot, left:left + part.shape[1]]
    picture[top:foot, left:left + part.shape[1]][shown] = part[shown]


def mouth(shape, box, seed):
    """A hollow's ragged arch over a level floor."""
    left, right, top, foot = box
    ys, xs = np.mgrid[0:shape[0], 0:shape[1]]
    across = (xs - (left + right) / 2) / ((right - left) / 2)
    ragged = noise(shape[::-1], (9, 40), seed) * 0.13
    high = top + (foot - top) * (np.abs(across) ** 3.2) * 0.9 + np.abs(noise(shape[::-1], (7, 400), seed + 1)) * 13

    return (np.abs(across) + ragged < 1) & (ys >= high) & (ys < foot)


def shifted(mask, down, right):
    return np.roll(np.roll(mask, down, 0), right, 1)


def hollowed(picture, box, inks, seed):
    """Dark at its edge and lit deep in, and the folds around it take a rim of that light."""
    left, right, top, foot = box
    shape = picture.shape[:2]
    open_ = mouth(shape, box, seed)
    ys, xs = np.mgrid[0:shape[0], 0:shape[1]]
    away = np.hypot((xs - (left + right) / 2) / (right - left) * 2, (ys - foot + (foot - top) * 0.36) / (foot - top) * 1.5)
    step = (4.9 - away * 4.6 + noise(shape[::-1], (3, 26), seed + 2) * 0.55).clip(0, 5).astype(int)
    picture[open_, :3] = inks[step[open_]]

    for far in (1, 2, 3):
        brow = open_ & ~shifted(open_, far, 0)
        picture[brow, :3] = UNDER
    over = ~open_ & (shifted(open_, -1, 0) | shifted(open_, -2, 0))
    picture[over, :3] = RIM
    side = ~open_ & shifted(open_, 0, 1) & (ys > top + 12)
    picture[side, :3] = (picture[side, :3] * 0.5 + np.array(inks[4]) * 0.5).astype(np.uint8)

    return open_


def grotto(picture):
    left, right, top, foot = GROTTO
    open_ = hollowed(picture, GROTTO, MINT, 401)
    far = dict(tint=(0.42, 0.62, 0.62), add=(4, 22, 26))
    put(picture, piece('spires', 0.5, **far), 84, foot - 8, open_)
    put(picture, piece('column', 0.5, **far), 52, foot - 6, open_)
    near = dict(tint=(0.8, 0.86, 0.84))
    put(picture, piece('twisted', 0.5, **near), 128, foot, open_)
    ledge(picture, left - 2, left + 14, foot, 5, 8)
    ledge(picture, right - 14, right + 2, foot, 6, 8)
    pool = hung_off(piece('pool', 1, **near), 7, 12)
    shade_of(picture, pool, 28, foot + 18)
    put(picture, pool, 28, foot + 18)
    spill(picture, 31, foot - 8, foot + 78)


def pocket(picture):
    left, right, top, foot = POCKET
    open_ = hollowed(picture, POCKET, AMBER, 433)
    put(picture, piece('hung amber', 0.6), 456, top + 38, open_)
    put(picture, piece('cream', 0.5, (1, 0.8, 0.6)), 418, foot, open_)
    ledge(picture, left, right, foot, 11)
    put(picture, piece('amber', 1), 434, foot + 4)
    put(picture, piece('amber', 0.6), 468, foot + 3)


def bowls(picture):
    """Two bowls down the right face, the upper one running over into the lower."""
    dim = dict(tint=(0.82, 0.88, 0.86))
    for name, left, foot in (('bowl', 420, 306), ('small bowl', 384, 366)):
        part = hung_off(piece(name, 1, **dim), left, 16)
        shade_of(picture, part, left, foot)
        put(picture, part, left, foot)
    spill(picture, 422, 268, 330)
    spill(picture, 388, 346, 398)


def hollows(picture):
    """Laid on the finished wall, before what hangs over it."""
    bowls(picture)
    grotto(picture)
    pocket(picture)
    ledge(picture, 98, 182, 505, 21, 9)
    for name, share, left, foot in (('mint', 0.75, 126, 506), ('little mint', 0.75, 104, 510), ('little mint', 0.5, 158, 508)):
        put(picture, piece(name, share, (0.9, 0.95, 0.95)), left, foot)

    return picture


if __name__ == '__main__':
    from pb_rides_fall_wall import wall
    from pb_rides_matter import painted

    look = hollows(np.asarray(painted(wall()[0])).copy())
    Image.fromarray(look).crop((0, 230, 624, 560)).resize((1248, 660), 0).save(sys.argv[1])
