"""The far side of the hollow: a ring of giants, no two of one size or one bearing, on the heap's far rim. One so
tall that its crown is out of the picture (bm_scene_sanctuary_yonder.py), one long dead and leaning, one of which only
the crown shows over the stones, and between them the last tower of the temple (bm_scene_sanctuary_tower.py). All of it
the paler the nearer it is to the light that is left along the ground."""
import numpy as np
from PIL import Image, ImageDraw

from bm_art import graded, halved, onto, palette_of, snapped, without_specks
from bm_inks import LEAF, STONE
from bm_kit_matter import ramp
from bm_pieces import WEIGHTS
from bm_scene_field_roots import limb
from bm_scene_sanctuary_heaps import TALL, heap
from bm_scene_sanctuary_sky import evening
from bm_scene_sanctuary_tower import tower
from bm_scene_sanctuary_trees import BARK, barky, inside
from bm_scene_sanctuary_yonder import yonder

# out of the painted skyline (bm-heap-skyline): each as the corners of what is cut
LESSER = ((388, 60), (400, 40), (420, 24), (450, 16), (480, 20), (505, 34), (523, 56), (523, 74), (508, 94), (478, 102), (468, 112), (464, 160), (448, 160), (448, 112), (432, 96), (406, 88), (390, 72))
# light steps of the painting on the hour's ramps
LEAVES = ((14, 0), (40, 0.7), (62, 1.6), (85, 2.6), (110, 3.4))
WOOD = ((30, 0.6), (80, 1.8), (130, 2.8), (180, 3.7), (225, 4.6))
MIST = (100, 176, 172)
# the tower stands to the left of the moon, and the tallest tree to the left of that
TOWER_AT, TREE_AT = (149, 58), (66, -14)
FAR = ((20, (9, 14), (6, 9), (0, 8, -12, 20)), (150, (6, 10), (4, 7), (0, 14, -20, 35)), (360, (3, 6), (3, 4), (0, 30)))


def cut(corners):
    sheet = snapped('heap-skyline')
    pixels = np.asarray(sheet).copy()
    pixels[~inside(sheet.size, corners)] = 0
    left, top = np.min(corners, 0)
    right, bottom = np.max(corners, 0)

    return without_specks(Image.fromarray(pixels).crop((left, top, right, bottom)), 20)


def on_steps(image, steps, colours):
    pixels = np.asarray(image).copy()
    at, to = zip(*steps)
    names = np.interp(pixels[..., :3] @ WEIGHTS, at, to).round().astype(int)
    pixels[..., :3] = colours[names]
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def tree(corners, crown_foot):
    """Leaves and bark each on their own ramp: under `crown_foot` nothing is a leaf."""
    whole = cut(corners)
    pixels = np.asarray(whole)
    rows = np.arange(whole.height)[:, None]
    bark = barky(pixels[..., :3].astype(float)) & (rows > crown_foot - 12) | (rows > crown_foot)
    leaves, wood = (np.asarray(on_steps(whole, steps, colours)) for steps, colours in ((LEAVES, LEAF['heap']), (WOOD, BARK)))

    return Image.fromarray(np.where(bark[..., None], wood, leaves))


# the dead tree between the tower and the moon, on the screen's own columns and rows from its foot up: (column, row, half its
# width). Its stem, its three boughs, and what is left of their twigs
SNAG = (
    ((205, 136, 3.7), (206, 122, 2.8), (210, 108, 2.3), (211, 99, 2)),
    ((211, 101, 1.9), (206, 93, 1.5), (203, 88, 1.1), (197, 82, 0.6)),
    ((211, 101, 1.9), (215, 91, 1.5), (214, 83, 1.1), (218, 75, 0.6)),
    ((210, 109, 1.7), (218, 103, 1.4), (223, 95, 1), (229, 91, 0.6)),
    ((204, 90, 0.8), (200, 91, 0.6), (196, 89, 0.5)), ((215, 87, 0.7), (210, 82, 0.5), (210, 78, 0.5)), ((222, 98, 0.8), (223, 90, 0.6), (225, 86, 0.5)),
    ((208, 115, 0.9), (201, 110, 0.7), (198, 109, 0.5)),
)
SNAG_BARK = ramp('#1a4a60', '#24617a', '#37808c', '#6bb0a8')


def snag(size, pad):
    """Dead for years, no leaf on it: against the last of the day all of it is one dark shape, with the moon down its right side."""
    light = np.full(size[::-1], np.nan)
    for i, points in enumerate(SNAG[::-1]):
        limb(light, [(x + pad, row, half) for x, row, half in points], 3 + i, 0.5, contrast=-0.36, grain=0.05, ink=0.5)

    solid = ~np.isnan(light)
    tones = np.select([light > 0.72, light > 0.52, light > 0.36], [3, 2, 1], 0)

    return Image.fromarray((np.dstack([SNAG_BARK[tones], np.full(solid.shape, 255)]) * solid[..., None]).astype(np.uint8))


def air_before(rows):
    """The evening itself high up, and low down the mist that stands in the hollow."""
    low = np.clip((rows - 96) / 40, 0, 1)[:, None]

    return evening()[rows] * (1 - low) + np.array(MIST) * low


def aired(image, share, top=0, more=0.0):
    """That much of the evening that is behind it lies before it too: a thing far off goes to the sky's own colour,
    row by row. `more` is added down to the foot."""
    pixels = np.asarray(image).astype(float)
    rows = np.clip(np.arange(image.height) + top, 0, TALL - 1)
    air = air_before(rows)[:, None]
    much = (share + more * np.clip((rows - 90) / 60, 0, 1))[:, None, None]
    pixels[..., :3] += (air - pixels[..., :3]) * much
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def closed(stones):
    """No sky between two stones of a heap: under its back whatever is open is its own dark."""
    pixels = np.asarray(stones).copy()
    under = np.maximum.accumulate(pixels[..., 3] > 0, 0) & (pixels[..., 3] == 0)
    pixels[under] = (*STONE['heap'][2].astype(int), 255)

    return Image.fromarray(pixels)


def rim(width, pad):
    """All of it on one strip, `pad` columns more than the screen on either side: hindmost first."""
    def strip(picture, x, top, share=0, more=0.12):
        out = Image.new('RGBA', (width, TALL))
        shown = aired(picture, share, top, more) if share else picture
        out.alpha_composite(shown.crop((0, max(0, -top), shown.width, min(shown.height, TALL - top))), (x + pad, max(0, top)))

        # deeper in colour than the haze leaves it, or so much of one tone is grey
        return graded(out, (0.94, 1.0, 1.03), 1.1) if share else out

    stones = lambda points, seed: closed(heap(width, [(x + pad, row) for x, row in points], FAR, seed))
    layers = [
        strip(halved(tree(LESSER, 88)), 232, 84, 0.7),
        strip(yonder(), *TREE_AT),
        strip(tower(), *TOWER_AT, 0.05, 0.72),
        aired(snag((width, TALL), pad), 0.04, 0, 0.3),
        strip(stones([(110, 118), (136, 124), (152, 132), (168, 142), (184, 146), (200, 143), (210, 134), (222, 127), (236, 129), (250, 134), (272, 128), (304, 122)], 21), -pad, 0, 0.56),
    ]
    out = layers[0]
    for layer in layers[1:]:
        out.alpha_composite(layer)

    return onto(out, palette_of([out], 26))
