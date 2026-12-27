"""Where the baray's mud ends: its sides and corners and the foot of an overhang, all torn out of one long texture
of clods along its cracks.
"""
import numpy as np

from pk_bed_fill import CLODS, PLATES, Flood, cleaned, lay_flood, levelled
from pk_bed_quilt import Quilt
from pk_bed_sheet import mud, painted
from pk_bed_torn import dents, edge_lit, lined, torn
from pk_sheet import clear, cut, solid
from pk_sheet_runs import CELL, LIP, over, shadowed

SIDE = 8 * CELL
LOW = {'sway': 2, 'spans': (36, 70)}


def clodded(width, height, random, brown=0.6, dim=0.97):
    """A texture of clods alone, no clay and no shells: beds of round ones between beds of flat ones."""
    sheet = cleaned(mud(painted(), brown, dim))
    round_ones, flat = cut(sheet, (CLODS[0], CLODS[1] + 1, CLODS[2], 41)), levelled(cut(sheet, PLATES))
    quilt = Quilt(width, height)
    for y in range(height - 11, 0, -10):
        lay_flood(quilt, Flood(flat, y, y // 20, **LOW), random)
    for y in range(0, height - 12, 42):
        lay_flood(quilt, Flood(round_ones, y, y, 1, (50, 80)), random)
    quilt.canvas[~solid(quilt.canvas)] = [98, 86, 72, 255]

    return quilt.canvas


def banks(random):
    """The two sides, 128 rows that run round downward: whole clods at the air, and a crack where the fill takes over."""
    texture = clodded(SIDE, SIDE, random)
    found = {}
    for hand, left in (('l', 8), ('r', 72)):
        face = texture[:, left:left + CELL]
        face = face if hand == 'l' else face[:, ::-1]
        # some rows of the other end above and below, so that it tears alike where it goes round
        face = np.concatenate([face[-CELL:], face, face[:CELL]])
        across = np.arange(CELL)[None]
        away = np.maximum(dents(face, joints=CELL), bulged(len(face), random))[:, None]
        inward = toothed(len(face), random)[:, None]
        keep = torn(face, (across >= away + 2) & (across <= inward - 3), (across < 1 + away) | (across >= inward + 1))
        made = lined(face, keep, across < 6)
        made, keep = (made, keep) if hand == 'l' else (made[:, ::-1], keep[:, ::-1])
        found[hand] = edge_lit(made, keep, facing=hand)[CELL:-CELL]

    return found


def stepped(rows, random):
    """How far back each clod of a side stands from the one that stands out most."""
    out = []
    while len(out) < rows:
        out += [int(random.choice([0, 1, 2, 3]))] * int(random.integers(6, 14))

    return np.array(out[:rows])


def bulged(rows, random):
    """The same where clods are round at the air, on a side and underneath: each stands out in its middle and draws back
    at its ends."""
    out, before = [], 0
    while len(out) < rows:
        size = int(random.integers(7, 14))
        before = int(random.choice([back for back in (0, 1, 2) if back != before]))
        ends = np.minimum(np.arange(size), np.arange(size)[::-1])
        out += list(before + np.select([ends == 0, ends == 1], [2, 1], 0))

    return np.array(out[:rows])


def toothed(rows, random):
    """How far in each clod of a side reaches: long and short in turn, so the crack behind them is no ruled line."""
    out, long_one = [], True
    while len(out) < rows:
        out += [int(random.integers(13, 16) if long_one else random.integers(9, 11))] * int(random.integers(8, 15))
        long_one = not long_one

    return np.array(out[:rows])


def underfoot(texture, random, dim=0.88):
    """The lowest course of a mass, in the shade: broken along its cracks below, and above where the fill comes in."""
    down = np.arange(CELL)[:, None]
    wide = texture.shape[1]
    below = np.maximum(dents(texture[::-1].transpose(1, 0, 2)), bulged(wide, random))[None]
    above = np.maximum(dents(texture.transpose(1, 0, 2)), stepped(wide, random))[None]
    stays = (down >= 6) & (down <= CELL - 3 - below)
    keep = torn(texture, stays, (down < 1 + above) | (down >= CELL - 1 - below))
    out = edge_lit(lined(texture, keep, down > 8), keep, facing='d')
    out[..., :3] *= dim

    return out


def low_corner(texture, hand, tall=CELL):
    """Where a side meets the foot: whole clods with a crack all round them, rounded off to the air. `tall`: rows it has."""
    face = texture[:tall, :CELL] if hand == 'l' else texture[:tall, :CELL][:, ::-1]
    down, across = np.indices((tall, CELL))
    # a quarter round of six pixels at the outer foot
    corner = lambda reach: np.maximum(0, reach - across) ** 2 + np.maximum(0, down - (tall - 1 - reach)) ** 2
    # and a smaller one at the three that lie in the mud, so the crack round it makes no box
    inside = np.maximum(np.abs(across - 7.5) - 3, 0) + np.maximum(np.abs(down - (tall - 1) / 2) - (tall / 2 - 5), 0) * 0.8
    off = (corner(6) > 30) | (inside > 5)
    goes = (across < 1) | (across >= CELL - 1) | (down < 1) | (down >= tall - 1) | off
    keep = torn(face, (across >= 3) & (across <= 13) & (down >= 2) & (down <= tall - 4) & (corner(8) < 34) & (inside < 3.4), goes)
    made = lined(face, keep, (across < 6) | (down > tall - 7))
    made, keep = (made, keep) if hand == 'l' else (made[:, ::-1], keep[:, ::-1])

    return edge_lit(made, keep, facing=hand + 'd')


def ended(stone, plate):
    """A corner of the mud under the end of the crust: a cell of air over a cell of ground."""
    ground = np.concatenate([clear(LIP, CELL), stone, clear(CELL - len(stone), CELL)])

    return over(shadowed(ground, plate), plate)
