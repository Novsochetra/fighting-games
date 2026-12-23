"""The blocks of a kit's wall told from one another by the light on them, and one of them cut out whole
(bm_scene_hoist_rim.py)."""
import numpy as np
from PIL import Image, ImageDraw

from bm_pieces import labelled


def blocks_of(light, core=0.42, joint=0.24, grows=4):
    """A number for each block: its lit core first, then what is round that as far as its joints."""
    labels, count = labelled(light > core)
    for _ in range(grows):
        for down, across in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            beside = np.roll(labels, (down, across), (0, 1))
            labels = np.where((labels == 0) & (light > joint), beside, labels)

    return labels, count


def middles(labels, count):
    """The row and the column of each block's middle."""
    sizes = np.maximum(np.bincount(labels.ravel(), minlength=count + 1), 1)

    return tuple(np.bincount(labels.ravel(), place.ravel(), count + 1) / sizes for place in np.indices(labels.shape))


def cut_out(wall, corners, line, darker=1.0):
    """The block between its `corners` on the wall, with a dark line all round it where the joint was."""
    left, top = (min(each) - 1 for each in zip(*corners))
    right, foot = (max(each) + 2 for each in zip(*corners))
    mask = Image.new('1', (right - left, foot - top))
    ImageDraw.Draw(mask).polygon([(x - left, y - top) for x, y in corners], fill=1)
    block = np.asarray(mask)
    whole = np.logical_or.reduce([np.roll(block, step, axis) for axis in (0, 1) for step in (-1, 0, 1)])
    tones = np.where(block[..., None], wall[top:foot, left:right] * darker, line)

    return Image.fromarray(np.dstack([tones.round(), np.where(whole, 255, 0)]).astype(np.uint8))
