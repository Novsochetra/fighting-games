"""The quarry behind the Laterite Cut's road, in two layers: its stone, cut in benches as the road's own
back walls are, and the bamboo, palm and tree apart from it, so the game can bend them (`plume`). The
boulder hill stands a step further off in the rain and nothing stands beside the tower. Columns are the
layer's own, rows rows of the screen."""
import random

import numpy as np

from pd_art import graded
from pd_hill_cut import cut_mid
from pd_hill_kit import fewer_colours, hazed, picture_of, rgba, stand
from pd_hill_pieces import piece
from pd_hill_stone import vines
from pd_zone_cut_quarry import WALL, quarried
from pd_zone_cut_quarry_marks import bed, clumped, freed
from pd_zone_cut_stone import grassy
from pd_zone_cut_weather import seeped
from pd_zone_cut_yard import root

# the storm's own air, darker than the village's
AIR = (112, 132, 141)
# the rain between takes most of the tools' marks
WORKED = 0.55
WIDTH = 980
CLIFFS = [(612, 626, 96), (626, 642, 78), (642, 740, 66), (740, 762, 84), (926, 948, 60), (948, 980, 21)]
BENCHES = [(262, 286, 171), (286, 330, 141), (330, 440, 126), (440, 484, 141), (484, 512, 171), (512, 536, 156),
           (536, 600, 126), (600, 690, 111), (690, 770, 98), (770, 850, 108), (850, 926, 116), (926, 980, 96)]
# `(left, right, foot)` of each plant: all of it over its foot bends
PLANTS = [(326, 374, 126), (380, 414, 96), (632, 690, 70), (690, 740, 39)]
# and on the hill's skirts behind them (`cut_mid`), over the line of the slope each stands before
MID_PLANTS = [(158, 192, 119), (276, 320, 104), (384, 416, 104), (488, 530, 82), (640, 684, 90), (682, 712, 69)]
VINE = ((58, 70, 34), (86, 98, 44), (128, 138, 64))
FERN = ((0.72, 0.8, 0.86), 0.62)


# the quarry's face behind the shear legs was one box with a ruled top: what has been taken off it since, `(left, right,
# how far down)`, and the seep down it, `(left, right, top, foot)`
LIFTED, SEEP = (642, 678, 4), (682, 686, 67, 98)


def worked_down(pixels):
    """A step in the face's top with its own lit lip, and a dark wet streak with a ragged foot."""
    left, right, down = LIFTED
    pixels[58 + down:96, left:right] = pixels[58:96 - down, left:right].copy()
    pixels[:58 + down, left:right] = 0
    left, right, top, foot = SEEP
    for x in range(left, right):
        reach = (foot - top) * (1 - abs(x - (left + right - 1) / 2) / 3)
        pixels[top:top + round(reach), x, :3] *= 0.84

    return pixels


def cliffs(rng):
    """The hill behind: its cut face, the bamboo on it and the boulders, paler than the bench before."""
    scene = quarried(WIDTH, [(CLIFFS, 0.2)], 31, WORKED)
    scene = picture_of(worked_down(rgba(grassy(clumped(scene, CLIFFS, 7), CLIFFS, rng, rest=0.25))))
    stand(scene, piece('bamboo', 200), 636, 70)
    boulders = hazed(graded(piece('egg-rocks', 210), saturation=0.75), AIR, 0.24)
    stand(scene, boulders, 692, 70)

    scene = vines(scene, [(616, 98, 16), (629, 82, 26), (634, 82, 18), (645, 72, 34), (734, 72, 26)], rng, VINE)

    return hazed(scene, AIR, 0.1)


def through_the_hollow(front, rng):
    """What the open hollow of the road's first bench looks out on, whichever way the eye goes past it: a block
    half freed and the bed of one taken, wet from the lip down, and roots let down to the water."""
    front = freed(front, 448, 141, 15, 20)
    front = bed(front, 398, 150, 26, 13)
    front = bed(front, 352, 158, 19, 11)
    front = seeped(front, [(468, 142, 7, 40), (430, 128, 6, 44), (376, 128, 7, 52), (344, 128, 5, 36)], WALL, 12)
    for x, top, long, seed in ((473, 142, 27, 3), (478, 142, 17, 8), (424, 127, 34, 5), (390, 127, 40, 6)):
        front = root(front, x, top, long, seed)

    return vines(front, [(459, 142, 13), (416, 128, 24), (366, 128, 28)], rng, VINE)


def benches(scene, rng):
    front = through_the_hollow(quarried(WIDTH, [(BENCHES, 0.3)], 33, WORKED), rng)
    front = grassy(clumped(front, BENCHES, 9), BENCHES, rng, rest=0.4)
    scene.alpha_composite(front)
    for name, across, x, foot, flip in (
        ('bamboo', 215, 330, 129, True), ('palm-rock', 205, 382, 129, False), ('block-cart', 260, 444, 142, False),
        ('front-fern', 130, 556, 129, True), ('front-fern', 150, 598, 114, False), ('front-fern', 180, 868, 122, True)):
        thing = piece(name, across)
        stand(scene, graded(thing, *FERN) if name == 'front-fern' else thing, x, foot, flip)

    return scene


def parted(layer, boxes):
    """A layer without its plants, and the plants alone: all of each box over its foot."""
    pixels = rgba(layer)
    plants = np.zeros_like(pixels)
    for left, right, foot in boxes:
        plants[:foot, left:right] = pixels[:foot, left:right]
        pixels[:foot, left:right, 3] = 0

    return picture_of(pixels), picture_of(plants)


def near_layers():
    """`cut-near-still`: the stone and what stands still on it; `cut-near-plants`: the plants alone; and the
    hill's skirts behind them parted the same way, `cut-mid-*`."""
    rng = random.Random(11)
    scene = benches(cliffs(rng), rng)
    near = fewer_colours(hazed(graded(scene, (0.84, 0.9, 0.96), 0.8), AIR, 0.26), 128)
    still, plants = parted(near, PLANTS)
    mid_still, mid_plants = parted(cut_mid(), MID_PLANTS)

    return {'cut-near-still': still, 'cut-near-plants': plants, 'cut-mid-still': mid_still, 'cut-mid-plants': mid_plants}
