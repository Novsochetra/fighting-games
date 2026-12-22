"""How the old water gate's bricks are finished: its arches' rings, the light on its faces and the stones of
its kerbs (`pd_zone_canal_gate.py` has the walls, `_gate_wear.py` the weather, `_gate_foot.py` the water)."""
import numpy as np

from pd_back_water_fields import tones

WIDTH, HEIGHT = 218, 139
TOP = 62
# the picture's row of the water, and of each walked top: 64 and 88 over the ferry's deck
LINE = 188 - TOP
LOW, HIGH = 184 - 64 - TOP, 184 - 88 - TOP
COURSE = 4
STONE = tones('23282a', '3d4543', '5b645c', '7c8576', '9aa28e', 'bcc2aa')


def inside(arch, grow=0):
    """The opening under an arch, or with `grow` the ring of bricks round it."""
    middle, half, spring, rise = arch
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    across = (columns - middle + 0.5) / (half + grow)
    up = (spring - rows) / (rise + grow)

    return np.where(rows < spring, across ** 2 + up ** 2 < 1, np.abs(across) < 1)


def tinted(pixels, where, share):
    pixels[where, :3] = np.clip(pixels[where, :3] * np.array(share), 0, 255).astype(np.uint8)


def moved(mask, down=0, right=0):
    out = np.zeros_like(mask)
    rows, columns = mask.shape
    out[max(down, 0):rows + min(down, 0), max(right, 0):columns + min(right, 0)] = \
        mask[max(-down, 0):rows - max(down, 0), max(-right, 0):columns - max(right, 0)]

    return out


RING = [np.array(tone) for tone in ((126, 88, 82), (146, 102, 92), (112, 80, 78), (158, 114, 100), (134, 106, 98))]


def ringed_arch(pixels, mask, arch):
    """The arch's own bricks stood on end round the opening, each its own tone with a dark joint after
    it, lit on the arch's left shoulder and in shade under the right."""
    middle, half, spring, rise = arch
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    ring = inside(arch, 7) & ~inside(arch) & mask & (rows < spring + 1)
    angle = np.arctan2((spring - rows) / (rise + 3), (columns - middle + 0.5) / (half + 3)) / np.pi
    along = np.clip(angle, 0, 1) * 17
    for which in range(18):
        brick = ring & (np.floor(along).astype(int) == which)
        pixels[brick, :3] = np.clip(RING[which * 3 % 5] * (0.82 + 0.02 * which), 0, 255)
        tinted(pixels, brick & (along % 1 < 0.2), (0.45, 0.45, 0.5))

    tinted(pixels, ring & ~inside(arch, 6), (0.42, 0.42, 0.48))
    lip = ring & (moved(inside(arch), 1) | moved(inside(arch), -1) | moved(inside(arch), 0, 1) | moved(inside(arch), 0, -1))
    tinted(pixels, lip & (columns < middle), (0.5, 0.52, 0.6))
    tinted(pixels, lip & (columns >= middle), (1.3, 1.24, 1.14))


def lit_faces(pixels, mask):
    """Its left edges take the light and its right ones lose it."""
    left = mask & ~moved(mask, 0, 1)
    right = mask & (~moved(mask, 0, -1) | ~moved(mask, 0, -2) | ~moved(mask, 0, -3))
    under = mask & ~moved(mask, -1)
    tinted(pixels, right, (0.62, 0.64, 0.72))
    tinted(pixels, left, (1.34, 1.28, 1.18))
    tinted(pixels, under, (0.5, 0.5, 0.58))


def kerb(pixels, span, top, chance, gone=()):
    """The stones laid along a walked top: slabs of every length and thickness, chipped and stained, one
    gone here and there, and their shade on the bricks."""
    left, right = span
    x = left
    which = 0
    while x < right:
        long = min(int(chance.integers(10, 22)), right - x)
        long = right - x if right - x - long < 7 else long
        if which not in gone:
            slab(pixels, (x, top), (long, 6 + int(chance.random() < 0.5)), chance)
        x += long
        which += 1

    shade = pixels[top + 8:top + 11, left:right]
    shade[..., :3] = (shade[..., :3] * np.array([0.42, 0.6, 0.8])[:, None, None]).astype(np.uint8)


# the low kerb's stones as they lie, no two together of one length; two have lost a corner: columns from the kerb's end
CAPS = [9, 17, 8, 22, 12, 19, 13]
CHIPPED = ((25, 1), (54, -1))


def capped(pixels, corner):
    """The low kerb laid again over the first, long stones and short ones."""
    chance = np.random.default_rng(5)
    left, top = corner
    pixels[top:top + 7, left:left + sum(CAPS)] = pixels[top + 7, left:left + sum(CAPS)]
    x = left
    for long in CAPS:
        slab(pixels, (x, top), (long, 6 + int(chance.random() < 0.5)), chance)
        x += long

    for column, way in CHIPPED:
        for down, wide in enumerate((3, 2, 1)):
            for step in range(wide):
                pixels[top + down, left + column + step * way] = 0
            pixels[top + down, left + column + wide * way] = (*STONE[2], 255)


def slab(pixels, corner, size, chance):
    """Pale on its top edge and its left end, pitted, its corners worn round."""
    (x, top), (long, thick) = corner, size
    stains = np.repeat(chance.integers(-1, 1, long // 3 + 1), 3)[:long]
    for column in range(long):
        for row in range(thick):
            tone = (5, 4, 3, 3, 2, 2, 1)[row] + (stains[column] if row else 0)
            tone -= chance.random() < 0.1
            tone += column == 0 and 0 < row < thick - 1
            tone = 0 if row == thick - 1 or column == long - 1 else int(np.clip(tone, 1, 5))
            pixels[top + row, x + column] = (*STONE[tone], 255)

    for column in (0, long - 1):
        pixels[top, x + column] = 0
    for _ in range(int(chance.integers(0, 3))):
        nick = x + int(chance.integers(2, long - 2))
        pixels[top, nick:nick + 2] = 0
        pixels[top + 1, nick:nick + 2] = (*STONE[2], 255)
