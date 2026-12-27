"""The stones, posts and leaves of `moat-landing-parts-own` and `moat-landing-own`, two pictures of ChatGPT that are saved at one pixel
to a pixel. A stone comes out along its own joints, in the tones of its kind on the approved walls."""
from functools import cache

import numpy as np
from PIL import Image

from pk_hall_painted_boxes import in_kind
from pk_hall_painted_roof_stones import JOINT, retoned
from pk_moat_painted_keep import MOAT
from pk_moat_painted_tones import KEYED, water_at
from pk_wall_painted_cut import PAINTINGS, flip, lay_on, solid
from pk_wall_painted_fitted import fitted

PARTS, LANDING = 'moat-landing-parts-own', 'moat-landing-own'
# the near water of the scene (`moat/water-near`): the screen's row of its first
NEAR_WATER = 172
# the sun along what the feet stand on; a block has a half tone less light and shows no edge as light as that
SUN, SHADE, LIT = 10, 1, 7


# where nothing stands in the scene's water, and how strong what stands in it shows there
OPEN, STRONG = slice(104, 113), 0.9


@cache
def own(name):
    return np.array(Image.open(PAINTINGS / f'{name}.png').convert('RGB')).astype(float)


def cut(name, box):
    """A part of either, without the magenta. Its rim is still tinted: only its light is good there."""
    left, top, past, below = box
    art = own(name)[top:below, left:past]
    key = np.minimum(art[..., 0], art[..., 2]) - art[..., 1]

    return np.dstack([art, (key < KEYED) * 255.0]) * (key < KEYED)[..., None]


def block(box, kind, wider=0, higher=0, turned=False, dimmer=SHADE, name=PARTS):
    piece = fitted(in_kind(cut(name, box), kind, dimmer, LIT), wider, higher)

    return flip(piece) if turned else piece


def slab(box, kind, wider=0, higher=1, turned=False, name=PARTS):
    """What is walked on, with the light on its edge: that of the sheet has less of it than that of the scene."""
    piece = fitted(in_kind(cut(name, box), kind, 0, SUN), wider, higher)
    if name == PARTS:
        edge = solid(piece)
        edge[1:] = False
        piece = retoned(piece, edge, lambda tone: min(tone + 1.5, 5) if tone > 2 else tone)

    return flip(piece) if turned else piece


def filled(on, left, past, top):
    """The dark between the stones."""
    on[top:, left:past] = (*JOINT[0], 255)


def ringed(on, piece, left, row):
    """A stone on others: its joint is round it."""
    ring = np.pad(solid(piece), 1)
    grown = ring.copy()
    for step in (-1, 1):
        grown |= np.roll(ring, step, 0) | np.roll(ring, step, 1)
    dark = np.zeros((*ring.shape, 4))
    dark[grown] = (*JOINT[0], 255)
    lay_on(on, dark, left - 1, row - 1)

    return lay_on(on, piece, left, row)


def glass(first, past, rows, screen, wider=0):
    """What the water of the scene shows between two columns, on the tones of our own water from that row of the screen on."""
    art = own(LANDING)[list(rows)]
    off = art[:, first:past] - np.median(art[:, OPEN], 1)[:, None]
    tones = np.clip(water_at(screen + np.arange(len(rows)))[:, None] + off * STRONG, 0, 255)
    tones[..., 2] = np.minimum(tones[..., 2], tones[..., 1])

    return fitted(np.dstack([tones, np.full(tones.shape[:2], 255.0)]), wider)


def still_near(first, count):
    """The near water between its strokes on so many rows of the screen, as the game has it."""
    water = np.array(Image.open(MOAT / 'water-near.png').convert('RGBA')).astype(float)

    return np.median(water[first - NEAR_WATER:first - NEAR_WATER + count], 1)


def ragged(first, reaches):
    """That water from a line to the right, on each row as far as `reaches` says, as ripples end: over where a likeness ends, or the
    sun's strokes, no line stands upright in it."""
    on = np.zeros((len(reaches), max(reaches), 4))
    still = still_near(first, len(reaches))
    for row, reach in enumerate(reaches):
        on[row, :reach] = still[row]

    return on
