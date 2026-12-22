"""The wall behind the sunk court that the blind door is set in, and the walled-up window of the last wall."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise
from pd_zone_terraces_blind import TALL as DOOR_TALL, WIDE as DOOR_WIDE, blind_door
from pd_zone_terraces_openings import broken
from pd_zone_terraces_stone import BACK, WARM_STONE, Slab, toward
from pd_kit_terrace import MOSS
from pd_zone_terraces_wall import GOLD, GROUND, Wall, shifted, small_matter
from pd_zone_terraces_weather import moss, stains

# the door's left edge in the wall
DOOR_AT = 44
DADO = 26


def dado(width, height, solid):
    """A moulded sandstone base along the wall's foot, where the fighters stand against it."""
    slab = Slab(width, DADO, 52, grain=0.1)
    slab.course(0, width, 0, 4, (20, 32), 3.8).course(0, width, 4, 15, (24, 40), 3.0).course(0, width, 19, 7, (18, 30), 3.3).shade(4, 2, 1.1)
    base = np.zeros((height, width, 4), np.uint8)
    base[height - DADO:] = np.asarray(slab.picture(ramp=WARM_STONE))
    tall = solid.sum(0)
    ends = np.flatnonzero(tall >= DADO + 6)
    base[:, :ends.min()] = base[:, ends.max() + 1:] = 0
    base[height - DADO:, ends.min(), :3] = np.minimum(base[height - DADO:, ends.min(), :3].astype(int) + 36, 240)
    base[height - DADO:, ends.max(), :3] //= 2

    return base


WALL_WIDE, WALL_TALL = 188, 100
# the court has settled under the door: its plinth goes this much deeper than the paving beside it
SETTLED = 8


def footing(width, tall=SETTLED):
    """The plinth's lowest course, bared where the paving went down: green at the line the rain stands to."""
    slab = Slab(width, tall, 57, grain=0.12)
    slab.course(0, width, 0, tall, (17, 29), 3.4)
    pixels = np.asarray(slab.picture(ramp=WARM_STONE)).astype(float)
    wet = np.array((58, 58, 42))
    for row, share in ((1, 0.18), (2, 0.42), (3, 0.5), (4, 0.5), (5, 0.5), (6, 0.55), (7, 0.7)):
        pixels[row, :, :3] += (wet - pixels[row, :, :3]) * share

    return Image.fromarray(pixels.round().astype(np.uint8))


def ledge(wall, x, half=4):
    """The nearest place to `x` that is level for `half` px each side, and how high it stands."""
    tall = wall.solid.sum(0)
    level = [at for at in range(half, wall.width - half) if np.ptp(tall[at - half:at + half + 1]) == 0]
    at = min(level, key=lambda spot: abs(spot - x))

    return at, int(tall[at])


# how many rows over the court the door and its wall lie in shade, over how many more it comes on, and what is left there
# of their red, green and blue: olive grey, so that a raider in sand or in bare skin stands clear of it
SHADED, SOFT = 26, 9
SHADE = (0.4, 0.45, 0.44)


def shaded_foot(picture):
    """Its lowest rows, where the fighters stand, wet and in the shade of what stands about the court."""
    pixels = np.asarray(picture).astype(float).copy()
    rows = np.arange(pixels.shape[0])[:, None, None]
    share = np.interp(rows, (WALL_TALL - SHADED - SOFT, WALL_TALL - SHADED, WALL_TALL), (0, 0.8, 1))
    pixels[..., :3] += (pixels[..., :3] * SHADE - pixels[..., :3]) * np.round(share * 10) / 10

    return Image.fromarray(pixels.round().astype(np.uint8))


def shrine_wall():
    """The wall behind the sunk court: brick broken down in steps on both sides of the blind door, high at
    its shoulders so that the door is set in it, cooler than the terraces' own, on a sandstone base so that
    red cloth reads against it."""
    wall = Wall(0, WALL_WIDE, [(-99, 92)], foot=0, seed=33)
    wall.solid &= wall.row < GROUND
    line = np.interp(wall.x, (0, 14, 26, 38, 46, 122, 132, 144, 158, 174, 188), (8, 17, 34, 56, 74, 66, 58, 44, 34, 15, 7))
    line = line + noise((192, 16), (11, 8), 8)[0][:wall.width][None] * 7
    broken(wall, GROUND - wall.row > line, 0.5)
    stains(wall, [(18, 24, 8, 20), (34, 48, 8, 26), (136, 44, 10, 30), (160, 26, 8, 20)])
    edge = wall.solid & ~shifted(wall.solid, (0, 1))
    wall.lay(edge, np.full(edge.shape, 2.4), GOLD, 0.5)
    tops = [ledge(wall, x) for x in (6, 24, 36, 130, 148, 172)]
    moss(wall, [(x, rise, 3 + i % 3, 4 + i % 4) for i, (x, rise) in enumerate(tops)])
    wall.rgb = toward(np.dstack([wall.rgb, wall.rgb[..., 0]]), BACK, 0.4)[..., :3]

    picture = wall.picture()
    out = Image.new('RGBA', (WALL_WIDE, WALL_TALL))
    out.alpha_composite(picture.crop((0, picture.height - WALL_TALL, WALL_WIDE, picture.height)))
    solid = np.asarray(out)[..., 3] > 0
    out.alpha_composite(Image.fromarray(dado(WALL_WIDE, WALL_TALL, solid)))
    out.alpha_composite(blind_door(), (DOOR_AT, WALL_TALL - DOOR_TALL))
    whole = Image.new('RGBA', (WALL_WIDE, WALL_TALL + SETTLED))
    whole.alpha_composite(out)
    whole.alpha_composite(footing(DOOR_WIDE), (DOOR_AT, WALL_TALL))

    return shaded_foot(whole)


def walled_up(wide=28, tall=44):
    """The window in the last wall, walled up long ago: a plain sandstone surround, and in it small brick
    set back in its shade, three of them pushed out and a tuft grown in the hole."""
    slab = Slab(wide, tall, 61, grain=0.12)
    slab.course(0, wide, 0, 5, (14, 20), 4.0)
    slab.block(0, 5, 4, tall - 10, 3.8).block(wide - 4, 5, 4, tall - 10, 3.0)
    slab.course(0, wide, tall - 5, 5, (12, 18), 3.6)
    picture = np.asarray(slab.picture(((5, 0, 5, 2),), ramp=WARM_STONE)).astype(float)
    inside = np.s_[5:tall - 5, 4:wide - 4]
    brick = small_matter(9)['tile'][20:20 + tall - 10, 31:31 + wide - 8].astype(float)
    rows, columns = np.mgrid[0:brick.shape[0], 0:brick.shape[1]]
    shade = np.clip(np.maximum(1 - rows / 7, 1 - columns / 4) * 0.55, 0.12, 0.55)
    picture[inside][..., :3] = brick + (np.array((40, 22, 22)) - brick) * shade[..., None]
    picture[inside][..., 3] = 255
    hole = np.s_[24:28, 13:21]
    picture[hole][..., :3] = np.array((34, 18, 18))
    picture[27, 12:22, :3] = (150, 92, 66)
    for x, up, tone in ((13, 5, 2), (15, 8, 3), (16, 6, 4), (18, 7, 3), (20, 4, 2)):
        lean = np.sign(x - 16)
        for step in range(up):
            picture[27 - step, x + lean * (step // 3), :3] = MOSS[tone - (step == 0)]
    solid = picture[..., 3] > 0
    gilt = solid & ~np.roll(solid, 1, axis=1) | (np.arange(tall)[:, None] == 0)
    picture[gilt, :3] += (GOLD[-1] - picture[gilt, :3]) * 0.5

    return Image.fromarray(np.clip(picture, 0, 255).round().astype(np.uint8))


DOOR = {'shrine-wall': shrine_wall}
