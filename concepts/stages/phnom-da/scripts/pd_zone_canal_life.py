"""The canal's small life drawn on the game's own pixels: ducklings that can be counted."""
from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn


# a duckling seen from the side, facing right: d dark back and crown, m its brown, c the pale breast
# and face, b the bill, e the eye
DUCKLING = ['...dd.',
            '..dmeb',
            'dddcc.',
            'mmccc.',
            '.ccc..']
DOWN = {'d': (58, 46, 30), 'm': (104, 86, 50), 'c': (212, 194, 128), 'b': (150, 112, 58), 'e': (30, 24, 20)}
RIPPLE = (200, 190, 160)


def ducklings(frame):
    """Four ducklings in a row behind their mother, apart enough to be counted, each bobbing on a
    beat of its own; a pale ripple under each."""
    pixels = drawn(40, 9)
    for index, column in enumerate((1, 11, 20, 31)):
        bob = (frame + index) % 4 == 0
        top = 2 + bob
        for row, line in enumerate(DUCKLING):
            for step, mark in enumerate(line):
                if mark in DOWN:
                    pixels[top + row, column + step] = (*DOWN[mark], 255)

        pixels[8, column:column + 5] = (*RIPPLE, 150)

    return picture_of(pixels)
