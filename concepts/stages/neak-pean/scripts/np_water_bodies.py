"""What the small falls of every zone have in common: thin threads that run down for ever, each a few painted
lengths, and the foam a fall stands in. The bodies of the greater falls are np_water_falls.py's."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_spray import tinted
from np_water_join import endless, placed, turned
from np_water_pieces import small_feet, threads
from np_water_ring import light_of

# how light the deepest ink of a foot is brought up toward
LEAST = 128


def level_threads():
    return [placed(thread, (9, 30), ((9 - thread.width) // 2, 0)) for thread in threads()]


@lru_cache
def slim():
    """Thin threads one under the other, 48 rows to a round."""
    full, whole, torn, _ = level_threads()

    return endless([full, whole, torn], 14)


@lru_cache
def thin():
    """The same as it gives out: torn threads and loose drops, 48 rows to a round."""
    _, whole, torn, last = level_threads()

    return endless([torn, last, whole], 14)


def paler(picture):
    """The deep inks of the feet and arcs brought up to the curtains', which they stand under: their dark
    gaps are half as deep, or white teeth stand in them."""
    pixels = np.asarray(picture).astype(float).copy()
    lift = np.clip(LEAST - light_of(pixels[..., :3]), 0, None)[..., None] * 0.6
    pixels[..., :3] += lift * (pixels[..., 3:] > 0)

    return tinted(Image.fromarray(pixels.round().astype(np.uint8)), (1.14, 1.1, 1.08), quiet=0.28)


def landing(look, size, foot, lefts):
    """Small feet of falls side by side, each on its own beat."""
    out = Image.new('RGBA', size)
    for i, left in enumerate(lefts):
        piece = small_feet()[(look // 2 + i) % 4]
        piece = turned(piece) if i % 2 else piece
        out.alpha_composite(placed(piece, size, (left - piece.width // 2, foot - piece.height)))

    return paler(out)
