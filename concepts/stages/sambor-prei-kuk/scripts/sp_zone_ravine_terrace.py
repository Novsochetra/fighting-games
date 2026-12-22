"""What the fig ruin's tower stands on at the Ravine's end: worn courses of its own brick, no two of a height,
their top edge in the sun, over the ground's own painted rock, broken off stone by stone at both ends. Its
shade goes stone by stone and brick by brick too, so no line runs across it.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_west_kit import rgba
from sp_zone_ravine_stones import ART, laid_rock

TEAL = np.array([30, 56, 70], float)
BRICK = np.array([(190, 108, 66), (172, 92, 58), (206, 126, 78), (152, 80, 56), (180, 114, 78)], float)
SUN, MORTAR = np.array([240, 188, 124], float), np.array([46, 42, 43], float)
STRAW = np.array([(222, 190, 116), (186, 150, 86), (146, 120, 72)], float)
# the part of the painted rock it is, and how far each end stands back at its top
ROCK_ROW, BACK, SPREAD = 13, 34, 0.42
# it is behind the road, whose own rock is brighter
STANDS_BACK = np.array([0.76, 0.8, 0.86])


def cooled(colour, step):
    """one of the few steps from the sun down into the shade"""
    share = min(step, 4) * 0.17

    return colour * (1 - share) + TEAL * share


def rock(wide, tall):
    painted, labels = laid_rock()
    painted, labels = painted[ROCK_ROW:ROCK_ROW + tall, :wide].copy(), labels[ROCK_ROW:ROCK_ROW + tall, :wide]
    chance = np.random.default_rng(21)
    kept = np.zeros(labels.shape, bool)
    for one, (y, x) in enumerate(ndimage.center_of_mass(labels > 0, labels, range(1, labels.max() + 1)), 1):
        if np.isnan(y) or min(x, wide - x) < BACK - y * SPREAD + chance.integers(-5, 6):
            continue

        mine = labels == one
        step = int(np.clip(x / wide * 2.6 + y / tall * 2 - 0.3 + chance.uniform(-0.4, 0.4), 0, 3))
        painted[mine, :3] = cooled(painted[mine, :3] * STANDS_BACK, step)
        kept |= mine

    whole = ndimage.binary_closing(np.pad(ndimage.binary_dilation(kept, np.ones((3, 3))), 4), np.ones((4, 4)))[4:-4, 4:-4]
    whole[-6:] |= whole[-7]
    painted[~whole] = 0
    painted[whole & (labels == 0), :3] = painted[whole & (labels == 0), :3] * 0.6 + TEAL * 0.3

    return painted


def brick(values, box, colour, chip):
    """`chip` columns are gone from its upper corner, on the left if below nought"""
    left, top, right, foot = box
    part = values[top:foot, left:right]
    part[...] = (*colour, 255)
    part[0, :, :3] = colour * 0.5 + SUN * 0.5
    part[-1, :, :3] = MORTAR
    part[:, -1, :3] = MORTAR
    if chip:
        gone = slice(0, -chip) if chip < 0 else slice(part.shape[1] - chip - 1, None)
        part[0, gone] = (*MORTAR, 255)
        part[1, gone, :3] = colour * 0.72


def courses(values, middle, top, tiers):
    """`tiers` are (half its width, how tall) from the top down"""
    chance = np.random.default_rng(6)
    y = top
    for row, (half, tall) in enumerate(tiers):
        x, end = middle - half + int(chance.integers(0, 7)), middle + half - int(chance.integers(0, 9))
        while x < end:
            long = int(chance.integers(6, 14))
            share = (x - middle + half) / (2 * half)
            # one worn low, one stood out, and here and there one gone from the uppermost
            worn = int(chance.choice((-1, 0, 0, 1)))
            if row == 0 and chance.random() < 0.22 and abs(x - middle) > 34:
                x += long
                continue

            # raiders in rust fight before its lower courses: those lie a step deeper in the shade
            step = int(np.clip(share * 3.2 - 0.8 + (row > 1) * 1.3 + (row > 0) * 0.6 + chance.uniform(-0.45, 0.45), 0, 4))
            colour = cooled(BRICK[int(chance.integers(len(BRICK)))], step)
            values[y:y + tall, x:min(x + long, end)] = (*MORTAR, 255)
            brick(values, (x, y + worn, min(x + long, end), y + tall), colour, int(chance.choice((0, 0, -2, 3, -3))))
            x += long

        y += tall

    return y


def turf(values, row, columns, seed):
    """the rims' own straw along the terrace's lip, worn away in places down to the stone"""
    chance = np.random.default_rng(seed)
    mat = rgba(Image.open(ART / 'top-sp-ravine.png').convert('RGBA'))
    x = columns[0]
    while x < columns[1]:
        long, sunk = int(chance.integers(9, 26)), int(chance.integers(-1, 2))
        for i in range(x, min(x + long, columns[1])):
            strip = mat[12:25, 60 + i]
            # it thins out toward both its ends
            held = 5 + min(i - columns[0], columns[1] - i) // 2
            shown = (strip[:, 3] > 250) & (np.arange(13) < held)
            values[row + sunk:row + sunk + 13, i][shown] = strip[shown] * (0.9, 0.9, 0.92, 1)

        x += long + int(chance.choice((0, 0, 2)))


def straw(values, row_of, columns, seed):
    """dry blades in clumps along an edge, each a pixel wide, a few of them bent over it"""
    chance = np.random.default_rng(seed)
    clumps = [chance.integers(*columns) for _ in range((columns[1] - columns[0]) // 9)]
    for at in clumps:
        for i in range(int(chance.integers(3, 8))):
            x = int(at + chance.integers(-3, 4))
            high = int(chance.integers(1, 6))
            foot = row_of + int(chance.integers(0, 3))
            colour = STRAW[int(chance.integers(len(STRAW)))]
            for up in range(high + 1):
                lean = (up > high * 0.6) * (1 if i % 2 else -1)
                if 0 <= x + lean < values.shape[1]:
                    values[foot - up, x + lean] = (*(colour * (1.08 if up == high else 1)).clip(0, 255), 255)
