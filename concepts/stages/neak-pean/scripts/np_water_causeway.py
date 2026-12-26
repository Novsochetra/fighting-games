"""The falls of the causeway's old weir, out of rework/w-falls-b: a few uneven threads over the worn sill of
each of its two mouths, wet stone between them, and one out of its side spout.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_causeway.py
"""
from np_art import save
from np_water_falls import CAUSEWAY, fall

FALLS = {
    **fall('dress/cw-fall-left', CAUSEWAY, 20, [('thin-b', 0, 0), ('single-a', 11, 30), ('thin-a', 14, 44)],
           [('narrow', 0, 1), ('small', 13, 0)], [(5, 'burst'), (16, 'crown')]),
    **fall('dress/cw-fall-right', CAUSEWAY, 20, [('middle-b', 0, 10), ('single-b', 16, 40)],
           [('round', 0, 0), ('drop', 16, 1)], [(8, 'burst')]),
    **fall('dress/cw-fall-spout', CAUSEWAY, 4, [('single-a', 0, 20)], [], [(2, 'crown')]),
}


def keep():
    for name, picture in FALLS.items():
        save(picture, f'{name}.png')


if __name__ == '__main__':
    keep()
