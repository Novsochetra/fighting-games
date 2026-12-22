"""The Stilt Village: decks of silver-brown boards on round posts, boarded under with old planks, the
ends of the boards broken off at every length under them."""
import numpy as np

from pd_kit_atlas import CELL, HALF, SCREEN, WALK, lay, quarter
from pd_kit_grass import shadow_under
from pd_kit_masonry import boards, cut_up
from pd_kit_matter import calmed, paint, ramp, shaded
from pd_kit_parts import nook, under_shade
from pd_kit_strewn import recoloured
from pd_kit_wood import grained, log, post
from pd_zone_village_water import fringe

TIMBER = ramp('#241e1c', '#3b322d', '#554a41', '#706457', '#8c7f6d', '#a99c86', '#c7bba1', '#e2d8bf')
TAN = ramp('#261e19', '#403128', '#5c493a', '#79634f', '#947d64', '#af987c', '#cab395', '#e4d1b2')
SHADE = (34, 30, 32)
BOARD = dict(base=2.45, joint=0.5, joint_tone=0.3, round=0.25, own=0.3, rough=0, broad=0.35, edge=0.6, faint=0.5)


def deck(width, seed, ends=''):
    """The boards end on: each its own width and wear, a gap between, a beam's shadow under them."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    left = 0
    for wide in cut_up(width, (6, 9) if width > CELL else (7, 9), random):
        own, sunk = random.normal(0, 0.45), int(random.random() < 0.1)
        face = np.array([6.8, 5.6, 4.9, 4.6, 3.6, 2.2])[:, None] + own + random.normal(0, 0.3, (6, wide - 1))
        out[WALK + sunk:WALK + 6, left:left + wide - 1] = face[:6 - sunk]
        out[WALK + sunk:WALK + 6, left] += 0.7
        out[WALK:WALK + 6, left + wide - 1] = 0.3
        # a split now and then, each its own length and place, so no board carries the same mark
        if random.random() < 0.3:
            check, deep = left + int(random.integers(1, wide - 2)), int(random.integers(1, 4))
            start = WALK + int(random.integers(1, 3))
            out[start:start + deep, check] -= 1.3
        left += wide
    if 'r' in ends:
        out[WALK:WALK + 6, -1] = np.array([np.nan, 1, 1, 0.6, 0.4, 0.4])
    if 'l' in ends:
        out[WALK, 0] = np.nan
    out[WALK + 6] = 0.4

    return out


def top(width, seed, ends=''):
    return shadow_under(paint(deck(width, seed, ends), TIMBER), SHADE, (150, 100, 50))


def beams(width, seed):
    """The beam the boards hang from, and the shade over it."""
    tones = np.full((CELL, width), np.nan)
    tones[9:16] = log(width, 7, seed, base=3.6)

    return lay(under_shade(SHADE, width), paint(tones, TIMBER))


def side(which):
    """The post at a deck's end, half a cell wide: a pillar one cell wide is a left and a right one
    side by side, two stilts bound together. What binds them is laid on in the zone, a tie of its own
    for each post (`pd_zone_village_posts.py`): one in the kit showed six times a screen."""
    face = np.full((CELL * 2, CELL), np.nan)
    half = slice(0, HALF) if which == 'l' else slice(HALF, CELL)
    face[:, half] = post(CELL * 2, HALF, 12 if which == 'l' else 13, base=4.5 if which == 'l' else 3.3)
    near = np.arange(CELL) if which == 'l' else CELL - 1 - np.arange(CELL)
    under = np.zeros((CELL * 2, CELL, 4), np.uint8)
    under[..., :3] = SHADE
    under[..., 3] = np.select([near < 8, near < 10, near < 12], [0, 120, 60], 0)[None]

    return lay(under, paint(face, TIMBER))


def stilts(deck_end):
    """A pillar's two ends: the log under its deck, and its foot."""
    bare = lay(side('l')[:CELL], side('r')[:CELL])


    return dict(post=bare, head=lay(bare, deck_end[WALK:]), stump=lay(bare, beams(CELL, 24)))


def parts_of(tops):
    sides = dict(l=side('l'), r=side('r'))
    corners = {at: sides[at[-1]][:CELL] for at in ('l', 'r', 'bl', 'br')}
    inside = {at: quarter(nook(at, SHADE), at) for at in ('TL', 'TR', 'BL', 'BR')}
    treads = {}
    for key, cell in tops.items():
        treads[key] = np.concatenate([lay(beams(cell.shape[1], 30)[HALF:], cell[WALK:WALK + HALF]), np.zeros((HALF, cell.shape[1], 4), np.uint8)])

    return dict(
        tops=tops, sides=sides, corners=corners, feet=dict(run=beams(64, 21), left=beams(CELL, 22), right=beams(CELL, 23)),
        inner=inside, treads=treads, round=dict(top=(0,), foot=(1,)), **stilts(tops['one']),
    )


def kit():
    field = boards((SCREEN, 128), (6, 11), (38, 90), 44)
    tones = calmed(grained(shaded(field, BOARD), field, 9))
    fill = recoloured(paint(tones, TIMBER), field, TAN, tones, 0.28, 6)
    tops = dict(run=top(64, 111), left=top(CELL, 112, 'l'), right=top(CELL, 113, 'r'), one=top(CELL, 114, 'lr'))

    return dict(parts_of(tops), fill=fill, fringe=fringe())
