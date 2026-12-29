"""What the gate tower's own cut leaves bare, drawn pixel by pixel at the sprite's size: the warm
dark inside the doorway with a lamp far in, turned balusters in the window so that it never reads as
a second door, a bronze standing lamp on the plinth (unlit: the game lights it when the boss has
yielded) and moss, a creeper and dry grass on its ledges.
"""
import numpy as np
from PIL import Image

DEEP = (14, 29, 38)
# the light of the lamp far inside, from none to full
GLOW = [DEEP, (20, 38, 46), (44, 48, 46), (64, 46, 40), (82, 52, 40), (118, 68, 42), (140, 78, 44)]
DITHER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
FLAME_FAR = [(253, 228, 160), (236, 162, 76)]
SILL = [(118, 68, 42), (170, 94, 46)]
# a turned baluster's row: its half width, and the three shades across it
PROFILE = [2, 2, 1, 2, 2, 1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 2, 2, 1, 2, 2]
BALUSTER = [(168, 142, 100), (116, 122, 100), (40, 66, 76)]
LEAF = [(24, 50, 48), (52, 76, 56), (90, 104, 62), (150, 142, 78)]
STRAW = [(140, 100, 52), (204, 156, 92), (244, 212, 140)]
BRONZE = {'#': (10, 22, 30), '1': (82, 52, 40), '2': (140, 78, 44), '3': (210, 128, 56), '4': (253, 228, 160)}
# a standing lamp: its bowl, the knop on its stem, its foot
STANDING = [
    '.##44444444##.',
    '#433333322221#',
    '.#3333222211#.',
    '..#33222111#..',
    '...##2211##...',
    '.....#32#.....',
    '.....#32#.....',
    '....#3221#....',
    '.....#32#.....',
    '.....#32#.....',
    '.....#32#.....',
    '.....#32#.....',
    '....#3221#....',
    '...#332211#...',
    '..#33222111#..',
    '.##########...',
]
# [x, foot row] of the lamp's left pixel and foot; the wick is over its bowl
LAMP = (146, 226)
MOSS = [(105, 50, 15), (184, 51, 12), (119, 30, 11), (71, 123, 9), (28, 226, 16), (196, 227, 20), (150, 113, 10)]
CREEPERS = [(172, 126, 34), (211, 122, 22), (116, 125, 12)]
TUFTS = [(14, 249, 9), (58, 249, 6), (206, 249, 8)]


def put(values, x, y, colour):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*colour, 255)


def inside(values, opening):
    """The doorway stands open on a lamp far in: its light rises soft from the floor, dithered so
    that no ring shows, under the dark of the lintel."""
    left, top, right, bottom = opening
    x, y = (left + right) // 2, bottom - 17
    dark = values[top + 8, left + 4, :3].astype(int)
    hole = np.abs(values[top:bottom, left:right, :3].astype(int) - dark).max(axis=2) <= 6
    rows, columns = np.mgrid[top:bottom, left:right]
    share = np.clip(1.15 - np.hypot((columns - x) / 13, (rows - y - 6) / 38), 0, 1)
    level = np.minimum((share * (len(GLOW) - 1) + DITHER[rows % 4, columns % 4]).astype(int), len(GLOW) - 1)
    values[top:bottom, left:right, :3][hole] = np.array(GLOW)[level][hole]

    for spot_x, spot_y, shade in [(0, 0, 0), (0, -1, 0), (-1, 0, 1), (1, 0, 1), (0, 1, 1), (0, -2, 1)]:
        put(values, x + spot_x, y + spot_y, FLAME_FAR[shade])

    for spot_x in range(left + 1, right - 1):
        put(values, spot_x, bottom - 2, SILL[spot_x < x + 3])


def balusters(values, hole):
    left, top, right, bottom = hole
    tall = bottom - top
    for centre in range(left + 3, right - 1, 6):
        for row in range(tall):
            half = PROFILE[row * len(PROFILE) // tall]
            for x in range(-half, half + 1):
                put(values, centre + x, top + row, BALUSTER[(x + half) * 3 // (2 * half + 1)])


def moss(values, at, seed):
    """A cushion along a ledge whose top row is `at`, lit above, a few drips below."""
    rng = np.random.default_rng(seed)
    x, y, width = at
    for i in range(width):
        height = min(1 + min(i, width - 1 - i) // 2, 3) + int(rng.integers(0, 2))
        for up in range(height):
            shade = 3 if up == height - 1 and rng.random() < 0.55 else 2 if up else 1
            put(values, x + i, y - up, LEAF[shade])

        for down in range(1, int(rng.integers(1, 5)) if rng.random() < 0.35 else 1):
            put(values, x + i, y + down, LEAF[1])


def creeper(values, at, seed):
    rng = np.random.default_rng(seed)
    x, y, length = at
    for step in range(length):
        x += int(rng.integers(-1, 2)) if step % 4 == 3 else 0
        put(values, x, y + step, LEAF[0])
        if step % 3 == 1:
            side, lit = (-2, 3) if step % 6 == 1 else (1, 2)
            for leaf_x, leaf_y in [(0, 0), (1, 0), (0, 1)]:
                put(values, x + side + leaf_x, y + step + leaf_y, LEAF[lit - (leaf_x + leaf_y > 0)])


def tuft(values, at, seed):
    """Dry grass at the wall's foot, its blades lit on the sunward side."""
    rng = np.random.default_rng(seed)
    x, y, blades = at
    for i in range(blades):
        lean = (i - blades / 2) / 3
        for up in range(int(rng.integers(4, 10))):
            put(values, round(x + i + lean * up / 3), y - up, STRAW[2 if up > 5 else int(i < blades / 2)])


def lamp(values, at):
    left, foot = at
    for row, line in enumerate(STANDING):
        for x, mark in enumerate(line):
            if mark != '.':
                put(values, left + x, foot - len(STANDING) + row, BRONZE[mark])


def dressed(picture, opening):
    values = np.asarray(picture.convert('RGBA')).copy()
    inside(values, opening)
    balusters(values, (184, 148, 201, 196))
    for seed, at in enumerate(MOSS):
        moss(values, at, seed)

    for seed, at in enumerate(CREEPERS):
        creeper(values, at, seed + 20)

    for seed, at in enumerate(TUFTS):
        tuft(values, at, seed + 40)

    lamp(values, LAMP)

    return Image.fromarray(values)
