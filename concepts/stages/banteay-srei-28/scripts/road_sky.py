"""The sky of the Sugar-Palm Road: `road-plate.png`.

Run with `~/flux3-env/bin/python`. The mauve band of the painted sky turns to slate before
Pixelize, so the last colours are Pixelize's own.
"""
import numpy as np
from PIL import Image

from sd_art import BACKDROPS, CACHE, painting, raw_path

PLATE = (448, 216)


def save(picture, name):
    BACKDROPS.mkdir(parents=True, exist_ok=True)
    picture.save(BACKDROPS / name)
    print(name, picture.size, len(picture.convert('RGB').getcolors(1 << 16)), 'colours')


def toned(name, change):
    source = Image.open(raw_path(name)).convert('RGB')
    out = CACHE / f'toned-{name}.png'
    CACHE.mkdir(parents=True, exist_ok=True)
    Image.fromarray(change(np.asarray(source).astype(float)).clip(0, 255).astype(np.uint8)).save(out)

    return out


def no_mauve(rgb):
    red, green, blue = np.moveaxis(rgb, -1, 0)
    mauve = ((blue > green + 2) & (red > green - 4) & (red < 175) & (red > 70))[..., None]
    slate = np.stack([red * 0.8, green * 1.08, blue * 1.02], -1)

    return np.where(mauve, slate, rgb)


sky = painting(toned('sky-first', no_mauve), width=504, colours=24, keyed=False)
save(sky.crop((0, sky.height - PLATE[1], PLATE[0], sky.height)).convert('RGB'), 'road-plate.png')
