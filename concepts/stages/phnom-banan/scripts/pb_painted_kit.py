"""The ground kits of Phnom Banan from ChatGPT's paintings (pb_painted_parts.py), laid out as the game reads them: `kit-`,
`mat-`, `fill-` and `fringe-`.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_painted_kit.py [stair bank shrine]
"""
import os
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_kit_day_sheet import atlas, mat
from pb_kits_day import hanging
from pb_painted_parts import CELL, flipped, freed, freed_below, looped, material, stacked_down

WIDE = 512
WALK = 16
RIM = 128
# an underside's first rows are the foot of the ground; the fringe starts this far down in them (strip-fringe.js, ROOT)
ROOT = CELL - 5
# how deep a stone at an end may lie behind the ground's own edge (HOLLOW in phnom-banan-kits.js is one more)
SUNK = 3
OUT = os.environ.get('PB_KITS_OUT', '')

ZONES = dict(
    stair=dict(wall='stair-wall-2', edges='stair-edges-2', colours=32, quiet=(0.3, 0.82), lit=(0.3, 0.9), steps=(119, 168), shade=(24, 40, 40)),
    bank=dict(wall='bank-wall', edges='bank-edges-2', colours=32, crop=64, shade=(30, 38, 34)),
    shrine=dict(wall='shrine-wall-2', edges='shrine-edges-2', colours=32, shade=(22, 50, 58)),
)


def walk_row(top):
    """the first row that is ground nearly all along: a hero's feet stand on it"""
    return int(np.argmax((top[..., 3] > 0).mean(1) > 0.94))


def levelled(top, walk):
    """no hole along the walk line: a column that starts too low is moved up to it"""
    out = top.copy()
    for x in range(top.shape[1]):
        first = int(np.argmax(top[walk:, x, 3] > 0))
        if first:
            out[walk:, x] = np.roll(top[walk:, x], -first, 0)

    return out


def brow(top, walk):
    """sixteen rows over the walk line and sixteen under it, those cut along the painted joints"""
    padded = np.concatenate([np.zeros((WALK, *top.shape[1:]), np.uint8), levelled(top, walk)])[walk:walk + 32]

    return freed_below(padded, 25, 31)


def end_columns(face):
    """sixteen columns of a left end: what stands out is cut at the ground's edge, what lies deep is moved out to it"""
    first = np.argmax(face[..., 3] > 0, 1)
    edge = int(np.percentile(first, 35))
    pushed = np.maximum(first - edge - SUNK, 0)

    return np.stack([row[edge + push:edge + push + CELL] for row, push in zip(face, pushed)])


def left_end(face):
    """its top, which a corner wears, and the side under it"""
    walk = walk_row(face[:, CELL:])
    columns = end_columns(face[walk:])
    grass = face[max(walk - WALK, 0):walk, int(np.argmax(face[walk + 2, :, 3] > 0)):][:, :CELL]
    lip = np.concatenate([np.zeros((WALK - len(grass), CELL, 4), np.uint8), grass])
    top = np.concatenate([lip, columns[:CELL]])
    side = stacked_down(columns[CELL:-4], RIM)

    return dict(top=freed_below(levelled(top, WALK), 25, 31), side=freed(side, 8, 14))


def beside(left, right):
    return np.concatenate([left[:, :CELL // 2], right[:, CELL // 2:]], 1)


def kit(name):
    spec = {**ZONES[name]}
    shade, steps = spec.pop('shade'), spec.pop('steps', None)
    wall, top, under, left, right = material(**spec)
    one, other = left_end(left), {key: flipped(part, 1) for key, part in left_end(flipped(right, 1)).items()}
    run = brow(looped(top[:, 6:-6], WIDE), walk_row(top))
    hung = looped(under[:, 8:-8], WIDE, step=90)
    ends = [one['top'], other['top']]
    if steps:
        ends = [brow(top[:, at:at + CELL], walk_row(top)) for at in steps]

    tops = dict(run=run, l=ends[0], r=ends[1], one=beside(*ends))
    corners = dict(tl=one['side'][:CELL], bl=one['side'][-CELL:], tr=other['side'][:CELL], br=other['side'][-CELL:])

    return dict(
        tops=tops, square=steps is not None, sides=dict(l=one['side'], r=other['side']), corners=corners, shade=shade, round=((1,), (4, 2, 1)),
        feet=np.concatenate([freed_below(hung[:CELL][::-1], 11, 15)[::-1][:ROOT], hung[ROOT:CELL]]),
        fill=looped(wall, WIDE), fringe=hung[ROOT:ROOT + 46])


def build(name):
    parts = kit(name)
    pictures = dict(
        kit=Image.fromarray(atlas(parts)), mat=Image.fromarray(mat(parts)),
        fill=Image.fromarray(parts['fill']), fringe=hanging(parts['fringe']))
    # the Riverbank wears the bank's ground under a name of its own
    for worn in (name, 'shore') if name == 'bank' else (name,):
        for part, picture in pictures.items():
            save(picture, f'{OUT}{part}-pb-{worn}.png')


if __name__ == '__main__':
    for asked in sys.argv[1:] or ZONES:
        build(asked)
