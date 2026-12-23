"""What hangs in the air under the edges of the Rubble Field's ground: slab ends that have slid out of their
course, moss in long beards on them, a root or two feeling its way down."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_inks import WATERS
from bm_props_matter import blank, painted, put
from bm_props_matter import outlined as edged
from bm_props_shapes import stone
from bm_scene_field_ferns import creeper
from bm_scene_field_heaps import shown
from bm_scene_field_moss import tongues
from bm_scene_field_roots import limb
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF, ROOT_BARK


def hanging(size, slabs, beards, roots, vines, seed):
    """`slabs`: (left, top, width, height)."""
    out = blank(*size)
    for i, (left, top, wide, tall) in enumerate(slabs):
        put(out, stone(wide, tall, seed + i * 7, base=0.42 - 0.03 * (i % 2), wear=1), 'stone', left, top)

    image = painted(edged(out), 'field')
    bark, green = np.full(size[::-1], np.nan), np.full(size[::-1], np.nan)
    for i, way in enumerate(roots):
        limb(bark, way, seed + 40 + i, 0.5)

    for x, top, long in vines:
        creeper(green, x, top, long, seed + x, 0.46)

    image.alpha_composite(shown(bark, ROOT_BARK))
    image.alpha_composite(shown(tongues(green, beards, seed), NEAR_LEAF))

    return onto(image, palette_of([image], 30))


def brink():
    """Under the end of the library's terrace, 60 wide: its first row lies on the slab's underside."""
    return hanging(
        (62, 36), [(4, 0, 17, 9), (20, 0, 14, 7), (36, 0, 19, 11), (52, 0, 9, 8)],
        [(2, 5, 9, 14), (22, 4, 7, 20), (44, 8, 11, 13), (55, 4, 6, 18)],
        [[(33, 1, 2), (35, 10, 1.8), (31, 18, 1.4), (34, 27, 0.8)], [(12, 4, 1.6), (15, 14, 1.2), (13, 24, 0.8)]],
        [(28, 4, 21), (50, 6, 18)], 61,
    )


# the drain under the court, where the spring's water goes: its picture's size, and the row its water stands at
DRAIN, LEVEL = (72, 28), 15


def drain():
    """Short pillars that hold the paving up, the wall behind them, water with the day on it."""
    width, tall = DRAIN
    y, x = np.mgrid[0:tall, 0:width]
    course = y // 6
    joint = (y % 6 == 0) | ((x + 7 * (course % 2)) % 14 == 0)
    stones = np.where(joint, 0.04, 0.2 + 0.05 * ((course * 3 + (x + 7 * (course % 2)) // 14) % 3))
    for left in (6, 32, 58):
        for column, tone in enumerate((0.72, 0.6, 0.5, 0.4, 0.3, 0.2, 0.08)):
            stones[:LEVEL, left + column] = tone

    out = shown(stones, HEAP_STONE)
    pixels = np.asarray(out).copy()
    deep = np.clip(np.round((y - LEVEL) / 5 + 0.4 * np.sin(x / 7 + y)), 0, 2).astype(int)
    pixels[y >= LEVEL, :3] = np.asarray(WATERS['water_moat'])[2 - np.minimum(deep, 1)][y >= LEVEL]
    for row, start, long, step in ((LEVEL, 0, 72, 4), (LEVEL + 2, 12, 9, 5), (LEVEL + 2, 40, 13, 5), (LEVEL + 4, 26, 7, 4), (LEVEL + 5, 48, 10, 4)):
        pixels[row, start:start + long, :3] = WATERS['water_moat'][step]

    return Image.fromarray(pixels)


BEARDS = {'field-brink': brink, 'field-drain': drain}
