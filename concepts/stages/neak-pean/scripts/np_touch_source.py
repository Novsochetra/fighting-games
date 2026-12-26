"""Hand repairs on a cut-out before it is toned into its many pictures: the raft in every light, the
wall lamp and its four flames. One repair in ../touch/sources/ then reaches all of them.

    return mended(picture, 'raft')                               # in the cutter, before the first tone
    np_touch_source.py take raft /tmp/raft.png /tmp/raft-mended.png    # the cut-out as it was opened, and as it is now
"""
import json
import sys

import numpy as np
from PIL import Image

from np_touch import TOUCH, colour, noted, pixels_of, word

SOURCES = TOUCH / 'sources'


def note_of(name):
    return SOURCES / f'{name}.json'


def known(name):
    return json.loads(note_of(name).read_text())['pixels'] if note_of(name).exists() else []


def mended(picture, name):
    """Only where the cut-out still is what the hand saw: a flame over it keeps its own pixels."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    pixels[pixels[..., 3] == 0] = 0
    for x, y, was, now in known(name):
        if word(pixels[y, x]) == was:
            pixels[y, x] = colour(now)

    return Image.fromarray(pixels)


def take(name, seen, edited):
    before, after = pixels_of(seen), pixels_of(edited)
    if before.shape != after.shape:
        sys.exit(f'{name} is {before.shape[1]}x{before.shape[0]}, the edit {after.shape[1]}x{after.shape[0]}')

    rows = [[int(x), int(y), word(before[y, x]), word(after[y, x])] for y, x in np.argwhere((before != after).any(-1))]
    SOURCES.mkdir(parents=True, exist_ok=True)
    note_of(name).write_text(noted((before.shape[1], before.shape[0]), sorted(rows)))
    print(f'{name}: {len(rows)} pixels repaired')


if __name__ == '__main__':
    _, order, *rest = sys.argv
    if order != 'take':
        sys.exit(__doc__)

    take(*rest)
