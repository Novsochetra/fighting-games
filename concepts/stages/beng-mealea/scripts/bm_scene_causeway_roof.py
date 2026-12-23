"""The gate house's roof, laid again as the Khmer built one: a corbelled vault from the side, steep over its eave and
rounding over to its ridge, a lower half vault against each end of it, and a row of stone leaves along every eave. The
painting's own crest and what grows up there stay. All rows and columns are those of the house's picture."""
import numpy as np
from PIL import Image

from bm_scene_causeway_block import Sheet, lay, lengths, outlined, stone
from bm_scene_causeway_green import moss, mossed, tuft

WIDE, TALL = 188, 102
# the great vault's two sides, its ridge's row and that of its eave; each course: its row, how tall, how light
LEFT, RIGHT, RIDGE, EAVE = 30, 158, 20, 46
COURSES = ((20, 4, 5.3), (23, 5, 4.9), (27, 6, 4.3), (32, 6, 3.7), (37, 7, 3.2))
# the half vaults: how far they reach, the row one stands on there, their courses
REACH, SHOULDER, LOW = 28, 35, ((35, 4, 5.0), (38, 5, 4.2), (42, 5, 3.4))
# the stones that step in under them to the wall: row, how tall, how far in from their tip
UNDER = ((47, 4, 3), (50, 4, 8), (53, 5, 13))
LEAF = ('..l..', '.lod.', 'lolod', 'lolod', '.lod.')
TONES = dict(l=6, o=4.2, d=2.2)
# leaves that have dropped off, by their first column
LOST = (49, 55, 97, 121, 139)
# where the painting's green and its little tree stand on the ridge, from and to; and how far down they go
KEPT, KEPT_FOOT = ((50, 73), (112, 142)), 34


def rounded(row, top, foot, deep):
    """How far in from its widest a vault's side is at this row: nothing at its foot, `deep` at its ridge."""
    far = 1 - np.clip((row - top) / (foot - top), 0, 1)

    return round(deep * (1 - np.sqrt(1 - far * far)))


def course(sheet, span, row, look):
    """Stones of all lengths, none over the joint of the one below it."""
    (left, right), (tall, tone) = span, look
    at = left
    for i, wide in enumerate(lengths(right - left, (7, 17), sheet.random)):
        ink = 'odd_stone' if sheet.random.random() < 0.2 else 'stone'
        stone(sheet, (at, row, wide, tall), tone + sheet.random.choice((-0.5, 0, 0, 0.4)), ink, chips=1, lit=0.8)
        at += wide


def leaves(sheet, left, right, row, shade=0):
    """The eave's own row of leaves in stone, a few of them gone."""
    for at in range(left, right - 4, 6):
        if at in LOST:
            continue

        for down, line in enumerate(LEAF):
            for across, letter in enumerate(line):
                if letter != '.':
                    sheet.put(row + down, at + across, TONES[letter] - shade, 'stone')


def cut_round(sheet, side, rows, deep):
    """Takes off what lies outside the vault's curve; `side` is (its widest column, 1 for a left end or -1)."""
    (edge, hand), (top, foot) = side, rows
    for row in range(top, foot + 1):
        inner = edge + hand * rounded(row, top, foot, deep)
        outside = slice(0, inner) if hand > 0 else slice(inner + 1, WIDE)
        sheet.tone[row, outside] = np.nan


def half_vault(sheet, hand):
    """The lower roof at one end (`hand` 1 on the left), the right one in the great one's shade."""
    tip = 2 if hand > 0 else WIDE - 3
    left, right = (tip, tip + REACH) if hand > 0 else (tip - REACH + 1, tip + 1)
    dim = 0 if hand > 0 else 0.7
    for row, tall, inward in UNDER:
        start, end = (left + inward, left + 22) if hand > 0 else (right - 22, right - inward)
        stone(sheet, (start, row, end - start, tall), 1.9 - dim * 0.5, chips=1, lit=0.5)

    for row, tall, tone in LOW:
        course(sheet, (left, right), row, (tall, tone - dim))

    lay(sheet, np.full((1, REACH), 6.2 - dim), (left, SHOULDER), 'stone')
    leaves(sheet, left + 1, right, EAVE - 3, dim)
    # it leans on the great vault, whose foot throws a little shade on it
    lay(sheet, np.full((EAVE - SHOULDER, 2), 1.4), (right - 2 if hand > 0 else left, SHOULDER + 1), 'stone')
    cut_round(sheet, (tip, hand), (SHOULDER, EAVE - 2), 6)


def great_vault(sheet):
    vault = Sheet(WIDE, TALL, 64)
    for row, tall, tone in COURSES:
        course(vault, (LEFT, RIGHT), row, (tall, tone))

    lay(vault, np.full((1, RIGHT - LEFT), 6.3), (LEFT, RIDGE), 'stone')
    slipped(vault)
    # the dark over the wall, in which the leaves stand
    lay(vault, np.full((3, RIGHT - LEFT), 0.9), (LEFT, EAVE - 3), 'stone')
    leaves(vault, LEFT + 1, RIGHT, EAVE - 6)
    cut_round(vault, (LEFT, 1), (RIDGE, SHOULDER + 2), 6)
    cut_round(vault, (RIGHT - 1, -1), (RIDGE, SHOULDER + 2), 6)
    seen = vault.solid
    sheet.tone[seen], sheet.ink[seen] = vault.tone[seen], vault.ink[seen]


def slipped(sheet):
    """Two stones have slid a hand down their course: the dark they left, and the stones as they lie now."""
    for left, row, wide, tone in ((84, 28, 13, 4.7), (139, 33, 11, 3.6)):
        lay(sheet, np.full((6, wide), 0.6), (left, row), 'stone')
        stone(sheet, (left + 1, row + 3, wide, 6), tone, chips=2)


def green(sheet):
    mossed(sheet, (30, 24, 158, 44), 0.95)
    for left, right, row, deep in ((31, 43, 24, 4), (56, 66, 24, 7), (84, 95, 28, 3), (118, 137, 24, 5), (150, 160, 35, 6), (8, 17, 35, 5)):
        moss(sheet, left, right, row, deep)

    tuft(sheet, 90, 30, 6, 5, 4)
    tuft(sheet, 144, 35, 5, 4, 3)


def kept(pixels):
    """The green and the little tree's trunk of the painting."""
    red, grass, blue = (pixels[..., i].astype(int) for i in range(3))
    on = (grass > np.maximum(red, blue) + 6) | ((red > blue + 14) & (red < 150))
    out = np.zeros(on.shape, bool)
    for left, right in KEPT:
        out[RIDGE:KEPT_FOOT, left:right] = on[RIDGE:KEPT_FOOT, left:right]

    return out & (pixels[..., 3] > 0)


def roofed(house):
    """The house under its new roof."""
    pixels = np.asarray(house).copy()
    sheet = Sheet(WIDE, TALL, 66)
    half_vault(sheet, 1)
    half_vault(sheet, -1)
    great_vault(sheet)
    green(sheet)
    roof = np.asarray(outlined(sheet.painted())).copy()

    stays = kept(pixels)
    before = pixels.copy()
    pixels[RIDGE:EAVE] = 0
    pixels[:EAVE + 12, :21] = pixels[:EAVE + 12, WIDE - 20:] = 0

    # its outline never runs over the crest that stands on it
    roof[:RIDGE][before[:RIDGE, :, 3] > 0] = 0
    over = roof[..., 3] > 0
    pixels[over] = roof[over]
    pixels[:RIDGE][before[:RIDGE, :, 3] > 0] = before[:RIDGE][before[:RIDGE, :, 3] > 0]
    pixels[stays] = before[stays]

    return Image.fromarray(pixels)
