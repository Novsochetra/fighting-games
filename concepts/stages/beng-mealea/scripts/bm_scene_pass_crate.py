"""The last camp's two crates, low enough to stand clear of the shelf over them: boards in frames, a sheet over the taller
one, pulled tight across its corners and tied down with a rope, and somebody's krama folded over the other's edge. One lamp burns at its
left and one at its right, and both light it as they light all that stands there (bm_scene_pass_things.py). Every
colour is the one that is seen without them: the zone's own light, which the game lays over it, is taken off again
(bm_scene_pass_light.py).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_crate.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import noise, ramp
from bm_scene_pass_relit import under_shade

SIZE, SPOT = (50, 34), (849, 112)
LINE = np.array([23, 29, 41])
BOARDS = ramp('#322b29', '#4b3d34', '#685343', '#85705a')
CLOTH = ramp('#33424e', '#465864', '#62747d', '#87979b')
KRAMA = ramp('#4c1f1f', '#7a2c25', '#a63f2e', '#c9603f')
CREAM = np.array([150, 142, 122])
ROPE = ramp('#4d4638', '#857a5e', '#b3a67f', '#d8cda4')
# the boxes: first column, past the last one, top row; and the row under their feet
BOXES, FOOT = ((3, 28, 10), (28, 47, 15)), 34
# the sheet's upper edge, square over the box's corners and then down onto the other's lid, and its hem, a point every so
# often
OVER = ((1, 19), (2, 12), (3, 9), (4, 8), (15, 9), (26, 8), (27, 9), (28, 11), (30, 14), (33, 15))
HEM = ((1, 25), (3, 28), (7, 26), (11, 23), (15, 24), (18, 21), (23, 22), (27, 25), (30, 21), (33, 17))
# each fold runs from a corner it is pulled over: where it leaves that, how it leans, how far down it goes
FOLDS = ((4, 0.1, 27), (5, 0.42, 22), (6, 0.86, 17), (25, -0.62, 18), (26, -0.2, 22), (27, 0.12, 24))
# the rope: down the front of the box and once round it
DOWN, ROUND = 15, 17
SCARF = ((35, 13, 23), (36, 12, 26), (37, 12, 27), (38, 12, 27), (39, 12, 26), (40, 12, 23), (41, 12, 22), (42, 12, 22), (43, 13, 20))


def toned(light, colours):
    return colours[np.clip((light * 3.99).astype(int), 0, 3)]


def box(light, left, right, top):
    """Upright boards in a frame of two rails and two posts, whatever of it looks up or left catching what there is."""
    light[top:FOOT, left:right] = 0.05
    for i, x in enumerate(range(left + 4, right - 4, 5)):
        light[top + 5:FOOT - 5, x:min(right - 4, x + 5)] = 0.34 + 0.12 * (i % 3 == 1) - 0.08 * (i % 4 == 2)
        light[top + 5:FOOT - 5, x] = 0.05

    for row in (top, FOOT - 6):
        light[row:row + 5, left:right] = np.array([0.92, 0.64, 0.56, 0.42, 0.05])[:, None]

    for x in (left, right - 5):
        light[top + 1:FOOT - 1, x:x + 5] = np.array([0.7, 0.56, 0.5, 0.4, 0.05])
        # what holds the frame together
        light[[top + 2, FOOT - 4], x + 2] = 0.05


def cloth(light):
    """Where the sheet lies, and its folds in `light`."""
    x = np.arange(SIZE[0])
    over, hem = (np.interp(x, *zip(*way)).round().astype(int) for way in (OVER, HEM))
    y = np.arange(SIZE[1])[:, None]
    there = (x >= OVER[0][0]) & (x <= OVER[-1][0]) & (y >= over) & (y <= hem)
    folded = 0.5 + 0.1 * noise(SIZE, (6, 9), 5)
    for at, lean, foot in FOLDS:
        way = at + lean * (y - 8)
        down = np.clip((foot - y) / 5, 0, 1)
        folded += down * (0.24 * (np.abs(x - way + 0.5) < 1) - 0.34 * (np.abs(x - way - 1.2) < 1))

    # its right half is turned from the day, and what lies down the side of the box is darker
    folded -= 0.08 * (x > 16) + 0.14 * (x > 27)
    folded = np.where(y - over < 1, 0.95, np.where(y - over < 3, folded + 0.2, folded)) - 0.1 * np.clip((y - 20) / 10, 0, 1)
    light[there] = np.where(hem - y < 1, 0.2, folded).clip(0.05, 1)[there]

    return there


def rope(pixels, there):
    """Two turns of it, twisted, their shade under them, and a knot where they cross."""
    way = [(ROUND + (x > 8) + (x > 20), x, 0) for x in range(1, 29)] + [(y, DOWN, 1) for y in range(9, FOOT - 1)]
    for y, x, upright in way:
        if pixels[y, x, 3] and (there[y, x] or upright):
            pixels[y + 1 - upright, x + upright, :3] = LINE if there[y, x] else LINE * 0.9
            pixels[y, x, :3] = ROPE[1 + (x + y) % 2 + (upright and y < 12)]

    for y, x, tone in ((17, 14, 3), (17, 15, 3), (18, 14, 2), (18, 15, 3), (18, 16, 1), (19, 14, 2), (20, 13, 2), (21, 13, 1), (19, 17, 2), (20, 18, 2)):
        pixels[y, x, :3] = ROPE[tone]


def scarf(pixels):
    """The krama: red, a pale line across it and down it every few threads, a fringe at its foot."""
    for x, top, foot in SCARF:
        for y in range(top, foot + 1):
            thread = (y - top) % 5 == 3 or x in (38, 42)
            fringe = y > foot - 2 and x % 2
            # it is folded over the edge there: lit where it lies on the lid, dark along the turn
            tone = 3 if y == top else 1 if x > 41 or y > foot - 3 or y == top + 4 else 2
            if not fringe:
                pixels[y, x, :3], pixels[y, x, 3] = CREAM * (0.82 if x > 41 else 1) if thread else KRAMA[tone], 255


def lined(pixels):
    """One line round all of it."""
    solid = np.pad(pixels[..., 3] > 0, 1)
    near = solid[:-2, 1:-1] | solid[2:, 1:-1] | solid[1:-1, :-2] | solid[1:-1, 2:]
    ring = near & ~solid[1:-1, 1:-1]
    pixels[ring, :3], pixels[ring, 3] = LINE, 255


def crate():
    wide, tall = SIZE
    light = np.full((tall, wide), np.nan)
    pixels = np.zeros((tall, wide, 4))
    for each in BOXES:
        box(light, *each)

    solid = ~np.isnan(light)
    pixels[solid, :3], pixels[solid, 3] = toned(np.nan_to_num(light), BOARDS)[solid], 255

    there = cloth(light)
    # the sheet's own shade on the boards under its hem
    under = np.roll(there, 2, 0) & ~there & solid
    pixels[under, :3] = LINE
    pixels[there, :3], pixels[there, 3] = toned(np.nan_to_num(light), CLOTH)[there], 255

    rope(pixels, there)
    scarf(pixels)
    lined(pixels)
    pixels[FOOT - 1, BOXES[0][0] - 1:BOXES[1][1] + 1] = (*LINE, 255)
    pixels[..., :3] = under_shade(SPOT, pixels[..., :3])
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


if __name__ == '__main__':
    print(save(crate(), 'backdrops/beng-mealea/dress/hide-crates.png', most=600, soft=True))
