"""What stands under the raiders' high deck: the gable stone and the camp's rice, deep and cool in its shade so that
who fights there stands out before them, and the bundle somebody left with the lamp in the library's vault."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_props_bits import beam
from bm_props_finials import ONE_LEAF, bud
from bm_props_matter import blank, drawn, grounded, lay, painted, put
from bm_props_parts import patched
from bm_props_sacks import lying_sack, scarf_over, tied_sack
from bm_props_shapes import stone
from bm_props_sun import in_the_light_of
from bm_props_worn import overgrown
from bm_scene_field_light import sunlit

# how much of its light each keeps under the deck: a step or two less than the raiders who fight before it
STONE_DIM, SACK_DIM = 0.68, 0.6
FLOWER = ('....kkk....', '..kkhmkkk..', '.khhkmkhmk.', '.kmhhkmmdk.', 'kkkkmhmkkkk', 'khmmhhhmmdk', 'kkkkmhmkkkk', '.khmmkmmdk.', '.kmdkmkddk.',
          '..kkkmdkk..', '....kkk....')


def dimmed(picture, share):
    """In the deck's shade, but for a thread of day along the left of whatever stands highest."""
    solid = np.asarray(picture)[..., 3] > 250
    first = solid & (np.cumsum(solid, 0) <= 1)
    width = picture.width
    out = sunlit(picture, first & (np.arange(width)[None] < width * 0.3), shade=share)

    return onto(out, palette_of([out], 40))


def lightly(picture, alpha=64):
    """Its contact shadow is one row on the lip of the court, and at its full depth it put the whole lip out."""
    pixels = np.asarray(picture).copy()
    pixels[-1, :, 3] = np.minimum(pixels[-1, :, 3], alpha)

    return Image.fromarray(pixels)


# the gable's two feet and its tip, and how far up each slope its leaves stand
LEFT, TIP, RIGHT = (7, 36), (26, 13), (45, 36)
LEAVES = (0, 0.34, 0.68)
LEAF = ('...k...', '..khk..', '..khk..', '.khhok.', '.khhok.', 'khhhomk', 'khhoomk', 'khhommk', 'khoomdk', '.kommk.')
LEAF_INKS = dict(k=('stone', 0.0), h=('stone', 0.92), o=('stone', 0.7), m=('stone', 0.5), d=('stone', 0.3))


def crest(out):
    """The leaves of flame along its slopes, each upright and clear of the next, the tallest on its tip."""
    leaf = drawn(LEAF, LEAF_INKS)
    for foot in (LEFT, RIGHT):
        side = np.sign(foot[0] - TIP[0])
        for share in LEAVES:
            x, y = np.asarray(foot) + (np.asarray(TIP) - foot) * share
            lay(out, leaf, round(x + side * 2.5 - leaf.width / 2 + 0.5), round(y - leaf.height + 2))

    return bud(out, (TIP[0], TIP[1] + 3), ONE_LEAF, 0.6, 0, 9)


def gable():
    """A door's gable, whole, set down on four blocks of its own wall: a crest of leaves, a moulded frame, a flower."""
    out = blank(52, 47)
    crest(out)
    y, x = np.mgrid[0:out.height, 0:out.width]
    inside = np.abs(x - TIP[0]) < (y - TIP[1]) * (RIGHT[0] - TIP[0]) / (LEFT[1] - TIP[1])
    put(out, np.where(inside & (y < 38), 0.36 - (x - TIP[0]) * 0.004, np.nan), 'stone')
    for start, end, base in ((LEFT, TIP, 0.76), (TIP, RIGHT, 0.5)):
        beam(out, start, end, 5, 'stone', 4, base=base, streak=0.06)

    beam(out, (3, 37), (49, 37), 5, 'stone', 6, base=0.66, streak=0.06)
    lay(out, drawn(FLOWER, dict(k=('stone', 0.12), h=('stone', 0.8), m=('stone', 0.56), d=('stone', 0.36))), TIP[0] - 5, 22)
    for left, wide, seed in ((0, 14, 3), (13, 12, 5), (24, 15, 8), (38, 13, 11)):
        put(out, stone(wide, 8, seed, base=0.5, wear=1), 'odd_stone' if seed == 8 else 'stone', left, 39)

    overgrown(patched(out, 12, 3, size=2.4), (4, 32), (9, 6), 4)

    return lightly(dimmed(grounded(painted(in_the_light_of(out, 'field'), 'field'), 'field', depth=1), STONE_DIM))


def rice():
    """Two sacks up, two on their sides, a scarf thrown over one."""
    out = blank(46, 33)
    lay(out, tied_sack(20, 17, 3, base=0.44), 13, 11)
    lay(out, lying_sack(31, 14, 6, base=0.62), 8, 2)
    lay(out, scarf_over([4, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [11, 12, 13, 13, 12, 12, 11, 10, 10, 9, 9, 8], 4, ink='indigo'), 8, 0)
    lay(out, tied_sack(19, 18, 1, lean=0.06), 0, 10)
    lay(out, tied_sack(20, 16, 2, base=0.6, stripe='indigo', lean=-0.08), 26, 12)
    lay(out, lying_sack(16, 9, 4, base=0.6), 15, 24)

    return lightly(dimmed(grounded(painted(in_the_light_of(out, 'field'), 'field'), 'field', depth=1), SACK_DIM))


def bundle():
    """A checked krama knotted round what somebody carries with him."""
    out = tied_sack(19, 13, 5, base=0.6)
    y, x = np.mgrid[0:out.height, 0:out.width]
    check = ((x + y // 5) // 3 + y // 3) % 2 == 0
    body = out.light > 0.1
    out.ink[body] = 'krama'
    out.light[body] = np.clip(out.light[body] + np.where(check[body], 0.12, -0.16), 0.14, 1)

    return grounded(painted(out, 'field'), 'field')


COURT = {'field-gable': gable, 'field-rice': rice, 'field-bundle': bundle}
