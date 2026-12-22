"""The raiders' second craft on the old canal: a raft of big bamboos lashed in two beds, their ends
uneven and bent up at the bow, with a low thatched hutch over its after half, a roof to stand on, and a
steering sweep over the stern. It comes from behind, its bow to the right. Light from the left."""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_back_water_fields import tones
from pd_zone_canal_boats import far_lane
from pd_zone_canal_things import cane, drawn

BOATS = GAME / 'sprites/boats'
WIDTH, HEIGHT = 124, 50
# the walked bed: its first column, how wide, and its row; the hutch's roof over it
DECK = (14, 96, 30)
ROOF = (8, 46, 26)
CANE = tones('30241c', '5d4a30', '8d7448', 'b99b62', 'd6bd82')
THATCH = tones('2a2320', '4a3d31', '6b5a44', '8b775a', 'a89471')
WALL = tones('3b3026', '53442f', '6a573a')
CLOTH = tones('24383f', '3d5a60', '64858a')
# each cane of the raft: its first and last column, its row, how far its bow end is bent up
BEDS = [((9, 118), 30, 6), ((5, 112), 34, 5), ((11, 116), 38, 7), ((3, 108), 42, 4)]
# where the bed is lashed: column, how wide
LASHED = [(22, 3), (47, 2), (71, 3), (93, 2)]


def bamboo(pixels, span, row, bent):
    """One big bamboo on its side, four rows thick, a node every dozen columns, its bow bent up."""
    first, last = span
    for column in range(first, last):
        up = round(bent * max(0, (column - last + 22) / 22) ** 1.8)
        node = (column * 3 + row * 5) % 41 < 3
        for down, tone in enumerate((4, 3, 2, 0)):
            shade = tone - (1 if node and down else 0) - (row > 34 and down < 3) - (row > 40 and down < 2)
            pixels[row + down - up, column] = (*CANE[max(0, shade)], 255)
        if column in (first, last - 1):
            pixels[row + 1 - up:row + 3 - up, column] = (*CANE[0], 255)


def lashings(pixels, columns):
    for column, wide in columns:
        for row in range(30, 45):
            pixels[row, column + (row > 36):column + wide + (row > 36)] = (*CANE[1 if row % 3 else 0], 255)
    for row, column in ((45, 24), (46, 25), (45, 72)):
        pixels[row, column] = (*CANE[2], 255)


def hutch(pixels):
    """A woven back wall in the roof's shade, three posts, and the thatch: long uneven strokes laid over a
    ridge cane, its hem ragged, a step of its own here and there."""
    left, across, rise = DECK[0] + ROOF[0], ROOF[1], ROOF[2]
    top = DECK[2] - rise
    for column in range(left + 4, left + across - 14):
        for row in range(top + 12, DECK[2]):
            plait = (column + row * 2) % 7 < 2
            pixels[row, column] = (*WALL[int(plait) + (row > top + 19)], 255)
    for column in (left + 2, left + across - 15, left + across - 4):
        cane(pixels, [(column, DECK[2] - 1), (column, top + 10)], CANE[:4], 2, 8)

    chance = np.random.default_rng(12)
    hem = np.repeat(chance.integers(-1, 3, across // 2 + 2), 2)[:across + 4]
    for column in range(-2, across + 2):
        strand = int(chance.integers(0, 3))
        edge = min(column + 2, across + 1 - column)
        for row in range(2 + (edge < 2), 13 + hem[column + 2] - (edge < 2) * 2):
            tone = 3 - (row > 8) + (strand == 0) - (strand == 2) - ((row + strand * 2) % 9 == 0)
            pixels[top + row, left + column] = (*THATCH[int(np.clip(tone, 1, 4))], 255)
        pixels[top + 12 + hem[column + 2] - (edge < 2) * 2, left + column] = (*THATCH[0], 255)
    pixels[top, left:left + across] = (*CANE[4], 255)
    pixels[top + 1, left:left + across] = (*CANE[1], 255)
    for column in (left + 9, left + 23, left + 36):
        pixels[top:top + 4, column:column + 2] = (*CANE[0], 255)


def stowed(pixels):
    """On the fore deck a covered basket and a wet blue cloth thrown over the hutch's last post."""
    floor, column = DECK[2], DECK[0] + 74
    for row, (first, last) in enumerate(((3, 9), (1, 11), (0, 12), (0, 12), (1, 11), (1, 11), (2, 10))):
        for x in range(first, last):
            tone = 3 if x < 4 else 2 if x < 8 else 1
            pixels[floor - 7 + row, column + x] = (*CANE[tone - ((x + row) % 3 == 0)], 255)
    pixels[floor - 6, column:column + 13] = (*CANE[0], 255)
    left = DECK[0] + ROOF[0] + ROOF[1] - 5
    for row, (first, last) in enumerate(((0, 4), (0, 5), (0, 5), (0, 5), (1, 5), (1, 4), (2, 4))):
        for x in range(first, last):
            pixels[floor - 14 + row, left + x] = (*CLOTH[2 if x == first else 1 if x < last - 1 else 0], 255)


def hutched(pixels):
    hutch(pixels)
    stowed(pixels)


def raft(loaded=hutched, beds=BEDS, lashed=LASHED):
    """The bed of bamboos with what is built on it (`loaded`)."""
    pixels = drawn(WIDTH, HEIGHT)
    cane(pixels, [(26, 23), (0, 44)], CANE[:4], 2, 99)
    pixels[42:48, 0:4] = (*CANE[1], 255)
    for span, row, bent in reversed(beds):
        bamboo(pixels, span, row, bent)

    lashings(pixels, lashed)
    loaded(pixels)
    far_lane(pixels, 0.78)

    return Image.fromarray(pixels)


def wrecked(picture):
    """Her lashings gone: the bamboos fanning apart, what stood on them down on one side."""
    whole = np.array(picture)
    pixels = drawn(WIDTH, HEIGHT + 8)
    for column in range(WIDTH):
        slip = abs(column - 64) // 12
        for row in range(HEIGHT):
            down = row + 8 - slip if row >= 30 else row + 4 + max(0, (40 - column) // 6)
            if whole[row, column, 3] and 0 <= down < HEIGHT + 8 and not (row >= 30 and 60 < column < 68 + row % 5):
                pixels[down, column] = whole[row, column]

    return Image.fromarray(pixels)
