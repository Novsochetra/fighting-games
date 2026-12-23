"""The giant trees that stand in a ring round the Fallen Sanctuary: cut out of the set pieces,
all in the bark and the leaves of the blue hour."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bm_art import cleared, onto, palette_of, without_specks
from bm_inks import LEAF
from bm_kit_matter import ramp
from bm_light import shifted
from bm_pieces import WEIGHTS
from bm_scene_field_roots import limb

SETS = Path(__file__).resolve().parents[1] / 'chatgpt'
# their pixels are eight of the picture's own
CELL = 8
BARK = ramp('#14303a', '#234852', '#3b676c', '#5f8a88', '#8db0a2', '#bcd2b8', '#e2ecd0')
# how light a painted colour is, and the step of the ramp it lies on: the hour takes the noon off them
LEAF_STEPS = ((30, 0), (62, 0.9), (92, 1.8), (125, 2.8), (165, 3.7), (205, 4.6))
BARK_STEPS = ((60, 0.6), (105, 1.8), (150, 2.9), (185, 3.9), (215, 4.7), (235, 5.4))
# the trunk and its roots, out of the gallery's wall they were painted on
ROOTS = ((79, 62), (79, 84), (74, 96), (64, 104), (48, 111), (29, 116), (29, 119), (133, 119), (133, 116), (124, 112), (111, 106), (102, 97), (97, 84), (97, 62))


def gridded(name):
    """A set piece on its own pixels, each the middle of the eight by eight it was drawn as."""
    pixels = np.asarray(cleared(Image.open(SETS / f'{name}.png')))
    height, width = pixels.shape[0] // CELL, pixels.shape[1] // CELL
    blocks = pixels[:height * CELL, :width * CELL].reshape(height, CELL, width, CELL, 4).swapaxes(1, 2)
    inner = blocks[:, :, 2:-2, 2:-2].reshape(height, width, -1, 4).astype(float)
    held = inner[..., 3] > 0
    solid = held.mean(-1) >= 0.5
    inner[~held.any(-1)] = 0
    kept = np.where((held | ~held.any(-1, keepdims=True))[..., None], inner[..., :3], np.nan)
    colour = np.nanmedian(kept, axis=2)

    return Image.fromarray(np.dstack([colour * solid[..., None], solid * 255]).round().astype(np.uint8))


def stepped(rgb, steps, colours):
    at, to = zip(*steps)

    return colours[np.clip(np.interp(rgb @ WEIGHTS, at, to).round().astype(int), 0, len(colours) - 1)]


def barky(rgb):
    """Bark is cream, silver or grey: hardly any colour in it, and none of the wall's blue."""
    red, green, blue = np.moveaxis(rgb, -1, 0)

    return (red > 92) & (red > blue - 14) & (green - red < 32) & (green - blue < 60) & (red - blue < 74)


def at_dusk(image, darker=0.0):
    pixels = np.asarray(image.convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(float)
    bark = barky(rgb)
    dim = lambda steps: tuple((light, step - darker) for light, step in steps)
    painted = np.where(bark[..., None], stepped(rgb, dim(BARK_STEPS), BARK), stepped(rgb, dim(LEAF_STEPS), LEAF['heap']))
    pixels[..., :3] = painted
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def inside(size, points):
    mask = Image.new('1', size)
    ImageDraw.Draw(mask).polygon(points, fill=1)

    return np.asarray(mask)


# the bough the raiders hung their block from, on the tree's own canvas: it grows from behind the trunk
BOUGH = ((90, 46, 4.4), (84, 33, 4.2), (77, 25, 3.8), (66, 22, 3.3), (55, 23, 2.3), (46, 28, 1.2), (43, 32, 0.7))
# the last row of its leaves, and the first of the fallen flowers on its painted ground
LEAF_FOOT, WALL_FOOT = 68, 104


# the tree was painted with its light from the left, and here the moon stands to the right of it: it is turned round its own stem
STEM, STEM_HALF = 89, 10
# the evening between it and the hoist, how much of that lies before it, and what the moon lays along its edges
AIR, SHARE, MOON = np.array([64, 132, 136.]), 0.36, np.array([201, 239, 221.])


def turned_round(pixels, stem=STEM):
    """Mirrored about one of its columns, which stays where it is."""
    out = np.zeros_like(pixels)
    columns = 2 * stem - np.arange(pixels.shape[1])
    inside_it = (columns >= 0) & (columns < pixels.shape[1])
    out[:, inside_it] = pixels[:, columns[inside_it]]

    return out


def a_plane_back(pixels, wood):
    """The tree with the evening before it: no line of it is dark any more, and only the edges that look up or to the right
    have some of the moon, so whoever stands on the hoist is darker than all of it."""
    solid = pixels[..., 3] > 0
    out = pixels.astype(float)
    # its own contrast goes first, then its colour
    light = out[..., :3] @ WEIGHTS
    out[..., :3] += (light.mean(where=solid) - light)[..., None] * 0.16
    out[..., :3] += (AIR - out[..., :3]) * np.where(light < 60, SHARE + 0.16, SHARE)[..., None]

    body = solid & wood
    edge = body & ~shifted(body, 0, -1)
    top = body & ~shifted(body, 1, 0)
    crown = solid & ~wood
    leaves = crown & ~shifted(solid, 1, 0) & (np.indices(solid.shape).sum(0) % 3 > 0)
    for where, share in ((edge, 0.62), (top & ~edge, 0.4), (leaves, 0.34)):
        out[where, :3] += (MOON - out[where, :3]) * share

    out[~solid] = 0

    return onto(Image.fromarray(out.round().astype(np.uint8)), palette_of([Image.fromarray(out.round().astype(np.uint8))], 18))


def giant(darker=0.0):
    """The great tree whole, crown and trunk and roots as they were painted, and one bough more behind the trunk."""
    whole = gridded('great-tree')
    pixels = np.asarray(whole).copy()
    rows = np.arange(whole.height)[:, None]
    pixels[(pixels[..., :3].astype(int) @ np.array([1, -1, 0]) > 40) & (rows > WALL_FOOT)] = (30, 70, 70, 255)
    standing = inside(whole.size, ROOTS) & (rows >= 58)
    pixels[(rows > LEAF_FOOT) & ~standing] = 0

    bark = barky(pixels[..., :3].astype(float)) & (pixels[..., 3] > 0)
    stem = standing | (bark & (rows > 34) & (np.abs(np.arange(whole.width) - STEM) < STEM_HALF))
    tree = np.asarray(at_dusk(without_specks(Image.fromarray(pixels)), darker)).copy()
    tree, stem, bark = (turned_round(part) for part in (tree, stem, bark))

    light = np.full(stem.shape, np.nan)
    limb(light, BOUGH, 21, 0.62, contrast=0.36, grain=0.1)
    grown = ~np.isnan(light) & ~stem
    tree[grown, :3] = BARK[(np.nan_to_num(light) * 5).round().astype(int)][grown]
    tree[grown, 3] = 255

    return a_plane_back(tree, stem | bark | grown)
