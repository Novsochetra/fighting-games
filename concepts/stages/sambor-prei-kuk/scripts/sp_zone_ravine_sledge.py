"""The raiders' sledge, the third wave's cover in the Ravine (`dress/hide-sledge.png`): a great rough block of
laterite, chipped all round, its top and its left edge in the sun and its right side turned away in blue-teal
steps, lashed down over a timber sledge that rides on three logs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_ravine_sledge.py

`sp_covers.py` writes it with the other covers; this remakes the sledge alone.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from sp_dress_kit import grounded, save
from sp_layers_west_kit import image

SIZE = (60, 46)
# the block's front, and the column its shaded side starts at
LEFT, TOP, RIGHT, FOOT, TURNS = 7, 0, 53, 30, 43
STONE = np.array([(112, 62, 50), (146, 82, 58), (176, 104, 68), (202, 130, 84)], float)
AWAY = np.array([(84, 84, 90), (62, 74, 86), (44, 58, 72)], float)
SUN, EDGE, PIT = (252, 212, 150), (30, 36, 48), (88, 48, 44)
ROPE, ROPE_LIT, ROPE_LOW = (206, 170, 108), (246, 218, 160), (112, 80, 56)
WOOD, WOOD_LIT, WOOD_LOW = (160, 112, 74), (222, 174, 114), (92, 64, 54)
# (corner x, corner y, across, down) of what has been knocked off it
CHIPS = [(7, 0, 7, 4), (53, 0, 6, 7), (24, 0, 5, 2), (7, 16, 2, 6), (53, 21, 3, 5), (7, 30, 4, 3), (36, 0, 3, 1)]


def block_mask():
    mask = np.zeros((SIZE[1], SIZE[0]), bool)
    mask[TOP:FOOT, LEFT:RIGHT] = True
    for x, y, across, down in CHIPS:
        for row in range(down):
            gone = round(across * (1 - row / down))
            at = row + y if y < FOOT else FOOT - 1 - row
            first = x if x < RIGHT else RIGHT - gone
            mask[at, first - (gone // 2 if LEFT < x < RIGHT else 0):first + gone] = False

    return mask


def block(chance):
    mask = block_mask()
    rows, columns = np.indices(mask.shape)
    rough = ndimage.gaussian_filter(chance.random(mask.shape), (1.4, 2.6))
    rough = (rough - rough.min()) / np.ptp(rough)
    light = 0.95 - (rows - TOP) / 60 - (columns - LEFT) / 130 + (rough - 0.5) * 0.9
    out = STONE[np.clip((light * 4).astype(int), 0, 3)]
    # it turns away along a broken arris, a step darker every few columns
    arris = TURNS + np.round(1.5 * np.sin(rows / 3.1) + (rows % 7 == 3)).astype(int)
    away = columns >= arris
    out[away] = AWAY[np.clip((columns - arris) // 4, 0, 2)][away]
    out[(columns == arris - 1) & (rows % 5 != 0)] = STONE[3]
    for _ in range(22):
        x, y = int(chance.integers(LEFT + 3, TURNS - 4)), int(chance.integers(TOP + 5, FOOT - 3))
        out[y, x:x + int(chance.integers(1, 3))] = PIT
        out[y + 1, x + 1] = STONE[3]

    up = mask & ~np.roll(mask, 1, axis=0)
    west = mask & ~np.roll(mask, 1, axis=1)
    out[up | np.roll(up, 1, axis=0) & (columns < TURNS)] = SUN
    out[west & (rows < FOOT - 4)] = SUN
    edge = mask & ~ndimage.binary_erosion(mask, np.ones((3, 3))) & ~up & ~west
    out[edge & ((columns > TURNS) | (rows > FOOT - 6))] = EDGE

    return image(np.dstack([out, mask * 255.0]))


def rope(draw, x, top, foot):
    for y in range(top, foot + 1):
        draw.line((x, y, x + 2, y), fill=(*ROPE, 255))
        draw.point((x + y % 3, y), fill=(*ROPE_LOW, 255))
        draw.point((x, y), fill=(*ROPE_LIT, 255))
        draw.point((x + 3, y), fill=(*ROPE_LOW, 255))


def log(draw, x, y):
    """a log end on, its rings and its split"""
    draw.ellipse((x - 5, y - 5, x + 4, y + 4), fill=(*WOOD_LOW, 255))
    draw.ellipse((x - 4, y - 5, x + 3, y + 3), fill=(*WOOD, 255))
    draw.ellipse((x - 3, y - 4, x + 1, y + 1), fill=(*WOOD_LIT, 255))
    draw.rectangle((x - 1, y - 2, x, y - 1), fill=(*WOOD_LOW, 255))


def sledge():
    out = Image.new('RGBA', SIZE)
    draw = ImageDraw.Draw(out)
    for x in (12, 30, 48):
        log(draw, x, 41)

    # one long runner, its nose turned up
    draw.polygon([(0, 28), (4, 31), (59, 31), (59, 36), (5, 36), (0, 32)], fill=(*WOOD, 255))
    draw.line([(0, 28), (4, 31), (59, 31)], fill=(*WOOD_LIT, 255))
    draw.line([(3, 36), (59, 36)], fill=(*WOOD_LOW, 255))
    out.alpha_composite(block(np.random.default_rng(7)))
    for x in (17, 34):
        rope(draw, x, TOP, 33)
        draw.rectangle((x - 1, 32, x + 4, 34), fill=(*ROPE_LOW, 255))
        draw.line((x - 1, 32, x + 3, 32), fill=(*ROPE_LIT, 255))

    # the hauling line, slack from its nose
    draw.line([(0, 30), (2, 37), (5, 43)], fill=(*ROPE, 255))

    return grounded(out, 'ra', 'sledge', thick=1.2, spread=1.12, shade=176)


if __name__ == '__main__':
    save(sledge(), 'hide-sledge')
