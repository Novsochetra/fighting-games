"""What the Moat and Causeway's own pieces are drawn with: the zone's own bricks, cut from its ground's
fill so every brick is the size of the ground's, each stone lit pale on its upper left and cool teal on
its lower right, and every picture folded onto the ground's own colours and a few of water and flame.
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk'
FILL = GAME / 'fill-sp-moat.png'
MAT = GAME / 'top-sp-moat.png'

MORTAR_UNDER = 70
WATER = ['#20343c', '#2a4c58', '#3a6a68', '#4a7a70', '#6a9a8a', '#9ac0a8', '#cfe0c0', '#e8e0b8']
FLAME = ['#5a2a1c', '#a8501c', '#e08a30', '#ffb050', '#ffe0a0']
SANDSTONE = ['#8a6a4a', '#b08a5e', '#d0aa74', '#ead0a0']


def rgb(tone):
    return tuple(int(tone[i:i + 2], 16) for i in (1, 3, 5))


def own_palette(extra=()):
    extra = [*extra, *RED, *GREY]
    tones = set()
    for path in (FILL, MAT):
        values = np.asarray(Image.open(path).convert('RGBA'))
        tones |= {tuple(tone) for tone in values[values[..., 3] > 0][:, :3]}

    return np.array(sorted(tones | {rgb(tone) for tone in extra}), np.float64)


def folded(values, palette):
    """every pixel onto its nearest colour, measured with the eye's weights"""
    weights = np.array([0.3, 0.59, 0.11]) ** 0.5
    flat = values[..., :3].reshape(-1, 1, 3) * weights
    nearest = ((flat - palette[None] * weights) ** 2).sum(axis=2).argmin(axis=1)
    out = values.copy()
    out[..., :3] = palette[nearest].reshape(values.shape[:2] + (3,))
    out[..., 3] = np.where(values[..., 3] >= 128, 255, 0)

    return out


def bricks(width, height, at=(0, 0)):
    """a stretch of the ground's own wall, as wide and tall as asked"""
    fill = np.asarray(Image.open(FILL).convert('RGBA')).astype(np.float64)
    x, y = at
    tiled = np.tile(fill, (2, 2, 1))

    return tiled[y:y + height, x:x + width].copy()


RED = ['#23343b', '#2b3e47', '#3a2a30', '#3a2427', '#492c2f', '#5c302f', '#6c3a30', '#733c34', '#9c4f3d',
       '#9e5c3e', '#a7664d', '#c07b57']
GREY = ['#23343b', '#27252e', '#4d4c41', '#605f50', '#756c66', '#918c69', '#afa77b', '#cdc28e']
BRICK, COURSE = 12, 5


def lit_field(width, height, sun=(0.95, 0.35), foot=0.15):
    """how much sun each pixel gets: full on the upper left, cool shade toward the foot"""
    yy, xx = np.mgrid[0:height, 0:width]
    down = yy / max(1, height - 1)

    return np.clip(sun[0] - down * (sun[0] - foot) - xx / max(1, width) * sun[1] * 0.3, 0, 1)


def brickwork(light, seed=1, grey=0.12):
    """the zone's brick, course by course in running bond, each brick a solid: a pale top row, its
    right end and its foot a step cooler; one in so many a grey laterite block"""
    rng = np.random.default_rng(seed)
    height, width = light.shape
    out = np.zeros((height, width, 4))
    out[..., 3] = 255
    for top in range(0, height, COURSE + 1):
        shift = (top // (COURSE + 1)) % 2 * (BRICK // 2) + int(rng.integers(0, 3))
        for left in range(-shift, width, BRICK + 1):
            long = BRICK + (int(rng.integers(-3, 4)) if rng.random() < 0.3 else 0)
            one_brick(out, light, (left, top, long), rng, grey)

    for top in range(COURSE, height, COURSE + 1):
        out[top, :, :3] = np.where(light[top, :, None] > 0.4, rgb('#1b2431'), rgb('#14202a'))

    return out


def one_brick(out, light, box, rng, grey):
    left, top, long = box
    x0, x1 = max(0, left), min(out.shape[1], left + long)
    y1 = min(out.shape[0], top + COURSE)
    if x1 <= x0 or y1 <= top:
        return

    ramp = GREY if rng.random() < grey else RED
    sun = light[top:y1, x0:x1].mean() + rng.normal(0, 0.08)
    step = int(np.clip(round(sun * (len(ramp) - 2)), 1, len(ramp) - 2))
    out[top:y1, x0:x1, :3] = rgb(ramp[step])
    out[top, x0:x1, :3] = rgb(ramp[min(step + 1, len(ramp) - 1)])
    out[y1 - 1, x0:x1, :3] = rgb(ramp[step - 1])
    out[top:y1, x1 - 1, :3] = rgb(ramp[step - 1])
    if x1 < out.shape[1]:
        out[top:y1, x1, :3] = rgb('#1b2431')


MOSS = ['#505638', '#68683e', '#757854', '#9c9652']


def weathered(values, seed, holes=4, moss=30, creepers=3, cracks=2):
    """old brick: a few knocked out, moss in the joints of the lit courses, a creeper or two let down
    from the top and a crack stepping down the courses"""
    rng = np.random.default_rng(seed)
    height, width = values.shape[:2]
    solid = values[..., 3] > 0
    for _ in range(holes):
        x, y = int(rng.integers(0, max(1, width - 12))), int(rng.integers(1, height - 12)) // (COURSE + 1) * (COURSE + 1)
        if solid[y:y + COURSE, x:x + BRICK].all():
            values[y:y + COURSE, x:x + BRICK, :3] = rgb('#14202a')
            values[y + COURSE - 1, x:x + BRICK, :3] = rgb('#3a2a30')
            values[y, x + 1:x + BRICK - 1, :3] = rgb('#0f1920')

    joints = np.argwhere(solid[:height // 2] & (values[:height // 2, :, :3].mean(axis=2) < 40))
    for y, x in joints[rng.choice(len(joints), min(moss, len(joints)), replace=False)] if len(joints) else []:
        values[y, x:x + int(rng.integers(1, 4)), :3] = rgb(MOSS[int(rng.integers(1, 4))])

    for _ in range(creepers):
        x, y, length = int(rng.integers(3, width - 3)), 0, int(rng.integers(8, height // 2))
        for step in range(length):
            x += int(rng.choice([0, 0, 0, 1, -1]))
            if 0 <= x < width and solid[y + step, x]:
                values[y + step, x, :3] = rgb(MOSS[1 + step % 3 // 2])
                if step % 4 == 2 and x + 1 < width:
                    values[y + step, x + 1, :3] = rgb(MOSS[3])

    for _ in range(cracks):
        x, y = int(rng.integers(2, width - 2)), int(rng.integers(0, height // 3))
        while y < height - 4 and 0 < x < width - 1:
            if solid[y, x]:
                values[y, x, :3] = rgb('#0f1920')
                values[y, x - 1, :3] = values[y, x - 1, :3] * 1.15

            y += 1
            x += int(rng.choice([0, 0, 1])) if y % (COURSE + 1) else 0

    return values


def graded(values, rows, tone, strength):
    """a cool or warm wash that grows down (or up) the picture's rows"""
    height = values.shape[0]
    share = np.clip((np.arange(height) - rows[0]) / max(1, rows[1] - rows[0]), 0, 1) * strength
    tint = np.array(rgb(tone), np.float64)
    out = values.copy()
    out[..., :3] = out[..., :3] * (1 - share[:, None, None]) + tint * share[:, None, None]

    return out


def arch_mask(width, height, spring, crown, sides):
    """True inside an arch's opening: `sides` its jambs, `spring` the row it turns at, `crown` its top"""
    left, right = sides
    half = (right - left) / 2
    middle = (left + right) / 2
    yy, xx = np.mgrid[0:height, 0:width]
    inside = (xx >= left) & (xx < right) & (yy >= spring)
    across = np.clip(np.abs(xx + 0.5 - middle) / half, 0, 1)
    top = spring - (spring - crown) * np.sqrt(1 - across ** 2)

    return inside | ((xx >= left) & (xx < right) & (yy >= top))


def stored(image, path):
    """with its few colours in a table of its own, a byte a pixel, where there are no more than that holds"""
    values = np.asarray(image.convert('RGBA'))
    tones, places = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    if len(tones) > 256:
        image.save(path, optimize=True)

        return

    out = Image.fromarray(places.reshape(values.shape[:2]).astype(np.uint8), 'P')
    out.putpalette(tones[:, :3].tobytes())
    out.save(path, transparency=bytes(tones[:, 3].tolist()), optimize=True)


def save(values, name, palette, folder='dress'):
    out = folded(values, palette).round().astype(np.uint8)
    path = GAME / folder / f'{name}.png'
    stored(Image.fromarray(out, 'RGBA'), path)
    print(name, out.shape[1], 'x', out.shape[0], 'colours', len(np.unique(out[out[..., 3] > 0][:, :3], axis=0)))


def despeckled(path, passes=2):
    """a far layer's lone pixels, each unlike all four of its neighbours, given the colour most of its
    eight neighbours have, so the haze reads as clusters of colour and not as dirt"""
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    for _ in range(passes):
        packed = (values[..., 0].astype(np.int64) << 24) | (values[..., 1].astype(np.int64) << 16) \
            | (values[..., 2].astype(np.int64) << 8) | values[..., 3]
        padded = np.pad(packed, 1, mode='edge')
        height, width = packed.shape
        around = [padded[1 + dy:1 + dy + height, 1 + dx:1 + dx + width]
                  for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx]
        crossed = [around[1], around[3], around[4], around[6]]
        lone = np.all([packed != side for side in crossed], axis=0) & (values[..., 3] == 255)
        stacked = np.stack(around, axis=-1)
        for y, x in zip(*np.nonzero(lone)):
            tones, counts = np.unique(stacked[y, x], return_counts=True)
            best = tones[counts.argmax()]
            if best & 255 == 255:
                values[y, x] = [(best >> 24) & 255, (best >> 16) & 255, (best >> 8) & 255, 255]

    Image.fromarray(values, 'RGBA').save(path, optimize=True)


def crowned(picture, reach=11, seed=5):
    """a hedge cut level along its top grown out into crowns again; the wall that stands in it is left"""
    values = np.asarray(picture.convert('RGBA')).copy()
    rng = np.random.default_rng(seed)
    width = values.shape[1]
    top = int(np.nonzero(values[..., 3].any(axis=1))[0][0])
    line = np.full(width, float(reach))
    x = -4
    while x < width + 8:
        half, high = int(rng.integers(6, 15)), int(rng.integers(0, reach - 3))
        for column in range(max(0, x - half), min(width, x + half)):
            line[column] = min(line[column], high + (reach - high) * ((column - x) / half) ** 2)

        x += int(rng.integers(7, 15))

    for column in range(width):
        red, green = (int(values[top + 1:top + 6, column, i].mean()) for i in (0, 1))
        if red < green + 26:
            values[top:top + int(line[column] + rng.random() * 1.6), column] = 0

    return Image.fromarray(values, 'RGBA')


# the moat's coping was cut from a painting of blocks all one length: half its joints are taken out, so
# its blocks run 20, 40 and 60 long and no grid shows along a walk line
GONE_JOINTS = (24, 84, 104, 144, 186, 227, 246, 295, 313, 352)
COPING_BANDS = ((16, 32), (48, 64))


def merged_joints(path, joints=GONE_JOINTS, bands=COPING_BANDS):
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    for top, bottom in bands:
        for x in joints:
            values[top:bottom, x - 2:x + 3] = values[top:bottom, x - 8:x - 3]

    Image.fromarray(values, 'RGBA').save(path, optimize=True)
