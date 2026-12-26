"""The village's own animals: the cat on the duck house flicks its tail, the buffalo and her calf swim
under the floors with their heads held up."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_painted_swimmers import calf_paddles, cow_swims
from pd_zone_village_matter import lay

# the cat's tail in its picture: left, top, right, foot
TAIL = (0, 7, 6, 11)


def cat(lift):
    """The prowling cat from the paintings with its tail `lift` rows higher."""
    canvas = np.asarray(Image.open(home('dress/cat-prowling.png')).convert('RGBA')).copy()
    left, top, right, foot = TAIL
    tail = canvas[top:foot, left:right].copy()
    tail[:, 4:] = 0
    canvas[top:foot, left:right - 2] = 0

    return lay(canvas, tail, left, top - lift)


LIFE = {
    **{f'cow-swim-{i}': (lambda frame=i: cow_swims(frame)) for i in range(4)},
    **{f'calf-paddle-{i}': (lambda frame=i: calf_paddles(frame)) for i in range(4)},
    **{f'cat-watch-{i}': (lambda lift=i: cat(lift)) for i in range(3)},
}
