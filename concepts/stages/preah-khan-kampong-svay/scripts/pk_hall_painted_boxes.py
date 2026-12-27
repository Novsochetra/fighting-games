"""Whole painted things of the sheet `gal-tower-parts` and of the scene `gal-last-tower` in the tones of the dusk, stone by stone:
every stone keeps its own light, its chips and its pits, and takes the ramp of the kind it is given; what is dark between them is
the joint of the split tower. `pk_hall_painted_last`, `_gate` and `_road` take their stones here."""
import numpy as np

from pk_hall_painted_roof_stones import BREAKS, HALVES, JOINT, KINDS, halves_of, off_the_key
from pk_wall_painted_cut import LUMA, cut, solid
from pk_wall_painted_stones import moved

SHEET, SCENE, CARVED = 'gal-tower-parts', 'gal-last-tower', 'carved-'
# so much is round every cut of `off_the_key`
ROUND = 8
# darker than this is a joint, and as dark as the second its deepest
DARK, DEEP = 37, 27
# from dark to light, a thin broken line of the evening: that of the storm's side, and that of the clear sky's
COPPER, GOLD = ((112, 62, 34), (150, 84, 40), (196, 110, 56)), ((150, 84, 40), (206, 122, 48), (236, 156, 66))
# a pixel of a stone's edge that is darker than the first has no light on it, and up to each next one it has the next tone
RIM = (50, 80, 112)


def off_the_sheet(box):
    """A thing of the sheet without its magenta, in its own box."""
    art, there = off_the_key(box, SHEET)

    return np.dstack([art, there * 255.0])[ROUND:-ROUND, ROUND:-ROUND]


def in_kind(piece, kind, dimmer=0, most=8):
    """The pixels of one stone, and of the joint round it, in the tones of a kind; `carved-` before it: every line and every joint
    of a moulding stays. `dimmer`: so many half tones less light; `most`: the lightest it may be, as only what is walked on has the sun along its edge."""
    wide = np.pad(piece, ((2, 2), (2, 2), (0, 0)))
    light = wide[..., :3] @ LUMA
    body = solid(wide) & (light > DARK)
    fine, kind = kind.startswith(CARVED), kind.removeprefix(CARVED)
    tone = HALVES[np.searchsorted(BREAKS, light / np.median(light[body]))] if fine else halves_of(light, body)
    tone = np.clip(tone - dimmer, 0, most)
    out = wide.copy()
    out[..., :3] = np.where(body[..., None], KINDS[kind][tone], np.array(JOINT, float)[(light > DEEP).astype(int)])
    out[~solid(wide)] = 0

    return out[2:-2, 2:-2]


def in_kinds(piece, boxes, first, dimmer=lambda _row: 0):
    """`boxes`: (column, row, past the last, past the last, kind) in the painting, and the lightest tone if it is another, where a
    later one lies over an earlier; `first`: the painting's column and row of the piece's own first."""
    out = piece.copy()
    left, top = first
    for x0, y0, x1, y1, kind, *most in boxes:
        box = slice(y0 - top, y1 - top), slice(x0 - left, x1 - left)
        out[box] = in_kind(piece[box], kind, dimmer(y0), *most)

    return out


def stone_of(name, box, kind, *light):
    """A single stone of a painting, alone; `light` as `in_kind` takes it."""
    return in_kind(off_the_sheet(box) if name == SHEET else cut(name, box), kind, *light)


def rimmed(piece, on_the_right, tones, unless=None):
    """The evening on one side of a thing: the last pixel of each row, broken where a joint or a dark stone is."""
    out, light = piece.copy(), piece[..., :3] @ LUMA
    air = np.pad(~solid(piece), ((0, 0), (1, 1)), constant_values=True)
    edge = moved(air, (0, -1 if on_the_right else 1))[:, 1:-1] & solid(piece)
    if unless is not None:
        edge &= ~unless
    level = np.searchsorted(RIM, light)
    for number, tone in enumerate(tones, 1):
        out[edge & (level == number), :3] = tone

    return out
