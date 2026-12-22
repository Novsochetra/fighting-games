"""What the flood carries off somebody's house on the old canal: a water jar on its side, half under, its mouth to the left,
a round basket tipped to its right, that side of its plaited rim going under, its sides woven on the slant, and a bunch
of green coconuts still on its stalk. Four beats each, light from the left."""
from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT, broken

CLAY = tones('1f1310', '4a291d', '6f3f2a', '93573a', 'b98a62', 'd6c3a0')
HUSK = tones('1e2a1a', '3d5128', '617a38', '8ea24e', 'c0c67a')
STALK = tones('4a3a22', '8f7440')
CANE = tones('241c17', '46372a', '66523a', '8a7049', 'ae9362')

# the jar, its wet belly lit along the top: the digit is the clay's tone
JAR = ['.........23333332.....',
       '..44...233445443332...',
       '.4004.2334444443333321',
       '4000433333333333332221',
       '4000323333333333322221',
       '4000312333333332222211',
       '.300211222222222221111',
       '..33211111111111111110']
# a basket flat from the side, its rim aslant over the shade under it, then its slanting weave: the digit is the
# cane's tone
BASKET = ['..344443.............',
          '.34001144443.........',
          '.423301100114443.....',
          '..423342301100114443.',
          '..344233423342011001.',
          '...42344233423322110.',
          '....223322332232110..',
          '.....2212212211100...']
# four nuts on a stalk: the digit is the husk's tone, s and t the stalk
NUTS = ['..............ts......',
        '............tts.......',
        '...000...00ts0........',
        '..04330.044330.000....',
        '.0443320443322044330..',
        '.0433220433221043322000',
        '04333210332211033221433',
        '03332210322110032211332']


def laid(pixels, lines, corner, tone_of):
    x, y = corner
    for row, line in enumerate(lines):
        for column, mark in enumerate(line):
            if mark != '.' and y + row < pixels.shape[0]:
                pixels[y + row, x + column] = (*tone_of(mark), 255)


def on_water(across, lines, tone_of, frame):
    """The thing a row lower on every other beat, a wet dark row along the water, a broken ring round it
    and its own light under it."""
    dip = frame % 2
    line = len(lines)
    pixels = drawn(across + 10, line + 4)
    laid(pixels, lines[:line - dip], (5, dip), tone_of)
    under = [column for column in range(across + 10) if pixels[line - 1, column, 3]]
    pixels[line - 1, under, :3] = pixels[line - 1, under, :3] // 2
    reach = (1, 3, 4, 2)[frame]
    for column in range(min(under) - reach, max(under) + reach + 1):
        if 0 <= column < across + 10 and broken(column + frame * 3, 8):
            pixels[line, column] = (*SILT[3], 220)
        if broken(column + 5 + frame * 2, 31) and min(under) + 1 < column < max(under) - 1:
            pixels[line + 2, column] = (*tone_of('3'), 130)

    return picture_of(pixels)


def jar(frame):
    return on_water(22, JAR, lambda mark: CLAY[int(mark)], frame)


def basket(frame):
    return on_water(22, BASKET, lambda mark: CANE[int(mark)], frame)


def coconuts(frame):
    return on_water(23, NUTS, lambda mark: STALK['ts'.index(mark)] if mark in 'ts' else HUSK[int(mark)], frame)
