"""The set pieces of the Naga Causeway out of the second paintings: the ruined gate house, and the naga rail, its
hoods and its lotus posts."""
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, shrunk, snapped, without_specks
from bm_inks import inks
from bm_save import BACKDROPS, home_of
from bm_scene_causeway_hall import LINTEL, furnished
from bm_scene_causeway_house import mended
from bm_scene_causeway_roof import roofed

CHATGPT = Path(__file__).resolve().parents[1] / 'chatgpt'
GATE_WIDE = 188
RAIL = 0.7
# the stones of the roof's slope one can stand on, at both its ends: from and to that end of the picture,
# and how high over the gate's floor
SLOPE = (2, 30, 67)
STONES = inks('stone', 'odd_stone', 'moss', 'leaf', 'root', zone='moat')


def painted(name):
    return [picture for _, picture in pieces(snapped(str(CHATGPT / f'{name}.png')), share=0.004)]


def folded(picture):
    return onto(onto(picture, palette_of([picture], 30)), STONES)


@cache
def bare_house():
    """The house with the sky in its openings."""
    house, *_ = sorted(painted('gate-house'), key=lambda one: -one.width)

    return roofed(mended(without_specks(shrunk(folded(house), width=GATE_WIDE), 3)))


def gate_house():
    return furnished(bare_house())


def pillars():
    """Where the house's own stones are, from the beam of its roof down."""
    return np.asarray(bare_house())[LINTEL:, :, 3] > 0


def rail_pieces():
    """Whole rail, its two broken ends, the hood and the lotus post, left to right as painted."""
    return [folded(one) for one in painted('naga-rail')]


def sized(picture, scale=RAIL):
    return without_specks(shrunk(picture, width=round(picture.width * scale)), 3)


def slope(side):
    """The strip of the gate's own roof a deck on its eave lies on, the walk on its second row."""
    house = gate_house()
    left, right, rise = SLOPE
    left, right = (left, right) if side == 'left' else (house.width - right, house.width - left)
    top = house.height - rise - 1

    return house.crop((left, top, right, top + 12))


def drum():
    """One of its drums, a step up on the other side."""
    return folded(Image.open(home_of(BACKDROPS / 'dress/moat-drums.png')).convert('RGBA').crop((0, 0, 24, 28)))
