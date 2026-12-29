"""The Sangker bridge's tile kit out of the painted village bridge of pb_bridge_parts.py, in the cells pb_kit_day_sheet.py lays:
eight rows of deck over the open air, borne by pairs of posts in the river. The numbers of rows are the kit's own."""
import numpy as np
from PIL import Image

from pb_bamboo_sheet import SCALE, on_pixels
from pb_bridge_parts import DECK, blank, crossed_rope, deck_run, deck_tones, held_tones, post_run
from pb_bridge_tones import deeper, over
from pb_kit_day_sheet import CELL, WALK, atlas, mat

WIDE, FILL_TALL, SIDE_TALL = 512, 272, 128
# the pair of posts in the middle of a cell: which half holds it, its left edge, its thickness
PAIR = {'l': (2, 5), 'r': (8, 4)}
# the strip of a side comes round every 128 rows, and is dry again past the screen's foot
SIDE_ROW, SIDE_DRY = 128, 90
# a closed bay is dry again past the screen's foot too, so that it wraps
FILL_DRY = 240
# the poles of a closed bay, whole ones only across its 512
CRIB = (6, 5, 7, 6, 6, 5, 7) * 11 + (6, 6, 7, 6, 6, 7, 6, 6)
# what hangs under a deck begins this far up in it
ROOT = 5


def clear(tall, wide):
    return np.zeros((tall, wide, 4), np.uint8)


def side(hand):
    left, thick = PAIR[hand]
    sheet = blank(CELL, SIDE_TALL)
    sheet.alpha_composite(post_run(thick, SIDE_TALL, turned=hand == 'r'), (left * SCALE, 0))

    return held_tones(on_pixels(sheet), SIDE_ROW, SIDE_DRY)


def top(run):
    """the rows of a kit's top: air, then the deck from the walked row on"""
    out = clear(WALK * 2, run.shape[1])
    out[WALK:WALK + DECK] = run[:DECK]

    return out


def end(run, hand, column):
    """a cell of deck where the bridge ends: the poles a little uneven"""
    cell = run[:, column:column + CELL].copy()
    for row, gone in enumerate((0, 0, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2)):
        cell[row, slice(0, gone) if hand == 'l' else slice(CELL - gone, CELL)] = 0

    return cell


def head(cell, reach):
    """the rope that holds the deck to the posts under it"""
    sheet = blank(CELL, 16)
    sheet.alpha_composite(crossed_rope(), (round((PAIR[reach][0] - 1.4) * SCALE), 76))
    out = top(cell)
    # the beam runs on over the heads of the posts
    out[WALK + DECK:WALK + len(cell)] = cell[DECK:]
    out[WALK:] = over(out[WALK:], held_tones(on_pixels(sheet)))

    return out


def half(hand):
    return slice(0, 8) if hand == 'l' else slice(8, CELL)


def met(hand, run, post):
    """a lower deck against the pair of posts it is tied to: it runs on between them"""
    out, part = clear(CELL, CELL), half(hand)
    out[:8, part] = over(run[:8, :CELL].copy(), post[16:24].copy())[:, part]

    return out


def nook(hand, run, post):
    out, part = clear(CELL, CELL), half(hand)
    out[8:, part] = over(post[24:32].copy(), run[:8, :CELL].copy())[:, part]

    return out


def crib():
    """poles side by side, what a closed bay of the bridge is filled with"""
    sheet = blank(WIDE, FILL_TALL)
    long = {thick: [post_run(thick, FILL_TALL, turned) for turned in (False, True)] for thick in (5, 6, 7)}
    x = 0
    for i, thick in enumerate(CRIB):
        pole = long[thick][i % 2]
        drop = (i * 47 % 90) * SCALE
        sheet.paste(pole.crop((0, drop, pole.width, pole.height)), (x * SCALE, 0))
        sheet.paste(pole.crop((0, 0, pole.width, drop)), (x * SCALE, pole.height - drop))
        x += thick
    values = held_tones(deeper(on_pixels(sheet)), 0, FILL_DRY)
    values[..., 3] = 255

    return values


def kit():
    drawn = on_pixels(deck_run(WIDE))
    run = deck_tones(drawn)
    hung = deck_tones(drawn, walk=0)[DECK - ROOT:]
    posts = {hand: side(hand) for hand in 'lr'}
    tops = dict(run=top(run), l=head(end(run, 'l', 16), 'l'), r=head(end(run, 'r', 64), 'r'), one=head(run[:, 32:32 + CELL], 'l'),
                l2=head(end(run, 'l', 208), 'l'), r2=head(end(run, 'r', 256), 'r'))
    under = clear(CELL, WIDE)
    under[13:] = run[DECK - 3:DECK]

    return dict(tops=tops, sides=posts, corners={f'{row}{hand}': posts[hand][16:32] for row in 'tb' for hand in 'lr'},
                feet=under, fill=crib(), fringe=hung, shade=(30, 54, 48), round=((), ()),
                inner=dict(TL=met('l', run, posts['l']), TR=met('r', run, posts['r']), BL=nook('l', run, posts['l']),
                           BR=nook('r', run, posts['r'])))


def pictures():
    parts = kit()
    fringe = parts['fringe']
    # only the rope that holds the deck shows here: the deck itself is the kit's
    solid = np.flatnonzero((fringe[..., 3] > 0).any(1))
    sheets = {'kit': atlas(parts), 'mat': mat(parts), 'fill': parts['fill'], 'fringe': fringe[:solid[-1] + 1]}

    return {f'{part}-pb-bridge': Image.fromarray(sheet) for part, sheet in sheets.items()}
