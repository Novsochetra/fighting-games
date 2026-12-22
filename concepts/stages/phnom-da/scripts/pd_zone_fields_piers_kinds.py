"""The posts that are not bare clay: one the farmers shored with bamboo and sandbags, and one that gave
way and slid into the water as a slope."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_kit_fields import CLAY, GRASS
from pd_kit_matter import noise
from pd_zone_fields_piers import MARGIN, clay_post
from pd_zone_fields_tools import bezier

BAG = ((84, 76, 62), (112, 102, 84), (138, 128, 106), (164, 154, 128), (186, 178, 150))
SEAM = (96, 80, 60)
ROPE = ((176, 150, 104), (120, 98, 66))


def sandbag(pixels, left, top, wide, tall, tone):
    """One bag lying on its side: rounded ends, lit along its top, its seam a mid brown."""
    for row in range(tall):
        inset = 1 if row in (0, tall - 1) else 0
        shade = tone + (1 if row == 0 else 0) - (1 if row >= tall - 2 else 0)
        for column in range(left + inset, left + wide - inset):
            if 0 <= top + row < pixels.shape[0] and 0 <= column < pixels.shape[1]:
                edge = column in (left + inset, left + wide - inset - 1)
                pixels[top + row, column] = (*BAG[max(0, min(4, shade - edge))], 255)
    for column in range(left + 1, left + wide - 1):
        if 0 <= top + tall < pixels.shape[0] and 0 <= column < pixels.shape[1] and pixels[top + tall, column, 3]:
            pixels[top + tall, column, :3] = SEAM

    return pixels


def bags(pixels, box, seed):
    """Bags laid in courses, each course shifted its own way, some slumped lower, a few gone from
    the top course so the clay shows, the lowest ones squashed wide by the weight on them."""
    left, top, right, foot = box
    random = np.random.default_rng(seed)
    row = top
    while row < foot:
        x = left - int(random.integers(0, 6))
        low = row > foot - 12
        while x < right:
            wide = int(random.integers(10, 13) if low else random.integers(7, 11))
            if row > top or random.random() > 0.3:
                sandbag(pixels, x, row + int(random.choice((0, 0, 0, 1))), wide, 5, int(random.integers(1, 4)))
            x += wide - 1
        row += 5

    return pixels


OLD_BAMBOO = {letter: tuple(int(channel * 0.72 + 30) for channel in np.mean([BAMBOO[letter], (128, 120, 104)], 0)) for letter in BAMBOO}


def stake(pixels, x, top, foot, lean):
    """A bamboo stake driven into the mud a little askew, cut slant at its top, grey with age."""
    random = np.random.default_rng(x * 7 + top)
    nodes = set(top + 3 + np.cumsum(random.integers(6, 12, 6)))
    for row in range(top, foot):
        at = x + int(round(lean * (row - top) / max(1, foot - top)))
        tones = 'hms' if row not in nodes else 'mds'
        for i, letter in enumerate(tones):
            if not (row == top and i == 2) and 0 <= at + i < pixels.shape[1]:
                pixels[row, at + i] = (*OLD_BAMBOO[letter], 255)
        for edge in (at - 1, at + 3):
            if 0 <= edge < pixels.shape[1]:
                pixels[row, edge] = (*OLD_BAMBOO['d'], 255)

    return pixels


def revetment():
    """The levee's first post, shored by the village: stakes before a wall of sandbags, roped."""
    pixels = clay_post(32, 48, dict(foot=3, waist=2, step=3, knee=0.6, mark=18, apron=12), 41)
    pixels = bags(pixels, (MARGIN - 3, 9, MARGIN + 35, 44), 42)
    for x, top, lean in ((MARGIN - 5, 7, 1), (MARGIN + 8, 3, -1), (MARGIN + 23, 10, 0), (MARGIN + 34, 5, -2)):
        pixels = stake(pixels, x, top, 46, lean)
    for i, (x, y) in enumerate(bezier((MARGIN - 5, 13), (MARGIN + 14, 20), (MARGIN + 36, 12), 80)):
        pixels[int(round(y)), int(round(x))] = (*ROPE[i % 3 == 0], 255)

    return pixels


def slope():
    """The last post before the ferry gave way: a fan of clay slid down to the water, grassed over."""
    pixels = clay_post(32, 42, dict(foot=16, waist=1, step=3, knee=0.25, mark=18, apron=12, mud=(8, 12)), 61)
    height, width = pixels.shape[:2]
    random = np.random.default_rng(62)
    solid = pixels[..., 3] > 0
    for column in range(width):
        rows = np.flatnonzero(solid[:, column])
        if len(rows) and rows[0] > 8 and random.random() < 0.7:
            for step in range(int(random.integers(1, 4))):
                pixels[rows[0] - step, column] = (*GRASS[int(random.integers(2, 5))].round().astype(int), 255)
    tops = noise((width, 16), (5, 3), 63)[0]
    for column in range(width):
        rows = np.flatnonzero(solid[:, column])
        if len(rows) and tops[column] > 0.3:
            pixels[rows[0] + 1, column, :3] = CLAY[5].round().astype(int)

    return grown_into(pixels, LANDING_ROW)


# the row of the slope the boats' landing comes in at, on its left
LANDING_ROW = 12


def grown_into(pixels, row):
    """From `row` down its left side is one clay with the landing beside it: no dark line there."""
    for line in pixels[row:]:
        solid = np.flatnonzero(line[:, 3])
        inner = line[solid[4]].copy()
        for column in solid[:4]:
            if np.abs(line[column, :3] - CLAY[0]).max() < 2:
                line[column] = inner

    return pixels


KINDS = {'fields-post-shored': revetment, 'fields-post-slid': slope}
