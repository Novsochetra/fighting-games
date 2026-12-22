"""One stone of the Dry Forest's ground, and stones laid together into the big masses its banks are
built of: each lit along its top and left, its body going from warm to the cool teal of the shade
toward its lower right, pitted as laterite is, its corners knocked off."""
import numpy as np

from sp_zone_forest_ink import LIT, TEAL, canvas, outlined, put, rgba

LATERITE = ['d08c4b', 'bb6f3e', '975338', '7e4834', '6b4031', '59382f']
SANDSTONE = ['ceb486', 'aa9769', '997e5a', '7a6856', '605649', '4a4442']
SHADE = ['33484e', '2b3b43', '232d39']
PIT = '402728'


def chipped(width, height, chance, most=3):
    """its shape: a block with each corner knocked off by a little stepped triangle"""
    mask = np.ones((height, width), bool)
    for flip_x, flip_y in ((0, 0), (1, 0), (0, 1), (1, 1)):
        size = chance.choice(range(1, most + 1))
        for i in range(size):
            for j in range(size - i):
                y = height - 1 - i if flip_y else i
                x = width - 1 - j if flip_x else j
                mask[y, x] = False

    if width > 12 and chance.random() < 0.6:
        notch = chance.randint(3, width - 5)
        mask[0, notch:notch + chance.randint(1, 3)] = False

    return mask


def toned(x, y, size, ramp, jitter):
    """the tone of a point by where it is on the stone: the light comes from the upper left"""
    width, height = size
    share = 0.58 * x / max(1, width - 1) + 0.42 * y / max(1, height - 1) + jitter
    if share > 0.9:
        return SHADE[1]

    if share > 0.8:
        return SHADE[0]

    return ramp[1 + min(4, int(share * 5.4))]


def edged(mask, x, y):
    """which of its sides a point lies on, if any: up, left, down, right"""
    height, width = mask.shape
    opened = lambda dx, dy: not (0 <= x + dx < width and 0 <= y + dy < height and mask[y + dy, x + dx])

    return opened(0, -1), opened(-1, 0), opened(0, 1), opened(1, 0)


def edge_tone(sides, x, width, ramp):
    up, left, down, right = sides
    if up:
        return LIT[2] if x < width * 0.65 else ramp[1]

    if left:
        return ramp[0]

    if down:
        return SHADE[1]

    return SHADE[0] if right else None


def pitted(array, mask, place, chance, ramp):
    left, top = place
    height, width = mask.shape
    for _ in range(width * height // 26):
        x, y = chance.randint(2, max(2, width - 3)), chance.randint(2, max(2, height - 3))
        if not (mask[y, x] and mask[min(height - 1, y + 1), min(width - 1, x + 1)]):
            continue

        put(array, left + x, top + y, PIT)
        if x < width * 0.6:
            put(array, left + x + 1, top + y + 1, ramp[1])


def stone(array, place, size, chance, ramp=LATERITE):
    """one stone drawn into `array` with its upper left corner at `place`"""
    left, top = place
    width, height = size
    mask = chipped(width, height, chance, 3 if min(size) > 9 else 2)
    for y, x in np.argwhere(mask):
        tone = edge_tone(edged(mask, x, y), x, width, ramp)
        put(array, left + x, top + y, tone or toned(x, y, size, ramp, chance.uniform(-0.06, 0.06)))

    pitted(array, mask, place, chance, ramp)
    if width > 16 and chance.random() < 0.5:
        x = chance.randint(width // 3, width - 4)
        for y in range(1, chance.randint(3, max(4, height // 2))):
            put(array, left + x + (y // 3), top + y, PIT)

    return mask


def courses(height, chance, low=9, high=17):
    rows, y = [], 0
    while y < height - 4:
        tall = min(chance.randint(low, high), height - y)
        rows.append((y, tall))
        y += tall + 1

    return rows


def mass(width, height, chance, grey=0.3, low=9, high=17):
    """stones laid in courses with a dark joint between each, their run broken so no joint lies over
    another, its foot ragged so it sinks into the cobbles round it"""
    array = canvas(width + 2, height + 2)
    for y, tall in courses(height, chance, low, high):
        x = chance.randint(-8, 0)
        while x < width:
            long = chance.randint(max(10, tall), max(14, tall * 2 + 4))
            start, end = max(0, x), min(width, x + long)
            sag = chance.randint(0, 3) if y + tall >= height - 2 else 0
            if end - start >= 5:
                ramp = SANDSTONE if chance.random() < grey else LATERITE
                stone(array, (start + 1, y + 1), (end - start, max(4, tall - sag)), chance, ramp)

            x += long + 1

    return outlined(array, TEAL[5])


def lit_rim(array, tone=None):
    """the warm sun along the top edge of whatever is drawn"""
    solid = array[..., 3] > 0
    for x in range(array.shape[1]):
        column = np.nonzero(solid[:, x])[0]
        if column.size:
            array[column[0], x] = rgba(tone or LIT[0])

    return array
