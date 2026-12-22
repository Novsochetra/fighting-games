"""The farmers' houses among the paddies, drawn flat from the side at the game's pixel, no two alike: a
long house seen along its eaves and a rice barn seen at its gable. Each stands on stilts of its own."""
import numpy as np

from pd_kit_matter import noise, paint, ramp
from pd_zone_fields_hut import THATCH
from pd_zone_fields_tools import blank, picture

WALL = ramp('#2c2622', '#4c4034', '#6e5c46', '#8f7a5a', '#ab9470', '#c4ae88')
POST = ramp('#2a2523', '#453c34', '#64584a', '#867762')
DARK = (34, 30, 30, 255)


def strawed(tones, seed):
    """Thatch: upright straw in bundles four to six wide, each round in the light from the left."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    x = 0
    while x < width:
        wide = int(random.integers(3, 6))
        tones[:, x:x + wide] -= np.linspace(-0.5, 0.6, wide)[: width - x]
        x += wide

    return tones + random.normal(0, 0.22, (height, width))


def long_roof(width, tall, seed):
    """Two courses of thatch between a ridge and an eave cut ragged, both ends sloped in to the ridge."""
    random = np.random.default_rng(seed)
    rows, x = np.arange(tall + 3)[:, None], np.arange(width)[None]
    inset = np.clip(9 - rows * 9 / tall, 0, None)
    reach = tall - 1 + random.choice((0, 1, 1, 2, 3), width)
    half = tall // 2
    course = np.where(rows < half, rows / half, (rows - half) / (tall - half))
    tones = strawed(2.5 + course * 2.0 - 0.8 * x / width + np.zeros((tall + 3, width)), seed)
    tones[:2] = 4.8 - 0.5 * x / width
    tones[2] = 1.4
    tones[half] = 1.5
    mask = (x >= inset) & (x < width - inset) & (rows <= reach[None])

    return np.where(mask, tones, np.nan)


def woven(width, tall, seed):
    """A wall of plaited palm leaf between thin posts: a small lozenge weave, darkest under the eave."""
    y, x = np.mgrid[0:tall, 0:width]
    tones = 3.1 + 0.5 * (((x + y) // 2 + (x - y) // 2) % 2) - 0.6 * x / width + noise((max(32, width), 16), (6, 4), seed)[:tall, :width] * 0.4
    tones[:2] -= (1.7, 0.9) if tall < 2 else np.array([[1.7], [0.9]])

    return tones


def stilts(out, spots, top, foot, seed):
    random = np.random.default_rng(seed)
    for x, wide in spots:
        short = int(random.integers(0, 3))
        for row in range(top, foot - short):
            for i in range(wide):
                tone = (2.8, 1.4, 0.6)[i if wide == 3 else i * 2] - max(0, 3 - (row - top)) * 0.7
                out[row, x + i] = (*POST[int(np.clip(round(tone), 0, 3))].round().astype(int), 255)

    return out


# the long houses: how wide, how tall, their stilts, wall posts, door, window and seed
LONG = {
    'long': dict(size=(60, 46), stilts=((6, 3), (15, 2), (22, 3), (32, 2), (39, 3), (47, 2), (52, 3)), posts=(6, 17, 30, 42), door=20, window=34, seed=11),
    'short': dict(size=(42, 40), stilts=((6, 2), (12, 3), (22, 2), (28, 2), (34, 2)), posts=(6, 20, 27), door=29, window=11, seed=31),
}


def long_house(name):
    """Its long side to the road: the door open, one shutter propped, stilts at odd distances."""
    spec = LONG[name]
    (width, height), seed = spec['size'], spec['seed']
    out = blank(width, height)
    wall_top, floor = 17, 29
    out = stilts(out, spec['stilts'], floor + 2, height, seed)
    out[wall_top:floor, 6:width - 6] = paint(woven(width - 12, floor - wall_top, seed + 1), WALL)
    for x in (*spec['posts'], width - 8):
        out[wall_top:floor, x] = (*POST[3].round().astype(int), 255)
        out[wall_top:floor, x + 1] = (*POST[1].round().astype(int), 255)
    out[wall_top + 1:floor, spec['door']:spec['door'] + 6] = DARK
    out[wall_top + 3:wall_top + 8, spec['window']:spec['window'] + 5] = DARK
    out[wall_top + 2, spec['window'] - 1:spec['window'] + 6] = (*WALL[5].round().astype(int), 255)
    out[floor:floor + 2, 3:width - 3] = [[(*WALL[5].round().astype(int), 255)], [(*POST[0].round().astype(int), 255)]]
    roof = paint(long_roof(width, 18, seed + 2), THATCH)
    np.copyto(out[:21], roof, where=roof[..., 3:] > 0)

    return picture(out)


def rice_barn(width=36, height=50):
    """A rice barn from its gable: a steep hood of thatch, bargeboards that do not cross, a boarded
    front with its small high door, four stout stilts."""
    out = blank(width, height)
    eave, floor, middle = 24, 34, width / 2
    out = stilts(out, ((7, 3), (13, 2), (21, 2), (26, 3)), floor + 2, height, 21)
    grain = noise((48, 48), (2, 9), 22)[: floor - 7, : width - 14] * 0.5
    planks = 3.0 + grain - 0.7 * (np.arange(width - 14) % 5 == 4) * 1.6 - 0.02 * np.arange(width - 14)
    planks[:18][np.abs(np.arange(width - 14) + 7.5 - middle) > (np.arange(18)[:, None] + 7) * 0.7] = np.nan
    out[7:floor, 7:width - 7] = paint(planks, WALL)
    rows, x = np.arange(eave + 3)[:, None], np.arange(width)[None] + 0.5
    half = 2 + rows * (middle - 1.5) / eave
    inner = np.clip(half - 5.5, 0, None)
    away = np.abs(x - middle)
    hood = (away < half) & (away >= inner) | (away < half) & (rows < 9)
    tones = strawed(3.6 + (x < middle) * 0.9 - rows * 0.02 + np.zeros((eave + 3, width)), 23)
    tones[(away >= half - 1)] = 1.3
    tones[(away < inner + 1) & (rows >= 9)] = 0.8
    hanging = np.random.default_rng(24).choice((0, 1, 2, 3), width)
    roof = paint(np.where(hood & (rows < eave + hanging[None]), tones, np.nan), THATCH)
    np.copyto(out[:eave + 3], roof, where=roof[..., 3:] > 0)
    out[24:floor, 15:21] = DARK
    out[23, 14:22] = (*WALL[5].round().astype(int), 255)
    out[floor:floor + 2, 5:width - 5] = [[(*WALL[5].round().astype(int), 255)], [(*POST[0].round().astype(int), 255)]]

    return picture(out)
