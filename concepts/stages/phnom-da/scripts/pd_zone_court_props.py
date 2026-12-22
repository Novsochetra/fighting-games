"""The raiders' timber landing at the causeway's head, with its mooring post. Lit from the left."""
import random

import numpy as np
from PIL import Image

from pd_zone_court_ink import HEMP, TIMBER, dot, lashing, level_pole, rope, upright_pole

# the landing's picture: column 0 is the court's offset 52, row 0 the screen's row 144
LANDING = (48, 58)
WALK = 24
# the planks end to end: where each starts and ends, a pixel of air between two
PLANKS = ((7, 17), (18, 30), (31, 42))
POSTS = ((14, WALK + 4), (34, 3))


def landing():
    """Three planks on two posts at the water: the right one stands on up as the mooring post, the
    stage's rope thrown round it."""
    width, height = LANDING
    pixels = np.zeros((height, width, 4), np.uint8)
    for i, (x, top) in enumerate(POSTS):
        upright_pole(pixels, (x + (1 - 2 * i), height - 1), (x, top), wide=5, seed=21 + i)
        wet_foot(pixels, x)
    level_pole(pixels, 9, 41, WALK + 5, thick=3, tones=(3, 2, 1))
    for i, (left, right) in enumerate(PLANKS):
        board(pixels, left, right, WALK, seed=30 + i)
    for x, _ in POSTS:
        lashing(pixels, x, WALK + 6, 7, 5)
    mooring(pixels, POSTS[1])

    return Image.fromarray(pixels)


def board(pixels, left, right, y, seed):
    """One thick plank from the side: its top in the sun, grain along it, a rough end."""
    rng = random.Random(seed)
    for x in range(left, right):
        for row, tone in enumerate((6, 5, 4, 3, 1)):
            if row == 0 and x == right - 1:
                continue
            grain = 1 if 0 < row < 4 and rng.random() < 0.18 else 0
            dot(pixels, x, y + row, TIMBER[tone - grain])
    for row in range(1, 4):
        dot(pixels, right - 1, y + row, TIMBER[1])


def wet_foot(pixels, x):
    """The post dark with the water's own line on it, a scrap of weed at that line."""
    foot = pixels.shape[0]
    for row in range(foot - 18, foot):
        for i in range(-3, 4):
            if pixels[row, x + i, 3]:
                pixels[row, x + i, :3] = pixels[row, x + i, :3] * (0.8 if row % 5 else 0.62)
    for i, tall in enumerate((2, 4, 3, 1)):
        for row in range(tall):
            dot(pixels, x - 2 + i, foot - 18 + row, (97, 103, 47) if row < 2 else (67, 72, 34))


def mooring(pixels, post):
    """The stage's rope round the post's head, its slack hanging to the stage's end on the left."""
    x, top = post
    dot(pixels, x - 2, top, TIMBER[6])
    for row in range(3):
        for i in range(7):
            dot(pixels, x - 3 + i, top + 4 + row, HEMP[(i + row) % 3 + 1])
    rope(pixels, (x - 3, top + 6), (8, top + 13), sag=4)
    for row in range(7):
        dot(pixels, x + 3 + (row > 3), top + 7 + row, HEMP[3 if row % 3 else 1])


def props():
    # its planks and posts are made with the landing's own tools
    from pd_zone_court_outrigger import outrigger

    return {'court-landing': landing(), 'court-outrigger': outrigger()}
