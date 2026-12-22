"""What stands in the moat's water beside the causeway, in the ground's own stones and bricks:

    dress/mo-quay.png        the quay's face under the tower shell: big worn blocks, wider at the foot,
                             dark where the water has been
    dress/mo-last-pier.png   the broken span's last pier, the first bricks of an arch on either side of it
    dress/mo-drain.png       the back of the drain under the tower's shelf
    dress/mo-laterite.png    a heap of a fallen arch's squared, pitted blocks (sp_dress.py takes it from here)
    fx/mo-bank-*.png         the stones each stretch of water ends against, laid in front of it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_quay.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_arches import TALL, creeper, ends_shaded, face, save_glazed, toothed, voussoirs
from sp_zone_moat_lib import FLAME, WATER, arch_mask, own_palette, rgb, save
from sp_zone_moat_stones import cropped, laid, stones, toned, walled, wetted

FOAM = ['#cfe0c0', '#9ac0a8', '#e8e0b8']
MOSS = ['#505638', '#68683e', '#757854', '#9c9652']


def under_water(values, surface, tint=0.55):
    """what is under the water seen through it, a few of its ripples across; the water's top may lie over
    the picture's own (`surface` under 0)"""
    rng = np.random.default_rng(values.shape[1] + abs(surface))
    solid = values[..., 3] > 0
    for y in range(max(0, surface), values.shape[0]):
        share = min(0.88, tint + (y - surface) * 0.012)
        tone = np.array(rgb(WATER[2] if y < surface + 9 else WATER[1]), np.float64)
        values[y, :, :3][solid[y]] = values[y, :, :3][solid[y]] * (1 - share) + tone * share
        for _ in range(max(1, values.shape[1] // 26)):
            x, long = int(rng.integers(0, values.shape[1])), int(rng.integers(2, 8))
            run = slice(x, min(values.shape[1], x + long))
            if rng.random() < 0.4 and solid[y, run].all():
                values[y, run, :3] = rgb(WATER[4] if y < surface + 8 else WATER[3])


def mossed(values, seed, count, rows):
    """moss on whatever faces up between two rows"""
    rng = np.random.default_rng(seed)
    solid = values[..., 3] > 0
    tops = np.argwhere(solid[1:] & ~solid[:-1]) + (1, 0)
    tops = [(y, x) for y, x in tops if rows[0] <= y < rows[1]]
    for y, x in (tops[i] for i in rng.choice(len(tops), min(count, len(tops)), replace=False)) if tops else []:
        values[y, x:x + 2, :3] = rgb(MOSS[int(rng.integers(1, 4))])


# the quay's picture starts under its coping, on screen row 175; the water's top is on row 193
QUAY_TOP, SURFACE = 175, 193


def quay():
    width, height = 44, 216 - QUAY_TOP
    values = np.zeros((height, width, 4))
    red, grey = stones('red'), stones('grey')
    # (stone, how wide, x, y): courses of two and three, each a little wider than the one over it
    courses = [
        (red[2], 19, 5, 0), (red[8], 16, 24, 0),
        (red[9], 14, 4, 12), (grey[7], 13, 17, 12), (red[4], 13, 29, 12),
        (red[7], 21, 1, 24), (red[1], 20, 22, 24),
        (red[11], 16, 1, 35), (red[5], 14, 16, 35), (red[8], 14, 29, 35),
    ]
    values[:, 4:width - 4] = (*rgb('#14202a'), 255)
    values[12:, 2:width - 2] = (*rgb('#14202a'), 255)
    for stone, wide, x, y in courses:
        laid(values, cropped(stone, wide, 12), (x, y), joint=False)

    solid = values[..., 3] > 0
    values[:, -11:, :3][solid[:, -11:]] *= (0.62, 0.78, 0.9)
    values[:3, :, :3] *= 0.6
    surface = SURFACE - QUAY_TOP
    wetted(values, surface, 2)
    creeper(values, (9, 1), 14, 21)

    return values


def last_pier():
    """32 of pier with 14 either side for the arches that sprang from it"""
    out, spring, crown = 14, 34, 14
    width = 32 + 2 * out
    values = face(width, 15, 2, creepers=1)
    toothed(values, 'left', out, [-32] * 3 + [11, 8, 4, 0, 0, 1, 0])
    toothed(values, 'right', out + 32, [-32] * 3 + [12, 8, 5, 1, 0, 0, 1])

    # its coping is the ground's own
    values[:19] = 0
    west = arch_mask(width, TALL, spring, crown, (out - 36, out))
    east = arch_mask(width, TALL, spring, crown, (out + 32, out + 64))
    values[west | east] = 0
    ends_shaded(values)

    voussoirs(values, west, out - 18, spring)
    voussoirs(values, east, out + 48, spring)
    values[:, out + 24:out + 32, :3] *= (0.7, 0.84, 0.94)
    mossed(values, 31, 7, (19, 30))

    return values[19:]


def drain():
    """72 by 40: the old drain's back wall, blue in its shade; the oil lamp on its floor lights it in the game
    (`lampOn` in the zone's lights), stone by stone"""
    values = walled(72, 40, 17, light=0.8, grey=0.45)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = (grey + (values[..., :3] - grey) * 0.45) * (0.62, 0.82, 0.9)

    return values


def squared(width, height, tone, seed):
    """one laterite block: straight sides, a pale upper left edge, pits, a cool right end and foot"""
    ramp = {
        'light': ['#5c302f', '#733c34', '#9c4f3d', '#c07b57'], 'mid': ['#3a2427', '#5c302f', '#733c34', '#a7664d'],
        'dark': ['#23343b', '#3a2a30', '#492c2f', '#6c3a30'],
    }[tone]
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    values[...] = (*rgb(ramp[2]), 255)
    values[height * 3 // 5:] = (*rgb(ramp[1]), 255)
    values[:, width * 4 // 5:] = (*rgb(ramp[1]), 255)
    values[-1], values[:, -1] = (*rgb(ramp[0]), 255), (*rgb(ramp[0]), 255)
    values[0, :-1], values[1:height * 2 // 3, 0] = (*rgb(ramp[3]), 255), (*rgb(ramp[3]), 255)
    for _ in range(width * height // 16):
        x, y = int(rng.integers(1, width - 1)), int(rng.integers(1, height - 1))
        values[y, x, :3] = rgb(ramp[0])
        if x + 1 < width - 1:
            values[y, x + 1, :3] = rgb(ramp[3] if rng.random() < 0.35 else ramp[2])

    for y, x in ((0, 0), (0, width - 1), (height - 1, 0)):
        if rng.random() < 0.6:
            values[y, x] = 0

    return values


# (x, y, wide, tall, tone, how far it is tipped): the fallen arch's blocks, furthest back first
HEAP = [
    (12, 0, 11, 8, 'mid', 2), (3, 6, 11, 8, 'dark', 0), (22, 5, 12, 8, 'light', -1),
    (13, 7, 10, 9, 'light', 0), (0, 12, 13, 7, 'mid', 0), (14, 13, 11, 6, 'dark', 0), (26, 12, 11, 7, 'mid', 1),
]


def tipped(block, drop):
    if not drop:
        return block

    height, width = block.shape[:2]
    out = np.zeros((height + abs(drop), width, 4))
    for x in range(width):
        at = (x * abs(drop)) // width if drop > 0 else ((width - 1 - x) * abs(drop)) // width
        out[at:at + height, x] = block[:, x]

    return out


def laterite_heap():
    values = np.zeros((20, 38, 4))
    for i, (x, y, wide, tall, tone, drop) in enumerate(HEAP):
        laid(values, tipped(squared(wide, tall, tone, 40 + i), drop), (x, y))

    mossed(values, 3, 9, (0, 16))

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


# a bank's rocks, those furthest back first: (kind, which, wide, x, y, how much water is seen over it),
# none over those of the bank itself, most over the ones furthest out
BANKS = {
    'mo-bank-landing': [
        ('grey', 9, 17, 0, -4, 0), ('red', 11, 18, 0, 9, 0), ('red', 6, 16, 15, 3, 0.2), ('red', 2, 19, 2, 19, 0.1),
        ('grey', 3, 17, 20, 13, 0.45), ('red', 11, 13, 33, 8, 0.6), ('red', 8, 16, 34, 18, 0.7),
    ],
    'mo-bank-court': [
        ('grey', 5, 18, 30, -4, 0), ('red', 1, 19, 28, 8, 0), ('red', 12, 17, 16, 3, 0.2), ('grey', 10, 20, 25, 19, 0.1),
        ('red', 4, 18, 12, 14, 0.45), ('grey', 7, 13, 3, 9, 0.6), ('red', 9, 16, 0, 19, 0.7),
    ],
    # never two of one width over one another: on this side the upper one leans out, on the other the lower
    'mo-bank-marsh-a': [
        ('grey', 8, 13, 14, 6, 0.2), ('red', 14, 13, 0, 14, 0), ('grey', 4, 23, 0, 1, 0), ('grey', 2, 17, 4, 23, 0.4),
    ],
    'mo-bank-marsh-b': [
        ('red', 5, 12, 5, 6, 0.2), ('red', 7, 14, 21, 2, 0), ('grey', 6, 23, 12, 13, 0), ('red', 1, 18, 8, 24, 0.4),
    ],
}
BANK_TALL, BANK_SURFACE = 32, 7


# what is seen of a rock under the water: the water's own deep teal over it, clearer with every step down
SUNK_TONE, SUNK_STEPS = '#17343f', [(4, 104), (9, 72), (15, 40)]


def bank(rocks):
    width = max(x + wide for _, _, wide, x, _, _ in rocks) + 1
    values = np.zeros((BANK_TALL, width, 4))
    sunk = np.zeros((BANK_TALL, width), bool)
    for i, (kind, which, wide, x, y, water) in enumerate(rocks):
        some = stones(kind)
        stone = toned(cropped(some[which % len(some)], wide), 1.08)
        below = BANK_SURFACE - y
        if water:
            sunk |= shape_at(stone, (x, y), sunk.shape)
            stone = stone[:max(0, below)]

        if not stone.shape[0]:
            continue

        if water:
            wetted(stone, max(0, below - 1), 0)

        laid(values, stone, (x, y))
        if water:
            foam_at(values, x, BANK_SURFACE - 1, stone.shape[1], i)

    mossed(values, len(rocks), 5, (0, BANK_SURFACE))
    drowned(values, sunk)

    return values


def shape_at(stone, at, shape):
    x, y = at
    mask = np.zeros(shape, bool)
    part = stone[max(0, -y):shape[0] - y, :shape[1] - x, 3] > 0
    mask[max(0, y):max(0, y) + part.shape[0], x:x + part.shape[1]] = part
    mask[:BANK_SURFACE] = False

    return mask


def drowned(values, sunk):
    """the rocks under the surface: no outline, one soft shape broken by the ripples and gone a hand down"""
    rng = np.random.default_rng(values.shape[1])
    for y in range(BANK_SURFACE, BANK_TALL):
        deep = y - BANK_SURFACE
        seen = next((alpha for to, alpha in SUNK_STEPS if deep <= to), 0)
        row = sunk[y] & (values[y, :, 3] == 0)
        for _ in range(1 + deep // 3):
            x = int(rng.integers(0, values.shape[1]))
            row[x:x + int(rng.integers(3, 9))] = False

        values[y, row] = (*rgb(SUNK_TONE), seen)


def foam_at(values, left, surface, wide, seed):
    """broken pale flecks where the water's top meets a rock"""
    rng = np.random.default_rng(seed + 11)
    x = left + int(rng.integers(0, 3))
    while x < left + wide:
        run = slice(x, min(values.shape[1], left + wide, x + int(rng.integers(2, 6))))
        solid = values[surface, run, 3] > 0
        values[surface, run, :3][solid] = rgb(FOAM[int(rng.integers(0, 3))])
        x = run.stop + int(rng.integers(1, 4))


if __name__ == '__main__':
    PALETTE = own_palette(WATER + FLAME)
    save(quay(), 'mo-quay', PALETTE)
    save(last_pier(), 'mo-last-pier', PALETTE)
    save(drain(), 'mo-drain', PALETTE)
    for NAME, ROCKS in BANKS.items():
        save_glazed(bank(ROCKS), NAME, PALETTE, folder='fx')
