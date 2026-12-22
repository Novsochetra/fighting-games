"""The jar of water somebody keeps for whoever comes by, in the hollow under the Ravine's road out (`dress/ra-water-jar.png`):
wide clay with a cord of the potter's round its shoulder, a lid of planks on it and a coconut dipper on the lid.
"""
import numpy as np

from sp_basket import FOOT as LAST_ROW, INK, TALL, WIDE, outlined, put
from sp_dress_kit import grounded, trimmed
from sp_edge import eased
from sp_jars import CLAY, WOOD, ring, vessel
from sp_layers_west_kit import image

FOOT, MIDDLE = LAST_ROW + 1, 23
BODY = [7, 7, 8.4, 10.6, 12, 12.9, 13.5, 13.9, 14, 14, 13.9, 13.6, 13.2, 12.7, 12, 11.2, 10.3, 9.4, 8.6, 8]
SHELL = [(74, 56, 48), (112, 80, 58), (158, 118, 80)]


def lid(values, top):
    for x in range(MIDDLE - 9, MIDDLE + 10):
        put(values, x, top - 2, WOOD[5 if x < MIDDLE + 2 else 4])
        put(values, x, top - 1, WOOD[1 if x in (MIDDLE - 3, MIDDLE + 4) else 3 if x < MIDDLE + 4 else 2])


def dipper(values, top):
    """half a coconut, its mouth down, its handle out past the lid's edge"""
    for row, (left, right) in enumerate([(3, 7), (2, 8), (1, 9), (1, 9)]):
        for x in range(left, right + 1):
            put(values, MIDDLE - 9 + x, top - 6 + row, SHELL[2 if x < 5 and row < 2 else 0 if x > 7 else 1])

    for step in range(12):
        put(values, MIDDLE + 1 + step, top - 4 - step // 5, WOOD[4 if step < 9 else 5])


def cord(values, top):
    for i, x in enumerate(range(MIDDLE - 13, MIDDLE + 14)):
        if values[top + 6, x, 3]:
            put(values, x, top + 6, CLAY[max(0, (4 if x < MIDDLE else 2) - i % 3)])


def water_jar():
    values = np.zeros((TALL, WIDE, 4))
    top = FOOT - len(BODY)
    vessel(values, BODY, CLAY, MIDDLE)
    ring(values, top, 8, CLAY, MIDDLE)
    cord(values, top)
    lid(values, top)
    dipper(values, top)
    outlined(values)

    return trimmed(image(eased(values, INK)))


def build():
    return {'ra-water-jar': grounded(water_jar(), 'ra', 'ra-water-jar', thick=0.5)}
