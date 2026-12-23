"""What the raiders of the passages work and shut the way with, drawn line by line in the zone's own light: two iron
bars with flat claws and a cane lever on a block they were for, and a hurdle of straight sharpened bamboo.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_iron.py

`dress/pass-bars.png`, and `sprites/lake/bm-fence-passages.png`: as it stands, hacked at, broken down.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp
from bm_props_matter import blank, lay
from bm_scene_pass_cane import CANE, NAVY, OLD, knots, lashed, rod
from bm_scene_pass_cellar import stone
from bm_scene_pass_stone import painted

# from the side away from the light to the edge that takes it
IRON = ramp('#222d3b', '#34434f', '#7e98a4')


# (foot, head): what stands behind, then the stakes that cross before it, each to its point, then the rails they are
# tied to
POSTS = (((9, 41), (9, 11)), ((21, 41), (22, 7)), ((33, 41), (32, 12)))
STAKES = (
    ((6, 40), (15, 5)), ((36, 40), (27, 3)), ((29, 40), (4, 9)), ((13, 40), (38, 8)), ((17, 33), (0, 28)), ((25, 33), (41, 29)),
)
RAILS = (((4, 20), (38, 19)), ((3, 33), (39, 34)))


def rested(pixels, x):
    """The dark a pole's foot has where it stands on the stone."""
    pixels[-1, max(0, x - 3):x + 4] = (*NAVY, 255)
    pixels[-2, [max(0, x - 2), min(pixels.shape[1] - 1, x + 2)]] = (*NAVY, 255)


def hurdle(posts=POSTS, stakes=STAKES, rails=RAILS, ties=((10, 18), (27, 17), (12, 32), (26, 32))):
    pixels = np.zeros((43, 42, 4), np.uint8)
    for foot, head in posts:
        rod(pixels, foot, head, CANE, 3.4)
        knots(pixels, foot, head, 12, CANE)

    for i, (start, end) in enumerate(stakes):
        rod(pixels, start, end, OLD if i % 3 else CANE, 2.2, tip=6)

    for start, end in rails:
        rod(pixels, start, end, OLD, 2.8)

    for x, y in ties:
        lashed(pixels, x, y)

    for (x, y), _ in (*posts, *stakes):
        if y > 38:
            rested(pixels, x)

    return pixels


def hacked():
    """Its heads cut off, half its stakes gone, one rail hanging by its cord."""
    return hurdle(
        posts=(((9, 41), (9, 17)), ((21, 41), (21, 27)), ((33, 41), (32, 15))),
        stakes=(((7, 40), (14, 14)), ((24, 40), (1, 15)), ((18, 40), (41, 16)), ((17, 33), (0, 28)), ((25, 33), (41, 29)), ((31, 40), (24, 23))),
        rails=(((4, 20), (20, 30)), ((3, 33), (39, 34))), ties=((8, 21), (12, 32), (26, 32)),
    )


def down():
    """What is left of it: two stumps, and what was tied to them flat on the floor."""
    return hurdle(
        posts=(((9, 41), (8, 33)), ((33, 41), (34, 35))), stakes=(((14, 39), (0, 32)), ((18, 39), (31, 30)), ((26, 40), (41, 34)), ((12, 40), (24, 35))),
        rails=(((3, 40), (39, 38)),), ties=((7, 37), (31, 36)),
    )


def leaning(pixels, foot, head, colours):
    """A thin round bar row by row, so its one light edge runs unbroken from its foot to its head."""
    for y in range(head[1], foot[1] + 1):
        x = round(np.interp(y, (head[1], foot[1]), (head[0], foot[0])))
        for across, colour in enumerate((NAVY, colours[2], colours[1], NAVY)):
            pixels[y, x + across - 1] = (*colour, 255)


def claw(pixels, x, y):
    """The end of a bar beaten flat: a little wider than the bar, a notch in it."""
    for row, line in enumerate(('.kk.kk.', 'khmkhdk', 'khmmmdk', '.khmdk.')):
        for column, letter in enumerate(line):
            if letter != '.':
                pixels[y + row, x + column] = (*dict(k=NAVY, h=IRON[2], m=IRON[1], d=IRON[0])[letter], 255)


def bars():
    """Two bars and a cane, leaning one way on the block they are for."""
    block = blank(34, 42)
    stone(block, (9, 25, 31, 41), 0.42, 5)
    block.light[25:27, 9:11], block.light[25, 29:31] = np.nan, np.nan
    block.ink[np.isnan(block.light)] = ''
    pixels = np.asarray(painted(lay(blank(34, 42), block))).copy()
    leaning(pixels, (3, 40), (17, 5), CANE)
    for row in (12, 22, 33):
        x = round(np.interp(row, (5, 40), (17, 3)))
        pixels[row, x:x + 2, :3] = CANE[0]

    for foot, head in (((10, 40), (20, 11)), ((20, 40), (28, 17))):
        leaning(pixels, foot, head, IRON)
        claw(pixels, head[0] - 2, head[1] - 3)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    print(save(bars(), 'backdrops/beng-mealea/dress/pass-bars.png', most=30))
    print(save(Image.fromarray(np.hstack([hurdle(), hacked(), down()])), 'sprites/lake/bm-fence-passages.png', most=24))
