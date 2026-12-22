"""What the Cave's rock does between its floors: the natural arch over the sump, the hollow broken
into the roof over the squeeze, and the rock that closes the zone's left end."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import noise, paint, ramp
from pd_zone_cave_crack import cracked
from pd_zone_cave_masses import crowned, fringed, stones, turned
from pd_zone_cave_rock import line, wall

GLOW = ramp('#2c3346', '#3b455c', '#4d596f', '#637184', '#7d8b98', '#9caab0')

# flowstone where the floods stand: the kit's own, wet and darker
SOAKED = ramp('#2c2723', '#443b32', '#655848', '#8c7e66', '#b8ab8d', '#ddd6bd')

# the arch's canvas, in offsets of the zone and rows of the screen; its walk line is row 120
ARCH = (276, 104, 118, 82)
WALK, TREAD = 120, 168


def broken(rows, seed, by):
    return rows + noise((len(rows), 8), (7, 8), seed)[0] * by + noise((len(rows), 8), (3, 8), seed + 1)[0] * by * 0.5


def arch():
    """A pier flared at its head and foot, a crown a stone thick, and a thick haunch under the great
    column on the right; flowstone over its top and down its haunch, teeth under its crown."""
    left, top, width, height = ARCH
    x, y = np.arange(width) + left, np.arange(height) + top
    outer = broken(np.interp(y, (120, 126, 140, 160, 186), (291, 294, 293, 289, 283)), 161, 1.4)
    # its right leg swells and draws in where it stands clear of the treads
    leg = broken(np.interp(y, (120, 127, 135, 144, 152, 161, 172, 186), (381, 386, 382, 388, 384, 390, 386, 391)), 169, 1.2)
    # under it, from the pier's foot over the crown to the haunch's, as (offset, row)
    under = np.interp(x, (309, 312, 318, 326, 336, 344, 350, 355, 359), (166, 152, 142, 135, 132, 135, 142, 154, 166))
    under = broken(under, 163, 1.8)
    # the insides of its two legs, row by row: neither is plumb
    pier = broken(np.interp(y, (120, 150, 160, 169, 186), (312, 312, 309, 311, 305)), 171, 1.7)
    haunch = broken(np.interp(y, (120, 150, 158, 166, 174, 186), (355, 355, 359, 357, 362, 358)), 173, 1.7)
    across, down = np.meshgrid(x, y)
    solid = (down >= WALK) & (across >= outer[:, None]) & (across < leg[:, None])
    solid &= (down < under[None]) | (across < pier[:, None]) | (across > haunch[:, None])
    # from the treads' lowest top down the leg is one rock with them, and ends in no line of its own
    joined = solid | ((down >= 169) & (across >= 372))
    pixels = turned(stones(left, top, (width, height)), joined)
    pixels[~solid] = 0
    crown = (x > 312) & (x < 355)
    pixels = fringed(pixels, np.where(crown, under - top, np.nan), 165, 0.42)
    tops = np.where((x >= 291) & (x < 373), WALK - top, np.nan)
    pixels = crowned(crowned(pixels, tops, 167), np.where((x >= 373) & (x < 388), TREAD - top + (x < 375), np.nan), 175, SOAKED)

    return picture_of(cracked(pixels, left, top))


# how far a bracket's stones go up over the face of the ledge they carry
OVER = 6


def ledge(left, top, wide, seed, under):
    """What a ledge grows out of the wall on its right by: a bracket of rock let down in it, short teeth
    under the rest. `under` is its underside, (column, rows under the ledge's own): lumps, as the stones are.
    Its first rows go up over the ledge's face in lumps too, so no level joint shows between the two."""
    foot = broken(np.interp(np.arange(wide), *zip(*under)), seed, 1.3) + OVER
    head = np.clip(np.round(broken(np.full(wide, OVER * 0.5), seed + 4, 2.6)), 0, OVER)
    down = np.arange(26 + OVER)[:, None]
    solid = (down < foot[None]) & (down >= head[None])
    beyond = np.pad(solid, ((0, 0), (0, 9)), mode='edge')
    pixels = turned(stones(left, top - OVER, (wide + 9, 26 + OVER)), beyond, 0.9)[:, :wide]

    return picture_of(fringed(pixels, np.where(np.arange(wide) < wide - 5, foot, np.nan), seed + 2, 0.42))


HOLLOW = (640, 24, 68, 50)
MOUTH_TOP = [(642, 52), (646, 42), (653, 35), (662, 36), (670, 31), (681, 33), (690, 40), (698, 43), (704, 52)]
MOUTH_FOOT = [(642, 52), (648, 59), (656, 65), (664, 67), (672, 63), (682, 62), (692, 57), (704, 52)]


def hollow():
    """A hole broken into the rock over the squeeze: its far wall pale where the day gets in behind it,
    its lintel hung with stalactites of every length, its sill wet where the water leaves it."""
    left, top, width, height = HOLLOW
    x = np.arange(width) + left
    over = np.round(broken(line(710, MOUTH_TOP)[x], 181, 2.0)).astype(int) - top
    sill = np.round(broken(line(710, MOUTH_FOOT)[x], 183, 1.6)).astype(int) - top
    y = np.arange(height)[:, None]
    inside = (y >= over) & (y < sill)
    tones = wall((width, height), (9, 6), 185) * 0.7 + 0.6 + (x - left)[None] / width * 1.5 - np.clip(1 - (y - over) / 9, 0, 1) * 1.6
    pixels = paint(np.where(inside, np.clip(tones, 0, 5), np.nan), GLOW).astype(float)
    pixels = tapers(pixels, over, inside)
    rim = ~inside & (np.roll(inside, -1, 0) | np.roll(inside, 1, 1))
    pixels[rim] = (*ROCK[1], 255)

    return picture_of(sill_stones(pixels, sill, x))


def sill_stones(pixels, sill, x):
    """Its sill, two to four rows of worn stone, wet along the top where the water runs to the lowest
    place, and three stumps that grew under the drips."""
    thick = 2 + np.round(noise((len(x), 8), (6, 8), 187)[0] * 1.6 + 0.6).astype(int)
    gleam = noise((len(x), 8), (7, 8), 188)[0]
    for i in range(3, len(x) - 3):
        for row in range(thick[i]):
            tone = 5 - row * 1.6 if gleam[i] > -0.2 else 3.4 - row
            pixels[sill[i] + row, i] = (*ROCK[int(np.clip(tone, 1, 5))], 255)
    for middle, tall in ((14, 5), (25, 8), (45, 4)):
        for up in range(tall):
            half = 1.9 * (1 - up / tall) ** 0.6
            for i in range(int(np.floor(middle - half)), int(np.ceil(middle + half)) + 1):
                pixels[sill[middle] - up, i] = (*ROCK[5 if i < middle else 2], 255)

    return pixels


# the hollow's stalactites: (column, how long, half its width at the root)
TAPERS = [(8, 7, 1.2), (13, 13, 1.9), (19, 6, 1.0), (26, 19, 2.2), (31, 9, 1.3), (43, 12, 1.8), (48, 5, 1.0), (55, 8, 1.5)]


def tapers(pixels, over, inside):
    for middle, long, half in TAPERS:
        for step in range(-2, long):
            wide = half * (1 - max(step, 0) / long) ** 0.8 + 0.3
            for column in range(int(np.floor(middle - wide)), int(np.ceil(middle + wide)) + 1):
                row = over[middle] + step
                if abs(column + 0.5 - middle) <= wide and 0 <= row < len(pixels) and inside[max(row, over[column]), column]:
                    side = (column + 0.5 - middle) / wide
                    pixels[max(row, over[column]), column] = (*ROCK[4 if side < -0.2 else 2 if side < 0.5 else 1], 255)

    return pixels


END = (-28, 0, 46, 142)


def left_end():
    """The rock the zone's left end is closed by: it swells over the landing, falls back at a man's
    height, and comes out again as a foot the rubble lies against."""
    left, top, width, height = END
    x, y = np.arange(width) + left, np.arange(height) + top
    right = np.interp(y, (0, 14, 26, 40, 58, 78, 96, 112, 126, 142), (13, 16, 11, 13, 6, 8, 3, 5, 10, 15))
    right = broken(right, 191, 1.6)
    across, _ = np.meshgrid(x, y)
    pixels = turned(stones(left, top, (width, height)), across < right[:, None], 0.8)

    return picture_of(pixels)
