"""The last two pillars of the court, which her hair winds round: one still upright with the broken end of its
lintel on it, one snapped off low with a lamp on its break. And a lintel that fell against the great fig."""
import numpy as np
from PIL import Image, ImageOps

from bm_art import onto, outlined, palette_of, toward, trimmed
from bm_inks import OUTLINE
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_blocks import pile
from bm_scene_sanctuary_planes import moon_edged, turned_away
from bm_scene_sanctuary_stones import mossed, rows, stack, stone

HAZE = (56, 122, 130)
# the line round what stands behind the fight and in it: a step lighter than that of the stones they fight on, and still
# a line to whatever looks for one (LINE in bm_scene_sanctuary_seen.py)
FARTHER = np.array([20, 55, 68])


def farther(image):
    pixels = np.asarray(image).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3] @ WEIGHTS < FARTHER @ WEIGHTS)
    pixels[dark, :3] = FARTHER

    return Image.fromarray(pixels)


def behind_the_fight(image, share=0.32):
    """A little of the evening lies before what stands behind the fight."""
    aired = toward(image, HAZE, share)

    return outlined(onto(aired, palette_of([aired], 16)), OUTLINE['heap'])


def bitten(image, seed, left, right):
    """Both its ends broken off, so many columns at most."""
    pixels = np.asarray(image).copy()
    random = np.random.default_rng(seed)
    for most, way in ((left, 1), (right, -1)):
        line = np.abs(random.integers(-1, 2, image.height).cumsum())
        for row, by in enumerate(np.minimum(most, line + np.linspace(0, most, image.height).round().astype(int))):
            pixels[row, ::way][:by] = 0

    return Image.fromarray(pixels)


def upright():
    """Its foot is behind the left ledge, so of it there is only as much as the walk line under it needs. It stands to the left
    of the moon, so it is lit from its right."""
    drums = stone('long', darker=0.2).crop((4, 22, 29, 79))
    capital = trimmed(pile((35, 14), [(17, 7, 33, 8, 0)], 31, base=3.1, moss=0.5))
    end = bitten(rows(stone('long', darker=0.1), 0, 21).crop((61, 0, 96, 21)), 7, 4, 7)
    whole = stack(35, (end, 0), (capital, (35 - capital.width) // 2), (drums, 5))

    return moon_edged(behind_the_fight(mossed(ImageOps.mirror(turned_away(whole)), 11, 0.16)), 0.7, 0.45)


def lamp_post():
    """Broken off at a joint a little over a man's height, and level there: one of the raiders' lamps stands on it."""
    drums = stone('long', darker=0.2).crop((88, 29, 124, 88))
    cap = trimmed(pile((31, 11), [(15, 5, 27, 6, 0)], 33, base=3.4, moss=0.4))

    return behind_the_fight(mossed(turned_away(stack(36, (cap, (36 - cap.width) // 2 + 1), (drums, 0))), 3, 0.2))


def leaning():
    """A lintel of the lotus band that came down with its foot on the ledge and its head against the great fig."""
    return behind_the_fight(turned_away(pile(
        (64, 56), [(20, 46, 26, 14, 6), (44, 42, 24, 15, -10), (56, 48, 16, 12, 22), (31, 24, 44, 17, -31)], 9, petals=(3,), moss=0.4, base=2.4,
    )), 0.36)


PILLARS = {
    f'dress/heap-{name}': (lambda make=make: farther(make()))
    for name, make in (('pillar-0', upright), ('pillar-1', lamp_post), ('tipped', leaning))
}
