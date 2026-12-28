"""The two tall stone walls the rides pass, put together from ChatGPT's paintings (chatgpt/request-6*.txt):
the great wall the cradle goes down (`ride/great-wall`), and the fallen heap the second one goes up
(`ride/great-heap`). Each also gives its foot, which stands in the yard as that zone's dressing.

    ~/flux3-env/bin/python -B bc_rides_tall.py [wall] [heap] [hoist]
"""
import sys

import numpy as np
from PIL import Image

from bc_art import CACHE, MISSION, graded, painting, save

PAINTED = MISSION / 'chatgpt'
SCREEN = 384
COLOURS = 56
HEAP_WIDE = 480


def stacked(parts, width):
    out = Image.new('RGBA', (width, sum(part.height for part in parts)))
    row = 0
    for part in parts:
        out.alpha_composite(part, (0, row))
        row += part.height

    return out


def into_dusk(picture, from_row, to_row, tone=(0.74, 0.86, 0.98)):
    """The lower the wall the bluer and quieter it is, so what stands before its foot stays clear."""
    values = np.asarray(picture).astype(float).copy()
    share = np.clip((np.arange(picture.height) - from_row) / (to_row - from_row), 0, 1)[:, None, None]
    values[..., :3] *= 1 + (np.array(tone) - 1) * share

    return Image.fromarray(values.round().astype(np.uint8))


def great_wall():
    upper = painting(PAINTED / 'wall-upper-broken.png', 480, COLOURS)
    lower = painting(PAINTED / 'wall-lower.png', 411, COLOURS)
    wall = graded(stacked([upper, lower], 480), (0.93, 0.99, 1.02), 0.92).crop((0, 0, SCREEN, 731))
    wall = into_dusk(wall, 380, 640)
    save(wall, 'ride/great-wall.png')
    save(wall.crop((0, 731 - 232, SCREEN, 731)), 'ride/great-wall-foot.png')


def great_heap():
    """The foot was painted with a strip of the upper picture at its top: it takes over from that row on."""
    upper = Image.open(PAINTED / 'heap-upper.png').convert('RGBA').crop((0, 0, 1536, 820))
    foot = Image.open(PAINTED / 'heap-foot-2.png').convert('RGBA')
    CACHE.mkdir(parents=True, exist_ok=True)
    whole = CACHE / 'heap-whole.png'
    stacked([upper, foot], 1536).convert('RGB').save(whole)
    heap = graded(painting(whole, HEAP_WIDE, COLOURS), (0.86, 0.97, 1.06), 0.9)
    heap = into_dusk(heap, 300, 480)
    save(heap, 'ride/great-heap.png')
    save(heap.crop((0, heap.height - 232, HEAP_WIDE, heap.height)), 'ride/great-heap-foot.png')
    print(heap.size)


def hoist():
    """The second ride's carrier: the wheel hoist, the left one of chatgpt/cradles.png."""
    both = painting(PAINTED / 'cradles.png', 340, 32)
    alone = both.crop((0, 0, 140, both.height))
    save(graded(alone.crop(alone.getbbox()), (0.92, 0.96, 1.0), 0.92), 'ride/hoist.png')


if __name__ == '__main__':
    made = {'wall': great_wall, 'heap': great_heap, 'hoist': hoist}
    for name in sys.argv[1:] or made:
        made[name]()
