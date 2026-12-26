"""What stirs on the Island, into `assets/backdrops/neak-pean/dress/`: the lake's lapping
where the sanctuary and the horse stand in it, the trees' leaves turning to the light, the lake's light rippling
over the serpents, the door lamp breathing on its frame. They lie exactly on `island-temple`, so build
that and _stone.py first; the offsets this prints are neak-pean-air-island-life.js's.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, save
from np_fit import folded
from np_water_tools import wavy
from np_zone_island import island_shore
from np_zone_island_kit import LIGHT, TALL, picture_of, values_of
from np_zone_island_stone import WATER
from np_zone_island_temple import door_in, sanctuary

# the temple picture's columns before the screen's first
PAD = 16
# where the serpents' coils lie, columns of the screen and rows
COILS, COIL_ROWS = ((156, 214), (258, 322)), (100, 127)
# no leaf of a tree hangs lower
LEAVES_END = 80


def overlay(name, frames):
    """The frames cut to one box; prints where its middle and top stand on the screen."""
    boxes = [frame.getbbox() for frame in frames]
    lefts, tops, rights, feet = zip(*boxes)
    box = (min(lefts), min(tops), max(rights), max(feet))
    for i, frame in enumerate(frames):
        save(frame.crop(box), f'dress/{name}-{i}.png')

    wide = box[2] - box[0]
    print(name, 'x', box[0] - PAD + (wide >> 1), 'y', box[1])


def leaves(values):
    red, leaf, blue = (values[..., i] for i in range(3))
    green = (values[..., 3] > 0) & (leaf > red - 16) & (blue < leaf * 0.72)
    green[LEAVES_END:] = False
    near = sum(np.roll(np.roll(green, dy, 0), dx, 1).astype(int) for dy in (-1, 0, 1) for dx in (-1, 0, 1))

    return green & (near >= 6)


def shimmer(temple):
    """A few little bunches catch the sun on each beat, and the ones before them fall back."""
    values = values_of(temple)
    leaf = leaves(values)
    rows, columns = np.mgrid[0:leaf.shape[0], 0:leaf.shape[1]]
    bunch = ((columns + rows // 2) // 3 * 7 + rows // 2 * 5) % 11
    frames = []
    for beat in range(4):
        out = np.zeros(values.shape)
        for turn, shift in ((beat, (22, 20, 6)), ((beat + 2) % 4, (-14, -10, -4))):
            lit = leaf & (bunch == turn * 2)
            out[lit, :3] = np.clip(values[lit, :3] + shift, 0, 255)
            out[lit, 3] = 255

        frames.append(picture_of(out))

    return frames


def ripple(temple):
    """Nets of light off the water on the stone of the serpents' coils."""
    values = values_of(temple)
    rgb = values[..., :3]
    stone = (values[..., 3] > 0) & (rgb[..., 0] >= rgb[..., 1] - 6) & (rgb @ LIGHT > 110)
    rows, columns = np.mgrid[0:stone.shape[0], 0:stone.shape[1]]
    offset = columns - PAD
    coils = np.zeros(stone.shape, bool)
    for left, right in COILS:
        coils |= (offset >= left) & (offset < right) & (rows >= COIL_ROWS[0]) & (rows < COIL_ROWS[1])

    bend = wavy(stone.shape, 13, 5, 61) * 5
    frames = []
    for beat in range(6):
        wave = np.mod(columns + rows * 2 + bend - beat * 3, 18)
        lit = stone & coils & (wave < 2.5) & (wavy(stone.shape, 9, 3, 62 + beat // 2) > -0.1)
        out = np.zeros(values.shape)
        out[lit] = (255, 252, 222, 110)
        frames.append(picture_of(out))

    return frames


def nets():
    """The same light thrown up from the water under the bridge, on the rings of its two arches and the
    piers between them."""
    seen = Image.open(BACKDROPS / 'dress/is-joins.png').convert('RGBA')
    solid = np.zeros((TALL, seen.width), bool)
    solid[TALL - seen.height:] = values_of(seen)[..., 3] > 0
    rows, columns = np.mgrid[0:TALL, 0:seen.width]
    stone = solid & (columns >= 40) & (columns < 176) & (rows >= 156) & (rows < WATER)

    bend = wavy(stone.shape, 11, 4, 71) * 4
    frames = []
    for beat in range(6):
        wave = np.mod(columns - rows * 2 + bend + beat * 3, 18)
        lit = stone & (wave < 2) & (wavy(stone.shape, 8, 3, 72 + beat // 2) > -0.2)
        out = np.zeros((*stone.shape, 4))
        out[lit] = (232, 255, 236, 74)
        frames.append(picture_of(np.pad(out, ((0, 0), (PAD, 0), (0, 0)))))

    return frames


def lamp():
    """The flame's column and row in the temple's picture."""
    rows, columns = door_in(sanctuary(), PAD)

    return (columns.start + columns.stop) // 2, rows.stop - 5


def door_glow(temple):
    """The lamp's light on the door's frame, three breaths of it."""
    values = values_of(temple)
    x, y = lamp()
    rows, columns = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    away = np.hypot((columns - x) / 1.0, (rows - y + 3) / 1.5)
    frames = []
    for reach, strength in ((5, 46), (8, 66), (11, 84)):
        out = np.zeros(values.shape)
        for share, alpha in ((1.0, strength // 2), (0.62, strength)):
            out[(away < reach * share) & (values[..., 3] > 0)] = (255, 190, 92, alpha)

        out[y - 1, x] = (255, 244, 200, 255)
        out[y - 2 - reach // 6, x] = (255, 208, 110, 230)
        frames.append(picture_of(out))

    return frames


def build():
    temple = Image.open(BACKDROPS / 'island-temple.png').convert('RGBA').crop((0, 0, 416, TALL))
    overlay('is-shore', [folded(island_shore(beat), 24) for beat in range(4)])
    overlay('is-shimmer', shimmer(temple))
    overlay('is-ripple', ripple(temple))
    overlay('is-glow', door_glow(temple))
    overlay('is-nets', nets())


if __name__ == '__main__':
    build()
