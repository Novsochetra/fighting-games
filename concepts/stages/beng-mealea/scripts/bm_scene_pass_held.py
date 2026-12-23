"""The block the roots of the last camp hold over the road, and the same block once they have let it go. It has come half
out of the wall: the dark of its own bed shows round it, stepped as the courses are, and once it has fallen the bed is
empty, the wall's rough core in it. The roots before it are pale bark with a line of their own and run on down the wall
past it, thinner and thinner; the lamp on the wall beside it warms its front as it does the wall round it, and most the
side it turns to that. The game draws all of them over the zone's own light (`fx/pass-shade`), so theirs is laid on here.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_held.py
"""
import numpy as np
from PIL import Image

import bm_props_falls as falls
from bm_art import save
from bm_props_lines import grow
from bm_props_matter import blank, lay, painted as in_ink
from bm_props_roots import LOOSE, LOOSE_TWIST
from bm_props_sun import in_the_light_of
from bm_scene_pass_amber import in_amber
from bm_scene_pass_bed import LAMP, ON_FRONT, REACH, SIZE, STONE_AT, bed, lamplit
from bm_scene_pass_fallen import FOLDER, in_the_gloom
from bm_scene_pass_grip import ASIDE, BEHIND, FRONT, TIPS, TWIST, grown_in, hairy, in_bark, strands, wound
from bm_scene_pass_lips import lip
from bm_scene_pass_parts import grown
from bm_scene_pass_things import alone
from bm_scene_pass_tones import turned

NAVY = np.array([20, 29, 42])
# the two roots it came down with, broken off over it: each lies over its top edge, as they held it, and runs down its face
# to a hair, one with a branch
TORN = (
    ((((15, -2), (12, 4), (8, 10), (9, 16), (6, 22), (7.4, 28)), (3.6, 0.4)), (((9, 10), (13, 14), (13.4, 20)), (1.8, 0.4))),
    ((((25, -2), (26, 4), (23, 10), (25.4, 19)), (2.8, 0.4)),),
)
CRACK = ((11, 1), (12, 2), (13, 2), (14, 3), (15, 3), (16, 4), (16, 5))


def in_slate(drawing):
    return Image.fromarray(turned(np.asarray(in_ink(in_the_light_of(drawing, 'pass'), 'pass'))))


def lined(pixels, onto):
    """`pixels` over `onto`, with a dark line round them wherever they lie on something."""
    out, solid = np.asarray(onto).copy(), pixels[..., 3] > 0
    round_it = grown(solid) & ~solid & (out[..., 3] > 0)
    out[round_it, :3] = NAVY
    out[solid] = pixels[solid]

    return Image.fromarray(out)


def from_the_vault(image):
    """What the roots come out of: two broken courses of the roof, lower on one side."""
    out = blank(*SIZE)
    for seams, seed, base, row in (((6, 12, 20, 26, 34), 23, 0.34, 0), ((11, 25), 29, 0.28, -5)):
        course = lip(38, seams, seed, base=base)
        course.ink[course.ink == 'slate'] = 'stone'
        lay(out, course, ASIDE, row)

    course = in_the_gloom(in_slate(out), 3.6)
    image.alpha_composite(course)

    return image


def block():
    """The stone by itself: a dark line only where it turns from the light, and both its lower corners gone."""
    pixels = np.asarray(in_slate(falls.step())).copy()
    for row, left, right in ((28, 0, 2), (29, 2, 3), (30, 3, 5), (31, 5, 8)):
        pixels[row, :left], pixels[row, 32 - right:] = 0, 0

    solid = np.pad(pixels[..., 3] > 0, 1)
    pixels[solid[1:-1, 1:-1] & ~(solid[2:, 1:-1] & solid[1:-1, 2:]), :3] = NAVY

    return Image.fromarray(pixels)


def fronted(stone, lamp):
    """The block's face in the lamp's round, and over that the side it turns to the flame."""
    pixels = np.asarray(stone).copy()
    solid = pixels[..., 3] > 0
    rgb = lamplit(pixels[..., :3].astype(float), solid, lamp, REACH, ON_FRONT)
    pixels[..., :3] = in_amber(rgb, alone(rgb, solid, lamp, REACH, most=0)).round()
    pixels[~solid] = 0

    return Image.fromarray(pixels)


def held():
    """The stone in the grip of the roots: two behind it, and three that come down over its front and on past it."""
    out = bed(empty=False)
    out.alpha_composite(Image.fromarray(strands(lambda one: grown_in(hairy(one, 90), BEHIND, 80))))
    out.alpha_composite(fronted(in_the_gloom(block(), 4.3), BESIDE), STONE_AT)
    out = lined(strands(lambda one: grown_in(wound(hairy(one, 95, TIPS), TWIST, 84), (FRONT,), 82)), out)

    return from_the_vault(out)


def let_go():
    out = lined(strands(lambda one: wound(grown_in(hairy(one, 90), LOOSE, 80), LOOSE_TWIST, 84)), bed(empty=True))

    return from_the_vault(out)


def landed(level, lamp=None):
    """The stone the roots held, two ends of them still on it where they broke."""
    torn = blank(32, 32)
    for i, (points, thick) in enumerate(way for ends in TORN for way in ends):
        grow(torn, points, thick, 51 + i // 2, base=0.56)

    stone = in_the_gloom(block(), level)
    stone = np.asarray(fronted(stone, lamp) if lamp else stone).copy()
    for x, y in CRACK:
        stone[y, x, :3] = NAVY

    return lined(in_bark(torn), Image.fromarray(stone))


BESIDE = LAMP[0] - STONE_AT[0], LAMP[1] - STONE_AT[1]
PIECES = {
    'pass-held': held,
    'pass-held-roots': let_go,
    # beside the lamp it hung by, half way out of its light, and out of it
    'pass-landed-lit': lambda: landed(4.3, BESIDE),
    'pass-landed-dim': lambda: landed(4.3, (BESIDE[0], BESIDE[1] - 16)),
    'pass-landed': lambda: landed(4.4),
}
if __name__ == '__main__':
    for name, draw in PIECES.items():
        print(save(draw(), f'{FOLDER}/{name}.png', most=400, soft=True))
