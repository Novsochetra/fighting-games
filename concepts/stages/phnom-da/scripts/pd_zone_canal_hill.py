"""The tower's hill over the old canal: the painted tower on its terrace, and under it a wooded slope of our own, two
slate greens darker than the mist, coming up to the terrace from both sides, three stretches of an old stair showing
through the trees. Light from the left; the last row is the hill's foot."""
import numpy as np

from pd_back_water_far import tower
from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_fx_tools import wavy

WOOD = tones('354a50', '41585c', '536c69', '6e8a7f', '8fa699')
STEPS_OF_LIGHT = (-0.62, 0.12, 0.62, 1.15)
STAIR = tones('5a6f70', '87968e')
# the terrace's last row, by the painting's own height
TERRACE = 0.54
# where the slope's edge runs: share of the way down, share of half the width out from the middle
EDGE = [(0, 0.42), (0.12, 0.5), (0.24, 0.55), (0.4, 0.68), (0.6, 0.78), (0.8, 0.96), (1, 1.0)]
# stretches of the stair: share of the way down, columns off the middle, how wide, how many steps
STEPS = [(0.04, 0, 5, 2), (0.27, -2, 6, 1), (0.5, 1, 7, 2)]


def wooded_hill(width, ramps, high):
    """The tower at that width of the painting's, its terrace `high` rows over the hill's foot."""
    painted = np.array(tower(width, ramps))
    terrace = round(painted.shape[0] * TERRACE)
    pixels = np.zeros((terrace + high, width, 4), np.uint8)
    slope(pixels, terrace - 1, width / 2)
    above = painted[:terrace]
    solid = above[..., 3] > 0
    pixels[:terrace][solid] = above[solid]

    return picture_of(pixels)


def slope(pixels, top, middle):
    """Crowns over crowns from the terrace down, big and small, those at the edge standing out of it; the hill's own
    swells light and dark across them, the lee side a tone darker."""
    rows, width = pixels.shape[:2]
    downs, outs = zip(*EDGE)
    edge = wavy((1, rows), 9, 1, 44)[0] * 2
    for row in range(top, rows):
        reach = round(np.interp((row - top) / (rows - top), downs, outs) * width / 2 - 4 + edge[row])
        pixels[row, round(middle) - reach:round(middle) + reach] = (*WOOD[1], 255)

    swells = wavy(pixels.shape[:2], 22, 9, 43) * 0.36
    chance = np.random.default_rng(47)
    for row in np.arange(top + 5, rows + 7, 2.6):
        share = (row - top) / (rows - top)
        reach = np.interp(share, downs, outs) * width / 2 - 3
        for x in middle + chance.uniform(-reach, reach, round(reach / 6)):
            across = (x - middle) / reach
            half = chance.choice([2.6, 3.4, 4.4, 6.2]) * (0.8 + share * 0.4)
            # the pale west lies along the hill's own edge, so that it stands off the storm behind it
            edge_light = 0.5 * (across < -0.72) + 0.3 * (share < 0.12)
            crown(pixels, (x, row), half, swells + edge_light - 0.62 * np.clip((across - 0.05) * 2, -0.3, 0.8))

    for share, off, wide, steps in STEPS:
        for step in range(steps):
            left = round(middle + off - wide / 2 + step % 2)
            row = round(top + 2 + share * (rows - top)) + step * 2
            pixels[row, left:left + wide] = (*STAIR[1], 255)
            pixels[row + 1, left:left + wide] = (*STAIR[0], 255)


def crown(pixels, place, half, light_there):
    x, y = place
    for row in range(max(0, round(y - half * 0.8)), min(pixels.shape[0], round(y + half))):
        for column in range(max(0, round(x - half)), min(pixels.shape[1], round(x + half) + 1)):
            across, down = (column - x) / half, (row - y) / (half * 0.8)
            if across**2 + down**2 > 1:
                continue

            light = -across * 0.5 - down * 0.7 + light_there[row, column] + ((column * 5 + row * 11) % 7 == 0) * 0.2
            pixels[row, column] = (*WOOD[int(np.digitize(light, STEPS_OF_LIGHT))], 255)
