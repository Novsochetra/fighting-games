"""The two side galleries the raiders come aboard from, level with the deck where the hoist stops:
the long one on the right that they have shored with timber and lit, and an old drain on the left."""
from functools import lru_cache

import numpy as np

from pd_dress_hill_lift import lift, without_blush, without_strays
from pd_dress_hill_tone import toned
from pd_kit_matter import ramp
from pd_rides_limb import beam, boards, upright
from pd_rides_matter import calmed, near
from pd_rides_shaft import EARTH, HOIST, LATERITE

WIDTH, HEIGHT, DECK, GALLERY = HOIST.width, HOIST.height, HOIST.deck, 444
TIMBER = ramp('#1a1410', '#33271c', '#4f3d2a', '#6d563a', '#8c7150', '#ab8d66', '#cdb084')
FLOOR = HOIST.foot - GALLERY
TALL = 50
WARM = np.array([255, 158, 70], float)


@lru_cache(maxsize=None)
def prop(name, index, width):
    return toned(without_strays(without_blush(lift(name, index, width))), 'raid')


def stand(picture, name, index, width, across, foot, shade=1.0):
    piece = np.asarray(prop(name, index, width)).copy()
    left, top = DECK + across, foot - piece.shape[0]
    right = min(WIDTH, left + piece.shape[1])
    piece = piece[:, : right - left]
    spot = picture[top:foot, left:right]
    solid = piece[..., 3] > 0
    spot[solid, :3] = (piece[solid, :3] * shade).astype(np.uint8)

    return picture


def hollow(picture, wall, box, shade):
    """A tunnel's back wall: the earth it is dug through, darkest in under its roof and in its corners."""
    left, top, right, foot = box
    inside = np.zeros(picture.shape[:2], bool)
    inside[top:foot, left:right] = True
    tones = 2.4 + (wall['tones'] - 2.8) * 0.7 - shade - near(~inside, 10) * 1.1
    steps = np.clip(calmed(tones).round().astype(int), 0, 6)
    picture[inside, :3] = EARTH[steps[inside]]
    # its mouth stands clear of the light the masonry round it has
    picture[top : top + 2, left:right, :3] = EARTH[0]

    return inside


def timbered(tones, box, posts, seed):
    left, top, right, foot = box
    beam(tones, top, left, right, 7, seed)
    for i, x in enumerate(posts):
        upright(tones, DECK + x, top + 7, foot, 7, seed + 3 + i)
        for step in range(8):
            tones[top + 7 + step, DECK + x + 7 : DECK + x + 7 + 8 - step] = 2.6 - step * 0.15
            tones[top + 7 + step, DECK + x + 7 + 8 - step] = 0.4

    return tones


def paint_tones(picture, tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    picture[solid, :3] = colours[steps[solid]]

    return picture


def lit_by(picture, spot, reach, strength, where=None):
    """Lamplight in four even steps, taken more by what is already light."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    far = np.hypot(x - spot[0], (y - spot[1]) * 1.15) / reach
    share = np.ceil(np.clip(1 - far, 0, 1) * 5) / 5 * strength
    if where is not None:
        share = np.where(where, share, share * 0.45)
    rgb = picture[..., :3].astype(float)
    level = 0.16 + rgb.max(-1) / 200
    rgb = rgb + (WARM * np.minimum(level, 1.1)[..., None] - rgb * 0.45) * share[..., None]
    picture[..., :3] = np.clip(rgb, 0, 255).round().astype(np.uint8)

    return picture


def masonry_mouth(picture, box, hand):
    """The lining's own blocks round the gallery's mouth: a lintel over it, a sill under it."""
    left, top, right, foot = box
    random = np.random.default_rng(5 if hand == 'r' else 6)
    x = left
    while x < right:
        wide = min(int(random.integers(20, 31)), right - x)
        tone = 3.9 + random.normal(0, 0.3)
        block = tone + random.normal(0, 0.12, (11, wide))
        block[0], block[-1] = 5.4, 0.4
        block[:, 0] += 0.6
        block[:, -1] = 0.4
        picture[top - 11 : top, x : x + wide, :3] = LATERITE[np.clip(block.round(), 0, 6).astype(int)]
        x += wide

    return picture


def cut_galleries(picture, all_matter):
    wall = all_matter['stones'][0]
    right = (DECK + 86, FLOOR - TALL, WIDTH, FLOOR)
    left = (DECK - 158, FLOOR - TALL, DECK - 86, FLOOR)
    inside = hollow(picture, wall, right, 0.9) | hollow(picture, all_matter['earth'][0], left, 1.0)

    stand(picture, 'dress-raiders-r2', 3, 32, 196, FLOOR, 0.9)
    stand(picture, 'dress-raiders-r2', 5, 24, 164, FLOOR - 1, 0.85)
    stand(picture, 'dress-raiders-r2', 2, 32, 268, FLOOR, 0.8)
    stand(picture, 'dress-raiders-r2', 9, 15, 229, FLOOR)

    tones = np.full(picture.shape[:2], np.nan)
    timbered(tones, right, (124, 186, 250), 11)
    timbered(tones, left, (-146,), 21)
    boards(tones, FLOOR, DECK + 76, WIDTH, 8)
    boards(tones, FLOOR, DECK - 158, DECK - 76, 9)
    for x in (100, 156, 218, 282, -104, -140):
        tones[FLOOR + 5 : FLOOR + 10, DECK + x : DECK + x + 7] = np.array([3.0, 2.6, 2.2, 1.8, 0.4])[:, None]
    paint_tones(picture, tones, TIMBER)

    masonry_mouth(picture, (DECK + 82, FLOOR - TALL, DECK + 124, FLOOR), 'r')
    masonry_mouth(picture, (DECK - 130, FLOOR - TALL, DECK - 82, FLOOR), 'l')

    lit_by(picture, (DECK + 149, FLOOR - TALL + 23), 112, 0.7, inside)
    lit_by(picture, (DECK - 98, FLOOR - 33), 72, 0.6, inside)
    stand(picture, 'lamps-r2b', 5, 11, 144, FLOOR - TALL + 30)
    stand(picture, 'lamps', 2, 6, -114, FLOOR - 9)

    return picture
