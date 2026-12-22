"""Every picture of Phnom Da's three rides, into `assets/backdrops/phnom-da/ride/`:

    ~/flux3-env/bin/python pd_rides.py [wall hoist fall cover scaffold]
"""
import sys

import numpy as np
from PIL import Image

from pd_art import save


def wall():
    from pd_rides_hoist_wall import pictures

    return pictures()


def fall():
    from pd_rides_fall_wall import pictures

    return pictures()


def cover():
    from pd_rides_cover import pictures

    return pictures()


def hoist():
    from pd_rides_hoist import pictures

    return pictures()


def passing():
    from pd_rides_passing import pictures

    return pictures()


def stations():
    from pd_rides_stations import pictures

    return pictures()


def scaffold():
    from pd_rides_scaffold import pictures
    from pd_rides_stage_top import pictures as top_pictures

    return {**pictures(), **top_pictures()}


PARTS = {'scaffold': scaffold, 'wall': wall, 'fall': fall, 'cover': cover, 'hoist': hoist, 'passing': passing, 'stations': stations}


def fewer(pixels):
    """255 colours and one for what is open."""
    flat = Image.fromarray(pixels[..., :3]).quantize(255, method=Image.Quantize.MEDIANCUT, kmeans=3, dither=0)
    if pixels[..., 3].min() == 255:
        return flat

    spots = np.asarray(flat).copy()
    spots[pixels[..., 3] == 0] = 255
    out = Image.fromarray(spots, 'P')
    out.putpalette((flat.getpalette() + [0] * 768)[:765] + [0, 0, 0])
    out.info['transparency'] = 255

    return out


def indexed(picture):
    """A palette in place of full colour: the picture's own colours where there are few enough, else
    the nearest 256 (only the walls with lamplight on them have more)."""
    pixels = np.asarray(picture)
    colours, spots = np.unique(pixels.reshape(-1, 4), axis=0, return_inverse=True)
    if len(colours) > 256:
        return fewer(pixels) if set(np.unique(pixels[..., 3])) <= {0, 255} else picture

    out = Image.fromarray(spots.reshape(pixels.shape[:2]).astype(np.uint8), 'P')
    out.putpalette(colours[:, :3].tobytes())
    out.info['transparency'] = bytes(colours[:, 3].tolist())

    return out


if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        for name, picture in PARTS[part]().items():
            path = save(indexed(picture), f'{name}.png')
            print(name, picture.size, path.stat().st_size // 1024, 'KB')
