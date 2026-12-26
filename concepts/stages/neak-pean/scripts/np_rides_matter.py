"""How the rides' pictures are kept: few colours, their alpha in the palette."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS


def indexed(picture, colours=64):
    """A palette in place of full colour: the picture's own colours where there are few enough, else
    the nearest `colours`; what is clear stays clear and what is soft keeps its softness."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    pixels[pixels[..., 3] == 0] = 0

    flat = pixels.reshape(-1, 4)
    kinds, spots = np.unique(flat, axis=0, return_inverse=True)
    if len(kinds) > 256:
        soft = flat[:, 3] == 255
        solid = Image.fromarray(flat[soft, :3][None]).quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)
        table = np.array(solid.getpalette()[: colours * 3], np.uint8).reshape(-1, 3)
        flat = flat.copy()
        flat[soft, :3] = table[np.asarray(solid).reshape(-1)]
        kinds, spots = np.unique(flat, axis=0, return_inverse=True)

    if len(kinds) > 256:
        return Image.fromarray(flat.reshape(pixels.shape), 'RGBA')

    out = Image.fromarray(spots.reshape(pixels.shape[:2]).astype(np.uint8), 'P')
    out.putpalette(kinds[:, :3].tobytes())
    out.info['transparency'] = bytes(kinds[:, 3].tolist())

    return out


def saved(picture, name, colours=64):
    """Into `assets/backdrops/neak-pean/ride/`."""
    path = BACKDROPS / 'ride' / f'{name}.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    indexed(picture, colours).save(path, optimize=True)

    return path
