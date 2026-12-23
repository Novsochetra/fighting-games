"""The small egrets of the crossing, at the size they have beside a man: slender, a neck of two pixels, a beak
of one. White only where the sun is on them, cream over the back, blue-grey under wing and belly, a line
round them that is soft where the light comes from. They stand about, crouch, leap and beat away. They face
right, and the middle of every picture is where their legs are."""
import numpy as np
from PIL import Image

from bm_inks import IRON, LOTUS, OLD_TIMBER
from bm_life_grid import grid, key, parted, placed, ringed
from bm_scene_crossing_egret_rows import CROUCHED, STANDING
from bm_scene_crossing_egret_wings import (
    FLYING, LEAPING, LOWERED, PUSHING, RAISED, RECOVERED, SPREAD, TRAILING,
)

FRAME = (32, 30)
INKS = key(D=LOTUS[5], C=LOTUS[4], B=OLD_TIMBER[5], A=(152, 178, 180), e=IRON[0], y=(222, 158, 58), l=IRON[1], L=IRON[2])
# in the shade of the bird itself, and of its own wing
FAR = {**INKS, 'D': INKS['B'], 'C': INKS['A'], 'B': INKS['A'], 'A': key(a=IRON[3])['a']}
LINE, SOFT, FOLD = IRON[2], (142, 164, 160), key(a=IRON[3])['a']
THIN = [INKS[mark] for mark in 'ylL']


def slender(text):
    """Its beak and its legs are a pixel wide, with no line round them, or they would be a pelican's."""
    whole = grid(text, INKS)
    pixels = np.asarray(whole)
    thin = np.any([(pixels[..., :3] == ink).all(-1) for ink in THIN], 0)
    body = pixels.copy()
    body[thin] = 0
    bare = pixels.copy()
    bare[~thin] = 0

    return placed((whole.width + 2, whole.height + 2), [(ringed(Image.fromarray(body), LINE, SOFT), 0, 0), (Image.fromarray(bare), 1, 1)])


def standing(text):
    return placed(FRAME, [(slender(text), 6, 6)])


def in_the_air(body, legs, wing, spots):
    """`spots` is where the body, the legs and the near wing go; the far wing is seen before that."""
    (x, y), (legs_x, legs_y), (wing_x, wing_y) = spots
    behind = ringed(grid(wing, FAR), LINE, SOFT)
    near = placed((30, 28), [(ringed(grid(wing, INKS), LINE, SOFT), wing_x, wing_y)])
    bird = placed((30, 28), [(grid(legs, INKS), legs_x, legs_y), (behind, wing_x + 5, wing_y), (slender(body), x, y)])
    bird = parted(bird, grid(wing, INKS), (wing_x + 1, wing_y + 1), FOLD)
    # what of the near wing stands clear of the body keeps its line
    clear = np.asarray(bird)[..., 3] == 0
    pixels = np.asarray(near).copy()
    pixels[~clear] = 0
    bird.alpha_composite(Image.fromarray(pixels))

    return placed(FRAME, [(bird, 0, 0)])


def egret_frames():
    """Four it stands about in, its crouch, the leap, then four beats of its wings: up, half down, down, and
    on their way up again."""
    still = [standing(text) for text in STANDING]
    leap = in_the_air(LEAPING, PUSHING, RAISED, ((7, 10), (11, 20), (6, 3)))
    beats = [in_the_air(FLYING, TRAILING, wing, ((5, 11), (1, 15), spot))
             for wing, spot in ((RAISED, (6, 3)), (SPREAD, (4, 7)), (LOWERED, (8, 13)), (RECOVERED, (4, 9)))]

    return [*still, standing(CROUCHED), leap, *beats]


def egret_left_frames():
    """The five it stands in, turned to the other side."""
    return [bird.transpose(Image.Transpose.FLIP_LEFT_RIGHT) for bird in egret_frames()[:5]]
