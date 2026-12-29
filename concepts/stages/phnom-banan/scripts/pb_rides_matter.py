"""The matter the rides' shafts are cut in: the slate of the Deep, the limestone of the Shrine Cave and
the masonry of the summit, as the zones' own kits lay them, over a picture of any size.

A matter is a pair: tones on a ramp (0 the darkest) and, pixel by pixel, which of `RAMPS` they are on.
It turns into colours only at the very end (`painted`), so shade and lamplight are steps on a ramp.
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, CACHE
from pb_kit_cave_flow import flow_field, hung_drips, stains
from pb_kit_cave_matter import calmed, noise, paint, ramp
from pb_kit_cave_slate import bedded, pieces, shaded
from pb_kit_deep import AMBER, FILL, GUANO, SLATE, UMBER
from pb_kit_shrine import CREAM, MINT, OCHRE, PALE

LATERITE = ramp('#1c2e34', '#30383a', '#4f423b', '#744c3a', '#955c40', '#b2764e', '#cf9860', '#ecc47e', '#f1d38c')
SANDSTONE = ramp('#1b2f36', '#2f4144', '#4b5651', '#6d6c5e', '#918970', '#b3a47e', '#d4bc88', '#f1d38c', '#f1d38c')
MOSS = ramp('#1c2e34', '#1f3330', '#30422f', '#465434', '#606b3b', '#818646', '#b3a47e', '#d4bc88', '#f1d38c')
# the lit air over the Deep, as its own far wall is painted
MIST = ramp('#13232a', '#1f333b', '#2c444d', '#3b6979', '#427c89', '#5b9ba3', '#7ebabc', '#a8d4cc', '#d8efe2')
NAMES = ('slate', 'umber', 'amber', 'guano', 'cream', 'pale', 'mint', 'ochre', 'laterite', 'sandstone', 'moss', 'mist')
RAMPS = np.array([SLATE, UMBER, AMBER, GUANO, CREAM, PALE, MINT, OCHRE, LATERITE, SANDSTONE, MOSS, MIST])
KIND = {name: number for number, name in enumerate(NAMES)}
# what each stone turns to where a flame lights it
WARMED = np.array([KIND[name] for name in ('umber', 'amber', 'amber', 'guano', 'ochre', 'ochre', 'cream', 'ochre', 'laterite', 'sandstone', 'sandstone', 'mist')])


def kept(name, make):
    """A matter that takes long to lay, laid once: `make` runs only when the cache has none by that name."""
    path = CACHE / f'ride-{name}.npz'
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        tones, kinds = make()
        np.savez_compressed(path, tones=tones.astype(np.float32), kinds=kinds.astype(np.uint8))
    laid = np.load(path)

    return laid['tones'].astype(float), laid['kinds'].astype(int)


def slate(size, seed):
    return kept(f'slate-{size[0]}-{size[1]}-{seed}', lambda: beds(size, seed))


def beds(size, seed, warm=0.75, spec=FILL):
    """Tipped and broken beds, an umber or an amber one here and there, that wrap across the picture."""
    many = round(size[0] * size[1] / 5000)
    one = pieces(size, many, seed)
    tones, bed = shaded(one, bedded(one, spec), spec, seed + 3)
    turn = noise(size, (90, 80), seed + 7) + 0.5 * np.random.default_rng(seed + 9).normal(0, 1, bed.max() + 1)[bed]
    kinds = np.where(turn > warm + 0.75, KIND['amber'], np.where(turn > warm, KIND['umber'], KIND['slate']))

    return calmed(tones), kinds


def flowstone(size, count, seed, drips=60):
    """Cream limestone, shelf over shelf: `count` of them to the picture."""
    tones, field = flow_field(size, count, seed, dict(base=4.0, flute=0.7))
    tones = calmed(hung_drips(tones, field, drips, seed))
    where = noise(size, (80, 70), seed + 23) + 0.3 * noise(size, (6, 60), seed + 24)
    kinds = np.where(where > 0.45, KIND['mint'], np.where(where > 0.1, KIND['pale'], KIND['cream']))

    return tones, np.where(stains(size, field, seed + 33), KIND['ochre'], kinds)


def of_kit(kit, size, start, names):
    """A zone's own wall laid over the picture, whose first pixel is the world's `start`."""
    wall = np.asarray(Image.open(BACKDROPS / f'fill-pb-{kit}.png').convert('RGB')).astype(int)
    column = (np.arange(size[0]) + start[0]) % wall.shape[1]
    row = (np.arange(size[1]) + start[1]) % wall.shape[0]
    laid = wall[np.ix_(row, column)]
    ramps = RAMPS[[KIND[name] for name in names]].reshape(-1, 3).astype(int)
    colours, places = np.unique(laid.reshape(-1, 3), axis=0, return_inverse=True)
    best = np.abs(colours[:, None] - ramps[None]).sum(-1).argmin(1)[places.reshape(-1)].reshape(laid.shape[:2])

    return (best % 9).astype(float), np.array([KIND[name] for name in names])[best // 9]


def deep_wall(size, start):
    """The kit's fill darkens the deeper it lies, and a shaft ends with its last rows on its first ones,
    the roof's: those are brought up to the roof's light, or the dark would stop on a line."""
    tones, kinds = of_kit('deep', size, start, ('slate', 'umber', 'amber', 'guano'))
    levels = np.convolve(np.pad(tones.mean(1), 8, 'edge'), np.ones(17) / 17, 'valid')
    roof = np.arange(size[1]) + start[1] >= 0

    return tones + np.clip(1.6 - levels, 0, 1.4)[:, None] * ~roof[:, None], kinds


def shrine_wall(size, start):
    return of_kit('shrine', size, start, ('cream', 'pale', 'mint', 'ochre'))


def summit_wall(size, start):
    return of_kit('summit', size, start, ('laterite', 'sandstone', 'moss'))


def where(mask, one, other):
    return np.where(mask, one[0], other[0]), np.where(mask, one[1], other[1])


def lamplight(size, lamps):
    """How much flame light falls on each pixel: 0 to about 1.5. A lamp is (x, row, reach, strength)."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    light = np.zeros((size[1], size[0]))
    for spot_x, row, reach, strength in lamps:
        far = np.hypot(x - spot_x, (y - row) * 1.1) / reach
        light = np.maximum(light, strength * np.clip(1 - far, 0, 1) ** 1.25)

    return light


def lit(matter, light, seed=5):
    """Stone in lamplight: some steps up its ramp, and warm where the light is strong."""
    tones, kinds = matter
    size = tones.shape[::-1]
    edge = light + noise(size, (21, 7), seed) * 0.2 + noise(size, (5, 4), seed + 1) * 0.08

    return tones + light * 1.5, np.where(edge > 0.42, WARMED[kinds], kinds)


def painted(matter):
    return paint(matter[0], RAMPS, matter[1])
