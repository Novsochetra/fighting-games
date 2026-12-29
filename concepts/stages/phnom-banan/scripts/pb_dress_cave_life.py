"""What lives in the caves: bats that hang and wake, frogs that swell their throats, a gecko curling
its tail, blind cream fish and crickets, as pb_life_*.py draw them; and the painted roost. None of
them is ever hit or harmed.
"""
import numpy as np
from PIL import Image

import pb_life_bats as drawn_bats
import pb_life_cave as cave
import pb_life_water as water
from pb_dress_cave_tools import cut, despeckled, moving

# the inks of the bats pb_dress_cave_covers.py draws by itself
BAT = {'d': (20, 24, 32), 'w': (58, 52, 62), 'l': (150, 122, 108), 'm': (112, 80, 62),
       'n': (164, 118, 84), 'e': (255, 206, 100), 'r': (96, 116, 120)}

def bats():
    return {name: moving(frames, 22) for name, frames in drawn_bats.colonies().items()}


def roost():
    """The painted roost in lengths, thinned at both ends, stirring a row at a time."""
    band = cut('deep-roost', 0, 240).crop((0, 7, 240, 35))
    out = {}
    for name, left, width in (('dp-roost-48', 10, 48), ('dp-roost-64', 62, 64), ('dp-roost-96', 132, 96)):
        piece = tapered(band.crop((left, 0, left + width, band.height)))
        out[name] = moving([stirred(piece, beat) for beat in range(4)], 26)

    return out


def tapered(piece):
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    for x in range(width):
        edge = min(x, width - 1 - x)
        keep = min(height, 6 + edge * 2 + (x * 5) % 4)
        values[keep:, x] = 0

    return despeckled(Image.fromarray(values), 6)


def stirred(piece, beat):
    """A few columns of sleepers hang one row lower for a beat."""
    values = np.asarray(piece).copy()
    out = np.zeros((values.shape[0] + 1, values.shape[1], 4), np.uint8)
    out[:-1] = values
    for left in range(4 + beat * 9, values.shape[1] - 8, 36):
        span = slice(left, left + 7)
        out[13:, span] = 0
        out[13:, span] = values[12:, span]

    return Image.fromarray(out)


def fish():
    return {'cv-fish': moving(cave.blind_fish(), 9)}


def creatures():
    _, frogs = water.frogs()

    return {
        'cv-frog': moving(frogs, 18, sink=1),
        'cv-gecko': moving(cave.clinging(), 20),
        'cv-cricket': moving(cave.crickets(), 14, sink=1),
    }


def bat_tells():
    """The knot of bats on a cover and the scatter it goes off in."""
    return {
        'bat-cluster': moving(drawn_bats.cluster(), 40),
        'bat-burst': moving(drawn_bats.scatter(), 4),
    }




def life_pieces():
    out = {}
    for maker in (bats, roost, fish, creatures):
        out |= maker()

    return out
