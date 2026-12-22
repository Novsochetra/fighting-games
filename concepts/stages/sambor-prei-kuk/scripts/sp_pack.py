"""Keeps this mission's pictures in a palette where they have few enough colours, at a third of the bytes and
the very same pixels.

    python3 sp_pack.py [name or folder ...]      every picture of the mission without one
"""
import sys

import numpy as np
from PIL import Image

import sp_art as art

FOLDER = art.GAME / 'backdrops/sambor-prei-kuk'


def packed(path):
    before = Image.open(path)
    if before.mode == 'P':
        return 0

    values = np.asarray(before.convert('RGBA')).copy()
    values[values[..., 3] == 0] = 0
    colours, indices = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    if len(colours) > 256:
        return 0

    image = Image.fromarray(indices.reshape(values.shape[:2]).astype(np.uint8), 'P')
    # the tests' own reader takes no fewer than 8 bits a pixel, and Pillow gives a palette of 16 or less only 4
    spare = [0, 0, 0] * max(0, 17 - len(colours))
    image.putpalette(colours[:, :3].flatten().tolist() + spare)
    if colours[:, 3].min() < 255:
        image.info['transparency'] = bytes(colours[:, 3].tolist())

    was = path.stat().st_size
    trial = path.with_suffix('.trial.png')
    image.save(trial, optimize=True, bits=8)
    after = np.asarray(Image.open(trial).convert('RGBA')).copy()
    after[after[..., 3] == 0] = 0
    if trial.stat().st_size < was and np.array_equal(after, values):
        trial.replace(path)

        return was - path.stat().st_size

    trial.unlink()

    return 0


if __name__ == '__main__':
    asked = [FOLDER / name for name in sys.argv[1:]] or [FOLDER]
    files = [file for path in asked for file in (sorted(path.rglob('*.png')) if path.is_dir() else [path.with_suffix('.png')])]
    print(f'{sum(packed(file) for file in files) // 1024} KB saved over {len(files)} pictures')
