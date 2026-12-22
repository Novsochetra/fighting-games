"""How pd_dress_water.py gets one thing off a sheet at the exact width it is seen at.

`cut` finds a thing by its number in reading order (row by row, left to right) on the painting's own
pixels, lifts it off the painting alone, and only then runs Pixelize, so each piece gets the whole
of its 16 colours and its edges fall on whole pixels.
"""
import subprocess
from functools import lru_cache

import numpy as np
from PIL import Image

from pd_art import CACHE, PIXELIZE, SPRITE_COLOURS, cleared, grown, labelled, painting, raw_path, trimmed


@lru_cache(maxsize=None)
def things(name, gap=2):
    """The own-pixel masks of a painting's things, in reading order."""
    solid = np.asarray(painting(name))[..., 3] > 0
    labels, count = labelled(grown(solid, gap // 2))
    masks = [(labels == label) & solid for label in range(1, count + 1)]
    masks = [mask for mask in masks if mask.sum() >= 12]
    middle = solid.shape[0] / 2

    def reading_order(mask):
        rows, columns = np.nonzero(mask)

        return ((rows.min() + rows.max() + 1) / 2 > middle, columns.min())

    return sorted(masks, key=reading_order)


def box_of(mask):
    rows, columns = np.nonzero(mask)

    return columns.min(), rows.min(), columns.max() + 1, rows.max() + 1


def flooded(picture, away=100):
    """Clears only the backdrop that reaches the edge, so a red check on a crimson backdrop stays."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    backdrop = np.median(np.concatenate([rgb[:3].reshape(-1, 3), rgb[-3:].reshape(-1, 3)]), axis=0)
    like = np.abs(rgb - backdrop).sum(-1) < away
    reached = np.zeros(like.shape, bool)
    reached[[0, -1]] = like[[0, -1]]
    reached[:, [0, -1]] = like[:, [0, -1]]
    before = -1
    while reached.sum() != before:
        before = reached.sum()
        reached = grown(reached, 1) & like

    pixels = np.dstack([rgb, np.where(grown(reached, 1), 0, 255)]).astype(np.uint8)
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def filled(mask):
    """A mask with its holes: what the edge cannot reach is part of the thing."""
    outside = np.pad(~mask, 1, constant_values=True)
    reached = np.zeros(outside.shape, bool)
    reached[0] = True
    before = -1
    while reached.sum() != before:
        before = reached.sum()
        reached = grown(reached, 1) & outside

    return ~reached[1:-1, 1:-1]


def lifted(name, number, gap, box, key, keep=None):
    """One thing alone, on the painting's own size, cleared of its backdrop and its neighbours."""
    picture = Image.open(raw_path(name))
    own = painting(name)
    scale = picture.width / own.width
    mask = things(name, gap)[number] if number is not None else np.asarray(own)[..., 3] > 0
    left, top, right, bottom = box or box_of(mask)
    mask = np.pad(mask, 2)[top:bottom + 4, left:right + 4]
    if box is not None:
        mask[[0, 1, -2, -1]] = False
        mask[:, [0, 1, -2, -1]] = False
    if keep is not None:
        rows, columns = np.mgrid[top - 2:bottom + 2, left - 2:right + 2]
        mask &= keep(rows, columns)
    if key is flooded:
        mask = filled(mask)
    region = [round((left - 2) * scale), round((top - 2) * scale), round((right + 2) * scale), round((bottom + 2) * scale)]

    alone = key(picture.crop(region))
    near = Image.fromarray(grown(mask, 1)).resize(alone.size, Image.NEAREST)
    pixels = np.asarray(alone).copy()
    pixels[~np.asarray(near)] = 0

    return trimmed(Image.fromarray(pixels))


def cut(name, number, width, colours=SPRITE_COLOURS, gap=2, box=None, key=None, keep=None):
    """Thing `number` of a sheet, `width` game pixels across. `box` cuts a part of it (own pixels);
    `key='flood'` keeps what has the backdrop's own colour inside an outline; `keep(rows, columns)`
    marks the own pixels to keep."""
    stem = f'dw-{raw_path(name).stem}-{number}-{"".join(map(str, box or ()))}-{gap}-{key or "key"}2{keep.__name__ if keep else ""}-w{width}-c{colours}'
    done = CACHE / f'{stem}-pixel.png'
    if not done.exists():
        source = CACHE / f'{stem}.png'
        backing = cleared if key is None else flooded
        lifted(name, number, gap, box, backing, keep).save(source)
        command = [str(PIXELIZE), str(source), '--out', str(CACHE), '--colours', str(colours), '--width', str(width)]
        subprocess.run(command, check=True, capture_output=True)

    return trimmed(Image.open(done).convert('RGBA'))


def own(name, box):
    """A part of a sheet on the painting's own pixels, for what is laid stone by stone."""
    return painting(name).crop(box)
