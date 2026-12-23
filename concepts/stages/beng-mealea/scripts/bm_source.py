"""A Beng Mealea painting by its name, cleared of its magenta and put onto its own pixels."""
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize/src'))
from pixelize import Colours, Options, pixelize  # noqa: E402

RAW = Path.home() / 'ComfyUI-Shared/output'
CACHE = Path(os.environ.get('BM_CACHE', Path(tempfile.gettempdir()) / 'beng-mealea-pixels'))
SKEW = 0.05
# no sheet but the loot's was painted in pixels this big: a guess over it is wrong
BIGGEST = 10
COARSE = ('loot',)

# sheets whose own pixels Pixelize cannot find, finds far too big, or finds taller than wide
WIDTHS = {
    'boss-b': 128, 'dugout-r2b': 342, 'fall-vault-r2b': 456, 'field-far': 504, 'field-near': 504, 'library': 274,
    'library-b': 274, 'moat-far': 504, 'moat-mid': 504, 'moat-surface': 504, 'naga-rail': 327, 'roofs-far': 504,
    'sky-heap-b': 504, 'sky-roofs': 504, 'tile-bank-blocks': 236, 'tile-cause-fringe-b': 232,
    'tile-pass-fringe-r2': 236,
}


def raw_path(name):
    """`raft` is round 1's, `raft-r2` and `raft-r2b` round 2's; a path is taken as it is."""
    if str(name).endswith('.png'):
        return Path(name)

    folder = RAW / 'round-2/beng-mealea' if '-r2' in name else RAW / 'beng-mealea'

    return folder / f'bm-{name}_00001_.png'


def painting(name):
    return Image.open(raw_path(name)).convert('RGB')


def backdrop_colour(rgb):
    edges = [rgb[:6], rgb[-6:], rgb[:, :6], rgb[:, -6:]]
    border = np.concatenate([edge.reshape(-1, 3) for edge in edges]).astype(int)
    red, green, blue = border.T
    pink = border[(red > green + 60) & (blue > green + 30)]
    if len(pink) < 400:
        raise ValueError('not painted on magenta: take it whole with `keyed=False`')

    return np.median(pink, axis=0)


def cleared(picture):
    """Clear before Pixelize, or the backdrop eats colours and leaves a purple rim."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    away = np.abs(rgb - backdrop_colour(rgb)).sum(-1)
    clear = (away < 90) | ((red > green + 60) & (blue > green + 45))

    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    rim = ~clear & (red > green + 14) & (blue > green + 22)
    dark = np.minimum(np.minimum(red, green), blue)
    out[rim] = np.dstack([dark, dark, np.minimum(dark + 10, 255), np.full_like(dark, 255)])[rim]
    out[clear] = 0

    return Image.fromarray(out)


def checked(name, picture, result, width):
    guessed = result.pixel is None or result.pixel > BIGGEST and name not in COARSE
    if guessed and width is None:
        raise ValueError(f'{name} has no pixels of its own to find: give it a width in WIDTHS')

    skew = result.image.width / result.image.height / (picture.width / picture.height) - 1
    if abs(skew) > SKEW:
        raise ValueError(f'{name} came out {skew:+.0%} skewed: give it a width in WIDTHS')

    return result.image


def snapped(name, width=None, colours=64, keyed=True):
    """The painting on its own pixels, or `width` across. `keyed` False keeps the whole picture: a
    sky, a back wall, light on black. Kept in BM_CACHE, so a rerun is quick."""
    width = width or WIDTHS.get(name)
    kind = 'key' if keyed else 'whole'
    done = CACHE / f'{raw_path(name).stem}-w{width or "own"}-c{colours}-{kind}.png'
    if done.exists():
        return Image.open(done).convert('RGBA')

    picture = painting(name)
    ready = cleared(picture) if keyed else picture
    result = pixelize(ready, Options(width=width, colours=Colours('none', colours)))
    image = checked(name, picture, result, width).convert('RGBA')
    CACHE.mkdir(parents=True, exist_ok=True)
    image.save(done)

    return image
