"""Stones for the causeway's own picture, painted one by one: each is whole, meets its neighbours in a dark
joint, is lit on its top and its left face and worn its own way. A sheet keeps how light every pixel is (a step
of its ramp) apart from the ink it is in, as the light over the whole road is laid on last."""
import numpy as np
from PIL import Image

from bm_inks import BY_ZONE, LAMPLIT, OUTLINE, SHARED, in_light
from bm_kit_matter import noise

ZONE = 'moat'
NAMES = (
    'stone', 'odd_stone', 'moss', 'leaf', 'laterite', 'earth', 'root', 'old_timber', 'new_timber', 'rope', 'lamplit', 'clay',
    'bamboo', 'bronze', 'lotus', 'marigold', 'iron',
)
INK = {name: i for i, name in enumerate(NAMES)}


def ramp_of(name):
    if name in BY_ZONE:
        return BY_ZONE[name][ZONE]

    return LAMPLIT if name == 'lamplit' else in_light(SHARED[name], ZONE)


class Sheet:
    def __init__(self, width, height, seed=1):
        self.tone = np.full((height, width), np.nan)
        self.ink = np.zeros((height, width), int)
        self.random = np.random.default_rng(seed)
        self.patch = noise((width, height), (6, 3), seed) + noise((width, height), (13, 8), seed + 1) * 0.5
        self.grit = noise((width, height), (3, 2), seed + 2)

    @property
    def solid(self):
        return ~np.isnan(self.tone)

    def put(self, y, x, tone, ink='stone'):
        height, width = self.tone.shape
        if 0 <= y < height and 0 <= x < width:
            self.tone[y, x], self.ink[y, x] = tone, INK[ink]

    def painted(self):
        out = np.zeros((*self.tone.shape, 4), np.uint8)
        for name, i in INK.items():
            mine = self.solid & (self.ink == i)
            colours = ramp_of(name)
            steps = np.clip(self.tone[mine].round().astype(int), 0, len(colours) - 1)
            out[mine, :3], out[mine, 3] = colours[steps], 255

        return Image.fromarray(out)


def shape_of(wide, tall, random, chips):
    """The block's pixels: a corner or two gone, `chips` how much of one may be."""
    mask = np.ones((tall, wide), bool)
    y, x = np.mgrid[0:tall, 0:wide]
    for flip_x, flip_y in ((0, 0), (1, 0), (0, 1), (1, 1)):
        lost = int(random.integers(0, chips + 1)) if random.random() < 0.55 else 0
        far = (wide - 1 - x if flip_x else x) + (tall - 1 - y if flip_y else y) * random.choice((1, 1.6))
        mask &= far >= lost

    return mask


def moved(mask, down, across):
    """The mask pushed by a pixel: what of it has a neighbour there."""
    out = np.zeros(mask.shape, bool)
    tall, wide = mask.shape
    out[max(0, -down):tall - max(0, down), max(0, -across):wide - max(0, across)] = mask[
        max(0, down):tall - max(0, -down), max(0, across):wide - max(0, -across)]

    return out


def face_of(sheet, spot, mask, tone, lit):
    """The tones of one block's face: its edges by the light, worn patches between them."""
    left, top = spot
    tall, wide = mask.shape
    height, width = sheet.tone.shape
    rows, columns = np.ix_(np.clip(np.arange(top, top + tall), 0, height - 1), np.clip(np.arange(left, left + wide), 0, width - 1))
    worn = sheet.patch[rows, columns]
    out = tone + np.where(worn > 0.55, 0.9, np.where(worn < -0.62, -0.8, 0))
    out[~moved(mask, 0, 1)] = tone - 0.8
    out[~moved(mask, 1, 0)] = tone - 0.9
    out[~moved(mask, 0, -1)] = tone + 1.4 * lit
    out[~moved(mask, -1, 0)] = tone + 1.9 * lit

    return out


def stone(sheet, box, tone, ink='stone', chips=2, lit=1.0, alone=False):
    """One block in `box` (left, top, wide, tall), its last row and column the joint to the next. `lit` is how
    much of the sun reaches its upper and left edges; one that stands `alone` has no joint, and air where its
    corners were."""
    left, top, wide, tall = box
    if wide < 3 or tall < 3:
        return

    face = shape_of(wide - 1, tall - 1, sheet.random, chips)
    own = sheet.random.choice((-0.35, 0, 0, 0.3))
    round_it = np.nan if alone else 0.3
    whole = np.full((tall, wide), round_it)
    whole[:-1, :-1] = np.where(face, face_of(sheet, (left, top), face, tone + own, lit), round_it)
    lay(sheet, whole, (left, top), ink)


def lay(sheet, tones, spot, ink):
    """A patch of tones at `spot` (left, top), its NaN letting through what is there."""
    left, top = spot
    height, width = sheet.tone.shape
    tall, wide = tones.shape
    first, start = max(0, -top), max(0, -left)
    part = tones[first:max(first, min(tall, height - top)), start:max(start, min(wide, width - left))]
    rows, columns = slice(top + first, top + first + part.shape[0]), slice(left + start, left + start + part.shape[1])
    seen = ~np.isnan(part)
    sheet.tone[rows, columns][seen] = part[seen]
    sheet.ink[rows, columns][seen] = INK[ink]


def lengths(total, sizes, random):
    """Lengths that fill `total` exactly, no two neighbours alike."""
    out, apart = [], min(3, (sizes[1] - sizes[0]) // 2)
    while sum(out) < total:
        size = int(random.integers(sizes[0], sizes[1] + 1))
        if not out or abs(size - out[-1]) >= apart:
            out.append(size)

    over = sum(out) - total
    if out[-1] - over >= sizes[0] or len(out) == 1:
        out[-1] -= over
    else:
        last = out.pop()
        out[-1] += last - over

    return out


def outlined(picture):
    """The dark line round the whole silhouette, outside it, but over what the sun lies on."""
    pixels = np.asarray(picture).copy()
    solid = pixels[..., 3] > 0
    round_it = np.zeros(solid.shape, bool)
    round_it[:, 1:] |= solid[:, :-1]
    round_it[:, :-1] |= solid[:, 1:]
    round_it[1:] |= solid[:-1]
    pixels[round_it & ~solid] = (*OUTLINE[ZONE], 255)

    return Image.fromarray(pixels)
