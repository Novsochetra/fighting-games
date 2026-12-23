"""The day that comes down between the boards of the raiders' decks: thin light in dusty air, not timber. Each begins at
its own gap, frays at both edges, is gone before the floor and leaves a small bright place there; behind the deck's own
posts and braces it does not show."""
import numpy as np

from bm_fx_tools import lit
from bm_kit_matter import noise
from bm_scene_field_decks import DECKS
from bm_scene_field_light import LEAN, SUNLIGHT

# how far the picture of the light stands in from its deck's own: its first column, its first row
IN = (2, 14)
# each deck's picture, how wide and tall its light is, and that: (the gap's middle, its width, how strong, how much of the
# way down it is seen, the row of the floor it lands on or none)
SLITS = {
    'loading': ('field-boards-64', (60, 60), [(12, 5, 1, 0.92, 58), (25, 2, 0.66, 0.5, None), (39, 3, 0.8, 0.7, None)]),
    'boards': ('field-boards-112', (108, 52), [
        (14, 3, 0.8, 0.66, None), (51, 6, 1, 0.94, 50), (61, 2, 0.6, 0.46, None), (86, 3, 0.7, 0.6, None)]),
    'court': ('field-high-160', (156, 51), [(22, 3, 0.62, 0.5, None), (67, 2, 0.6, 0.4, None), (106, 6, 1, 0.94, 50), (117, 2, 0.6, 0.5, None)]),
}
# how strong a beam is where it comes in
TOP = 0.9


def beam(size, middle, wide, strong, reach):
    """Rays of its own in it, wider and thinner the further it has come."""
    width, tall = size
    y, x = np.mgrid[0:tall, 0:width]
    down = y / (tall * reach)
    half = wide / 2 * (1 + 0.5 * down) + 0.4
    across = (x - middle - LEAN * y) / half
    rays = 0.82 + 0.3 * noise((width, tall), (3, 40), round(middle))
    body = np.clip(1.15 - np.abs(across) ** 1.6, 0, 1) * rays

    return body * TOP * strong * np.clip(1 - down, 0, 1) ** 0.8


def landed(size, middle, wide, foot):
    """Where it lies on the paving, seen edge on."""
    width, tall = size
    y, x = np.mgrid[0:tall, 0:width]
    far = np.hypot((x - middle - LEAN * foot) / (wide * 1.5 + 2), (y - foot) / 1.7)

    return np.clip(1.2 - far, 0, 1) * 0.8


def timber(name, size):
    """What of the light the deck's own posts and braces stand before."""
    solid = np.asarray(DECKS[name]())[..., 3] > 0
    left, top = IN
    out = np.zeros(size[::-1], bool)
    part = solid[top:top + size[1], left:left + size[0]]
    out[:part.shape[0], :part.shape[1]] = part

    return out


def slits(name):
    deck, size, gaps = SLITS[name]
    cover = np.zeros(size[::-1])
    for middle, wide, strong, reach, foot in gaps:
        cover = np.maximum(cover, beam(size, middle, wide, strong, reach))
        if foot:
            cover = np.maximum(cover, landed(size, middle, wide, foot))

    cover[timber(deck, size)] = 0

    return lit(cover, SUNLIGHT, 0.56)


STRIPES = {f'field-stripes-{name}': lambda name=name: slits(name) for name in SLITS}
