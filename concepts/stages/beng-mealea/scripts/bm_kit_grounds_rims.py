"""All the atlas still paints of a kit whose wall and fringe are painted for its road: the two rows of light
along a walk line, the four columns at an open side that the game keeps the wall out of, and what stands a
pixel or two over a walk line. These come round every four blocks, so nothing in them has a name; what has one
is in the wall, where it comes once.

A side is given as (first row of 32, how many, how far it stands back), top to bottom.
"""
import numpy as np

from bm_kit_atlas import CELL, HALF, WALK
from bm_kit_matter import noise, paint

ROWS, RUN, OPEN = 32, 64, 4
WIDE = dict(run=(RUN, ''), left=(CELL, 'l'), right=(CELL, 'r'), one=(CELL, 'lr'))


def columns_of(hand):
    return np.arange(OPEN) if hand == 'l' else CELL - 1 - np.arange(OPEN)


def side(hand, stones, tones, seed):
    """An open edge, its outermost column first in `tones`: a broken line of light or of shade a pixel or two
    wide, no more, so it is the edge of whatever stone of the wall ends there and never a strip of its own. The
    top over it juts out as far as it stands back."""
    out = np.full((ROWS, CELL), np.nan)
    columns = columns_of(hand)
    grain = noise((ROWS, ROWS), (3, 5), seed)[:, :OPEN] * 0.7
    for first, tall, back in stones:
        rows = np.arange(first, first + tall)
        out[np.ix_(rows, columns[back:])] = np.array(tones)[back:] + grain[rows][:, back:]

    return out


def light(width, ends, look, seed):
    """32 rows: the 16 over a walk line, then its first block, of which only two rows are painted. `look` has
    the tones of both rows, how rough they are and the blades that stand on them."""
    random = np.random.default_rng(seed)
    out = np.full((WALK + CELL, width), np.nan)
    wave = noise((RUN, 16), look.get('grain', (5, 5)), look['seed'])[:2, :width] * look['rough']
    out[WALK:WALK + 2] = np.array(look['rows'])[:, None] + wave
    for x, tall in look.get('stands', ()) if width > CELL else ():
        for i in range(tall):
            out[WALK - 1 - i, x] = look['rows'][0] - 0.9 + i * 0.5 + random.uniform(-0.4, 0.4)

    if 'l' in ends:
        out[WALK, 0] = np.nan

    if 'r' in ends:
        out[WALK, -1], out[WALK + 1, -1] = np.nan, look['rows'][1] - 1.5

    return out


def banded(top, band):
    """What lies along under every top at the same depth, rows from the eighth on, in the columns where the game
    may keep the wall out: a post under a floor only half a block thick has no side of its own there. The wall
    paints the same rows between them."""
    columns = [x for x in range(top.shape[1]) if x % CELL < OPEN or x % CELL >= CELL - OPEN]
    for down, tone in enumerate(band):
        top[WALK + HALF + down, columns] = tone

    return top


def capped(tops, sides, thick):
    """A corner's top goes on down the side as deep as the slab or the turf that ends there is `thick`."""
    for key, (_, ends) in WIDE.items():
        for hand in ends:
            columns = columns_of(hand)
            tops[key][WALK + 2:WALK + thick, columns] = sides[hand]['cap'][:thick - 2]

    return tops


def ledges(tops):
    """Treads half a block thick: the light, and the ends; the rest is the wall's and the fringe's."""
    out = {}
    for key, top in tops.items():
        out[key] = np.zeros((CELL, top.shape[1], 4), np.uint8)
        out[key][:HALF] = top[WALK:WALK + HALF]

    return out


def cap_of(hand, tones, thick, ramp):
    """The end of the top slab, `thick` rows of it, a pixel worn off its foot."""
    rows = np.repeat(np.array(tones, float)[None], thick - 2, 0)
    rows[-1] -= 1.3
    rows[-1, 0] = np.nan

    return paint(rows, ramp)


def rims(look):
    """The parts `bm_kit_atlas.atlas` lays out. `look`: `top` (see `light`), `green` the ramp of the walk line's
    light, `stone` that of the sides, `stones` and `tones` of both sides, `cap` (tones, ramp) of a top's end."""
    clear = np.zeros((CELL, CELL, 4), np.uint8)
    sides = {
        hand: paint(side(hand, look['stones'], look['tones'][hand], 70 + i), look['stone']) for i, hand in enumerate('lr')
    }
    thick = look['thick']
    ends = {hand: dict(cap=cap_of(hand, look['cap'][hand], thick, look['cap_ramp'])) for hand in 'lr'}
    tops = {key: paint(banded(light(*size, look['top'], 80), look.get('band', ())), look['top_ramp']) for key, size in WIDE.items()}
    tops = capped(tops, ends, thick)
    # the game lays the right side of a pillar one cell further on than its left one
    turned = np.roll(sides['r'], CELL, 0)

    return dict(
        tops=tops, treads=ledges(tops), feet={key: np.zeros((CELL, wide, 4), np.uint8) for key, (wide, _) in WIDE.items()},
        round=dict(top=(), foot=()), sides=dict(l=sides['l'], r=turned),
        corners=dict(l=sides['l'][:CELL], r=sides['r'][:CELL], bl=clear, br=clear),
        inner=dict.fromkeys(('TL', 'TR', 'BL', 'BR'), clear),
        post=np.concatenate([sides['l'][:CELL, :HALF], turned[CELL:, HALF:]], 1),
    )
