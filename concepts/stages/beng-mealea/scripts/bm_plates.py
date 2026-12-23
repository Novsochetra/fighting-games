"""First cuts of Beng Mealea's skies, far strips, back walls and water from the raw paintings, so every
zone has a place to stand in; each zone's builder makes them again.

    ~/flux3-env/bin/python bm_plates.py            # all of them
    ~/flux3-env/bin/python bm_plates.py back-moat  # some

A plate is 504 x 216 and opaque; a strip is 1008 x 216, one painting twice end to end.
"""
import sys

import numpy as np
from PIL import Image

from bm_art import fitted, graded, olive_leaves, onto, palette_of, save, snapped, toward, without_black, without_purple
from bm_inks import HAZE, OUTLINE, WATER
from bm_kit_matter import noise

WIDE, TALL = 504, 216
# the shade a gallery's inside is seen in
GLOOM = (52, 70, 92)
FOLDER = 'backdrops/beng-mealea'


def folded(image, zone, colours=30, leaves=True):
    lifted = without_black(image, OUTLINE[zone])
    clean = without_purple(olive_leaves(lifted) if leaves else lifted)

    # folding mixes a few plums back in
    return without_purple(onto(clean, palette_of([clean], colours)))


def at_foot(image, foot, height=TALL):
    """The strip with its last painted row on `foot`, the rows under it left clear."""
    box = image.getchannel('A').getbbox()
    out = Image.new('RGBA', (image.width, height))
    out.paste(image.crop((0, box[1], image.width, box[3])), (0, foot + 1 - (box[3] - box[1])))

    return out


def twice(image):
    out = Image.new('RGBA', (image.width * 2, image.height))
    for x in (0, image.width):
        out.paste(image, (x, 0))

    return out


def plate(painting, zone, look=None, leaves=False):
    image = snapped(painting, width=WIDE, keyed=False).crop((0, 0, WIDE, TALL))

    return folded(graded(image, **(look or {})), zone, leaves=leaves)


def strip(painting, zone, foot, haze, rows=None, look=None, leaves=True):
    """`rows` are the painting's own (of 672) that are kept."""
    image = snapped(painting, width=WIDE)
    top, bottom = [round(row * WIDE / 1568) for row in rows or (0, 672)]
    kept = image.crop((0, top, WIDE, bottom))
    aired = toward(graded(kept, **(look or {})), HAZE[zone], haze)

    return at_foot(folded(twice(aired), zone, leaves=leaves), foot)


def temple():
    """The heart of the far shore half as large again: what he sails toward."""
    image = snapped('moat-far', width=756).crop((180, 20, 600, 217))

    near = at_foot(folded(toward(image, HAZE['moat'], 0.22), 'moat'), 172)

    return Image.fromarray(np.where(ragged(near.size)[..., None], np.asarray(near), 0).astype(np.uint8))


def ragged(size, reach=90):
    """Whole in its middle, thinning out in clumps toward both sides, so no edge of a picture shows."""
    width, height = size
    x = np.arange(width)
    cover = np.clip(np.minimum(x, width - 1 - x) / reach, 0, 1)[None]
    clumps = noise((width, height), (18, 12), 5) * 0.5 + 0.5

    return clumps < cover * 1.5


def gallery(zone, haze):
    """The inside of the galleries: one flat wall of pilasters, windows and a doorway, even in light."""
    image = snapped('pass-back', width=WIDE, keyed=False).crop((0, 0, WIDE, TALL))
    pixels = np.asarray(image.convert('RGBA')).astype(float)
    light = pixels[..., :3].mean((0, 2))
    even = np.convolve(np.pad(light, 60, mode='edge'), np.ones(121) / 121, 'valid')
    pixels[..., :3] *= (even.mean() / even)[None, :, None]
    # its doorways open on more gallery in the shade, never on black
    dark = pixels[..., :3].max(-1) < 62
    pixels[dark, :3] = pixels[dark, :3] * 0.35 + np.array(GLOOM) * 0.75
    level = Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))

    return folded(toward(level, HAZE[zone], haze), zone)


def gallery_back():
    # the wall behind the roofs' bays stands 80 rows tall over the gallery's floor
    return gallery('pass', 0.1).crop((0, 58, WIDE, 142))


def surface(width, rows, tones):
    """The moat's painted water, its light laid onto `tones` of the moat's own ramp, far to near."""
    top, height = rows
    image = snapped('moat-surface', width=WIDE, keyed=False).crop((0, top, WIDE, top + height)).convert('RGB')
    light = np.asarray(image) @ np.array([0.3, 0.59, 0.11])
    # the painting is darker where trees stand in it: every column at one light, so the strip repeats
    light -= light.mean(0, keepdims=True)
    light = np.clip(light / (4 * light.std()) + 0.5, 0, 1)
    ramp = WATER['moat'][tones[0]:tones[1]]
    away = np.linspace(0.3, -0.12, height)[:, None]
    share = np.clip(light * 0.8 + away + noise((WIDE, height), (22, 2), 4) * 0.12, 0, 1)
    colours = ramp[(share * (len(ramp) - 1)).round().astype(int)]
    pixels = np.dstack([colours, np.full(share.shape, 255)]).astype(np.uint8)

    return fitted(Image.fromarray(pixels), width, height)


def moat_water():
    """The open water from the far shore's foot to the bottom of the screen."""
    return at_foot(twice(surface(WIDE, (24, 52), (2, 7))), TALL - 1)


def swell():
    """The near water, seen through: whole at its foot and thinning out to its line."""
    pixels = np.asarray(surface(432, (70, 20), (1, 5))).copy()
    pixels[..., 3] = np.linspace(110, 215, 20).round()[:, None]

    return Image.fromarray(pixels)


PLATES = {
    'back-moat': lambda: plate('sky-moat', 'moat', dict(saturation=1.25)),
    'back-field': lambda: plate('field-back', 'field', dict(saturation=1.1), leaves=True),
    'back-roofs': lambda: plate('sky-roofs', 'roof', dict(saturation=1.2)),
    'back-heap': lambda: plate('sky-heap', 'heap'),
    'moat-far': lambda: strip('moat-far', 'moat', 170, 0.4, (0, 452)),
    'moat-temple': temple,
    'field-far': lambda: strip('field-far', 'field', 196, 0.42, (0, 640)),
    'roofs-far': lambda: strip('roofs-far', 'roof', 200, 0.4, (40, 520), dict(multiply=(1.12, 1.0, 0.8), lift=14)),
    'pass-back': lambda: twice(gallery('pass', 0.12)),
    'heap-skyline': lambda: strip('heap-skyline', 'heap', 200, 0.3, (0, 590), leaves=False),
    'gallery-back': gallery_back,
    'moat-water': moat_water,
    'lake': lambda: surface(504, (44, 48), (1, 6)),
}

if __name__ == '__main__':
    for name in sys.argv[1:] or [*PLATES, 'lake-front']:
        picture = swell() if name == 'lake-front' else PLATES[name]()
        print(save(picture, f'{FOLDER}/{name}.png', soft=name == 'lake-front'), picture.size)
