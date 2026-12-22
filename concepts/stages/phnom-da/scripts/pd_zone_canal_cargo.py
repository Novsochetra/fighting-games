"""The rice sacks on the old canal's ferry, a step up to her canopy. Light from the left."""
from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_roofs import CORD
from pd_zone_canal_things import drawn

BURLAP = tones('33241c', '5e4430', '8a6a46', 'b18e60', 'd3b482', 'ead3a4')
SACK = ['..344444443..',
        '.34555554443.',
        '3444444444332',
        '2333344333321',
        '2233333333221',
        '.12222222211.',
        '..000000000..']


def cargo():
    """Rice sacks in two courses under a mat, 18 over the planks and 30 across."""
    pixels = drawn(30, 18)
    pixels[4:17, 3:27] = (*BURLAP[0], 255)
    for corner in ((1, 11), (15, 11), (2, 3), (14, 3)):
        for row, line in enumerate(SACK):
            for column, mark in enumerate(line):
                if mark != '.':
                    pixels[corner[1] + row, corner[0] + column] = (*BURLAP[int(mark)], 255)

    for column in range(1, 29):
        pixels[0, column] = (*BURLAP[5 if column % 5 else 3], 255)
        pixels[1, column] = (*BURLAP[3 if column % 5 else 2], 255)
        pixels[2, column] = (*BURLAP[0], 255)
        if column % 6 == 1:
            pixels[2:5, column] = (*CORD[1], 255)

    return picture_of(pixels)
