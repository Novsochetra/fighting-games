"""The raiders' roofed sampan on the old canal: the longboat's hull with a mat roof on cane hoops over
its after half, level on top to stand on, a rolled mat, a fish trap and a cold lamp under it. The light
is from the left; the boat comes in from ahead, so the game draws it turned round."""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_back_water_fields import tones
from pd_zone_canal_boats import bare_longboat, far_lane

BOATS = GAME / 'sprites/boats'
# the deck is the longboat's, columns 17 to 113 on row 30; the roof stands RISE over it, from this
# column of the deck on, and the picture is taller by HEAD for it
DECK = (17, 30)
RISE, HEAD = 32, 6
ROOF = (8, 48)
MAT = tones('1f1b18', '3d3427', '5d5038', '7f6e4c', 'a08c62', 'c2ad7e')
CANE = tones('2a211b', '5f4a30', '92754a', 'c4a56c')
CLOTH = tones('3a161a', '6e2226', '9c3630')


def hull(name):
    """The longboat without its pole, so that nothing stands higher than the roof."""
    pixels = bare_longboat(name)

    return np.concatenate([np.zeros((HEAD, *pixels.shape[1:]), np.uint8), pixels])


def mat_tone(row, column, tall):
    """Palm mat plaited on the slant, lit over its shoulder, its lower courses in their own shade."""
    plait = (column + row * 2) % 6 < 3
    round_off = 4 if row < 3 else 3 if row < tall * 0.45 else 2

    return MAT[max(1, round_off - (0 if plait else 1))]


def mat_roof(across, tall=15):
    """The barrel of the roof seen from its side: a ridge cane to walk on, the mat bellied under it with
    uneven patched foot, a hoop's lashing showing here and there."""
    chance = np.random.default_rng(63)
    pixels = np.zeros((tall + 7, across, 4), np.uint8)
    foot = np.repeat(chance.integers(0, 3, across // 5 + 1), 5)[:across]
    for column in range(across):
        edge = min(column, across - 1 - column)
        for row in range(2, tall + foot[column] - (2 if edge < 2 else 0)):
            pixels[row, column] = (*mat_tone(row, column, tall), 255)
        pixels[tall + foot[column] - (3 if edge < 2 else 1), column] = (*MAT[0], 255)

    pixels[0] = (*CANE[3], 255)
    pixels[1] = (*CANE[1], 255)
    pixels[0, ::11] = (*CANE[1], 255)
    pixels[2, :] = (*MAT[0], 255)
    for hoop in (5, 21):
        pixels[3:6, hoop:hoop + 2] = (*CANE[2], 255)
        pixels[6, hoop:hoop + 2] = (*CANE[0], 255)

    # worn round at its ends, a few palm strands let go along its foot
    pixels[:3, [0, -1]] = pixels[tall - 2:, [0, -1]] = 0
    for column, long in ((8, 3), (9, 2), (24, 4), (33, 2), (44, 3)):
        pixels[tall + foot[column] - 1:tall + foot[column] - 1 + long, column] = (*MAT[2], 255)

    rag(pixels, (40, 2))

    return pixels


# the raiders' red, a rag knotted round the end hoop and wet through: # lit, + its body, - its folds
RAG = ['.-##+...',
       '-++##+-.',
       '..-+#+..',
       '...+#+-.',
       '..-+++..',
       '..-+#+-.',
       '...-++..',
       '...-+-..',
       '....-...']


def rag(pixels, corner):
    x, y = corner
    for row, line in enumerate(RAG):
        for column, mark in enumerate(line):
            if mark != '.':
                pixels[y + row, x + column] = (*CLOTH['-+#'.index(mark)], 255)


def hoops(pixels, left, top, across):
    """The canes that carry it, one leaning, each with its dark side (the picture is turned round)."""
    for column, lean in ((left + 2, 0), (left + across // 2 + 3, 1), (left + across - 5, 0)):
        for row in range(top, DECK[1] + HEAD):
            at = column + (lean if row > top + 9 else 0)
            pixels[row, at:at + 3] = [(*CANE[tone], 255) for tone in (0, 1, 3 if row % 8 == 2 else 2)]


def stowed(pixels, left):
    """What lies under the roof: a rolled mat, a trap, a jar."""
    floor = DECK[1] + HEAD
    for row in range(5):
        width = 15 - (row in (0, 4)) * 2
        pixels[floor - 5 + row, left + 8 + (row in (0, 4)):left + 8 + width] = (*MAT[(4, 3, 3, 2, 1)[row]], 255)
    pixels[floor - 4:floor - 1, left + 11] = pixels[floor - 4:floor - 1, left + 18] = (*CANE[0], 255)
    for row, (start, end) in enumerate(((3, 6), (2, 7), (1, 8), (1, 8), (1, 8), (2, 7), (3, 6))):
        for column in range(start, end):
            tone = CLOTH[0] if row == 0 else (CANE[1] if column < 3 else CANE[2] if column < 5 else CANE[3])
            pixels[floor - 7 + row, left + 32 + column] = (*tone, 255)


def sampan():
    pixels = hull('pd-longboat')
    left, across = DECK[0] + ROOF[0], ROOF[1]
    top = DECK[1] + HEAD - RISE
    lane = np.zeros_like(pixels)
    hoops(lane, left, top + 6, across)
    stowed(lane, left)
    roof = mat_roof(across)
    shown = roof[..., 3] > 0
    lane[top:top + roof.shape[0], left:left + across][shown] = roof[shown]
    far_lane(lane, 0.9)
    solid = lane[..., 3] > 0
    pixels[solid] = lane[solid]

    return Image.fromarray(pixels)


def sampan_wreck():
    """Her hull broken as the longboat's is, half of the roof still on its canes and leaning in."""
    pixels = hull('pd-longboat-wreck')
    whole = np.array(sampan())
    left = DECK[0] + ROOF[0]
    for column in range(left, left + 27):
        slip = 3 + (column - left) // 4
        for row in range(DECK[1] + HEAD - 1, -1, -1):
            if whole[row, column, 3] and row + slip < pixels.shape[0] and pixels[row + slip, column, 3] == 0:
                pixels[row + slip, column] = whole[row, column]

    return Image.fromarray(pixels)


def sampans():
    return {BOATS / 'pd-sampan-canal.png': sampan(), BOATS / 'pd-sampan-canal-wreck.png': sampan_wreck()}
