"""The planes of the Sangker bridge and its one small set of wood colours: the walked pole is the brightest line, what
holds it up is dark and quiet, and what stands in the river is the river's own teal."""
import numpy as np
from PIL import Image


WATER = 196
LIGHT = np.array([0.3, 0.59, 0.11])
SHADE = np.array([60, 50, 38])
RIVER = np.array([[22, 45, 44], [36, 63, 57], [54, 82, 70], [78, 104, 84]])
WALKED = 5


def changed(values, where, change):
    out = values.astype(float)
    out[where, :3] = np.clip(change(out[where, :3]), 0, 255)

    return out.round().astype(np.uint8)


def worn(colours):
    """rope and rust go from red to the brown of old straw"""
    grey = colours @ LIGHT

    return colours * 0.55 + grey[:, None] * np.array([1.07, 0.98, 0.76]) * 0.45


def lit(colours):
    """the walked line is drawn together, so that it reads as one, and lifted"""
    middle = np.array([196, 178, 132])

    return middle + (worn(colours) - middle) * 0.78 + 8


def shaded(colours):
    return worn(colours) * 0.64 + SHADE * 0.24


def drowned(colours):
    steps = np.clip((colours @ LIGHT) / 128 * len(RIVER), 0, len(RIVER) - 1).astype(int)

    return RIVER[steps]


def deck_tones(values, walk=0):
    """a run of deck whose walked row is `walk`"""
    rows = np.arange(len(values))[:, None] - walk
    solid = values[..., 3] > 0
    out = changed(values, solid & (rows < WALKED), lit)

    return changed(out, solid & (rows >= WALKED), shaded)


def held_tones(values, world_row=None, last=None):
    """posts and braces; what is of them under the river's line is drowned. `world_row` is the sheet's first row"""
    solid = values[..., 3] > 0
    out = changed(values, solid, shaded)
    if world_row is None:
        return out

    wave = (np.sin(np.arange(values.shape[1]) * 0.9) * 1.2).round()
    rows = np.arange(len(values))[:, None]
    wet = solid & (rows > WATER - 4 - world_row + wave) & (rows < (last or len(values)))

    return changed(out, wet, drowned)


def deeper(values, steps=2):
    """each colour goes to one a few steps darker in the picture's own set, so that no new one is made"""
    seen, index = np.unique(values[..., :3].reshape(-1, 3), axis=0, return_inverse=True)
    order = np.argsort(seen @ LIGHT)
    darker = np.empty_like(seen)
    darker[order] = seen[order[np.maximum(np.arange(len(seen)) - steps, 0)]]

    return np.dstack([darker[index.ravel()].reshape(values[..., :3].shape), values[..., 3]])


def over(*layers):
    out = Image.fromarray(layers[0])
    for layer in layers[1:]:
        out.alpha_composite(Image.fromarray(layer))

    return np.asarray(out).copy()
