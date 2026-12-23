"""The water of the Rubble Field's floor: the culvert through the landing's quay, the moat's daylight at its far end, and
the pool under the court with the day at its far edge, what hangs over it broken up in it, a lotus leaf and a fish."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_inks import WATERS
from bm_kit_matter import ramp
from bm_scene_field_bed import CLEAR
from bm_scene_field_block import STONES, block, put
from bm_scene_field_body import body
from bm_scene_field_heaps import shown
from bm_scene_field_moss import tongues
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF, picture

WATER = np.asarray(WATERS['water_moat'])
DAY = ramp('#7da97e', '#afc790', '#dbe3ab', '#f3f0c4')
CULVERT, FLOOR = (42, 40), 22


def culvert():
    """Its upper left corner stands at (-137, 171) in the zone; the vault's mouth is 32 wide."""
    width, tall = CULVERT
    y, x = np.mgrid[0:tall, 0:width]
    course = y // 7
    joint = (y % 7 == 0) | ((x + 5 * (course % 2)) % 12 == 0)
    away = np.maximum(np.abs(x - 19) / 17, np.abs(y - 16) / 13)
    stones = np.where(joint, 0.02, np.clip(0.4 - away * 0.32, 0.08, 0.36))

    # the far mouth is corbelled as the near one is: each course of it further in
    half = np.select([y < 8, y < 10, y < 12, y < 15], [-1, 2, 3, 4], 5)
    far = np.abs(x - 19) <= half
    stones[~far & (np.abs(x - 19) <= half + 1)] = 0.02
    # the day that comes in lies along the wall to its right and on the course over the water
    stones[(x - 19 > half + 1) & (x - 19 <= half + 3) & (y > 9) & ~joint] = 0.62
    stones[(y == FLOOR - 2) & ~far & (away < 0.8)] = 0.5
    out = np.asarray(shown(stones, HEAP_STONE)).copy()

    # the far bank and the reeds before the moat's light
    far &= y < FLOOR
    out[far, :3] = DAY[np.clip((y - 7) // 4, 0, 3)][far]
    bank = far & (y > 17 + (np.abs(x - 17) > 2) - (x == 23))
    out[bank, :3] = HEAP_STONE[4]
    for stem, top in ((16, 13), (21, 11), (22, 15)):
        out[far & (x == stem) & (y >= top), :3] = HEAP_STONE[4]

    out[far & (y == FLOOR - 1), :3] = WATER[3]
    deep = y >= FLOOR
    out[deep, :3] = WATER[np.select([y < FLOOR + 3, y < FLOOR + 10], [2, 1], 0)][deep]
    out[y == FLOOR, :3] = WATER[3]
    for row in range(FLOOR + 1, FLOOR + 13):
        # the arch again in the water, wider and more broken the nearer it lies
        half = 5 - (row % 3) + (row - FLOOR) // 5
        shift = round(1.4 * np.sin(row * 1.7))
        if row % 4 != 3:
            out[row, 19 + shift - half:19 + shift + half, :3] = DAY[1] if row < FLOOR + 6 else WATER[3]

    for row, left, long in ((FLOOR + 3, 6, 6), (FLOOR + 5, 27, 8), (FLOOR + 8, 8, 5), (FLOOR + 9, 24, 5), (FLOOR + 13, 19, 6)):
        out[row, left:left + long, :3] = WATER[4]

    whole = Image.fromarray(out)
    whole.alpha_composite(shown(mouth(), STONES))
    moss = np.full(CULVERT[::-1], np.nan)
    whole.alpha_composite(shown(tongues(moss, [(3, 5, 9, 13), (24, 6, 8, 10), (33, 4, 6, 17)], 5), NEAR_LEAF))

    return onto(whole, palette_of([whole], 32))


def mouth():
    """The stones round it, no two as wide as each other, their ends uneven against the dark."""
    light = np.full(CULVERT[::-1], np.nan)
    for i, (left, top, wide, high) in enumerate((
        (-5, 9, 10, 11), (-4, 19, 10, 9), (-6, 27, 10, 14), (36, 10, 12, 12), (38, 21, 12, 8), (35, 28, 12, 13),
        (-3, -3, 17, 11), (13, -4, 15, 12), (27, -3, 17, 13),
        # the sill it runs over, the middle stone of it gone
        (-3, 34, 16, 10), (9, 37, 9, 8), (26, 35, 18, 9),
    )):
        put(light, block(wide, high, 60 + i, -0.4), left, top)

    return light


# the pool: its columns in the zone, the row its water stands at, what the drain's picture has there
POOL, ROW, FOOT, BEATS = (480, 536), 203, 216, 6
PILLARS, TUFTS = (478, 504, 530), ((490, 5), (504, 9), (526, 9))
GLINTS = ((2, 6, 9, 5, 0), (4, 30, 12, 6, 2), (6, 14, 7, 5, 4), (7, 42, 9, 6, 1), (9, 3, 8, 4, 3), (10, 31, 10, 5, 5))


def pool(beat):
    width, tall = POOL[1] - POOL[0], FOOT - ROW
    turn = beat * 2 * np.pi / BEATS
    y, x = np.mgrid[0:tall, 0:width]
    wave = np.sin(x / 5 + turn) + np.sin(x / 11 - turn)
    tone = np.select([y == 0, y + wave * 0.5 < 2.5, y + wave < 6, y + wave < 10], [5, 4, 3, 2], 1)
    out = WATER[tone]
    leaf = np.round(NEAR_LEAF * 0.72 + WATER[2] * 0.28)
    for row in range(1, tall):
        shift = round((0.6 + row * 0.16) * np.sin(row * 1.3 + turn))
        # the pillars' dark, and the moss over the water, broken up by it
        for left in PILLARS:
            column = left - POOL[0] + shift
            out[row, max(0, column):max(0, min(width, column + 7))] = WATER[max(0, tone[row, 0] - 2)]

        for left, wide in TUFTS:
            column = left - POOL[0] + shift + row % 2
            if row < 8 and (row + left) % 3:
                out[row, max(0, column):max(0, min(width, column + wide - row // 2))] = leaf[4 - row // 3]

    for row, start, reach, long, phase in GLINTS:
        now = (beat + phase) % BEATS
        column = start + round(reach * now / BEATS)
        out[row, column:column + max(1, long - abs(now - 3))] = WATER[7 if row > 5 else 6]

    pad(out, 26, 7 + (beat in (2, 3)), leaf)
    court = body('court')
    left, top = POOL[0] - court.at[0], ROW - court.at[1]

    return picture(out, court.mat[top:top + tall, left:left + width] == CLEAR)


def pad(out, x, y, leaf):
    """A lotus leaf that rides on it, its lit rim, a notch, and its shadow."""
    out[y + 2, x + 1:x + 12] = WATER[0]
    out[y + 1, x:x + 12] = leaf[3]
    out[y, x + 1:x + 11] = leaf[5]
    out[y - 1, x + 3:x + 9] = leaf[6]
    out[y - 1:y + 1, x + 6] = leaf[2]


def fish(bend):
    """A slow dark back under the water, its tail to one side and the other."""
    out = np.zeros((4, 9, 4), np.uint8)
    out[1, 2:8] = out[2, 3:7] = (*WATER[0], 255)
    out[(0, 3)[bend], 0:2] = out[1 + bend, 1:3] = (*WATER[0], 255)

    return Image.fromarray(out)


CULVERTS = {'field-culvert': culvert}
WATERWORK = {
    **{f'field-pool-{beat}': lambda beat=beat: pool(beat) for beat in range(BEATS)},
    **{f'field-fish-{bend}': lambda bend=bend: fish(bend) for bend in range(2)},
}
