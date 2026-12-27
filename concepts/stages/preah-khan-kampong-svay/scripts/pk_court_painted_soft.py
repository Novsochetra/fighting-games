"""The stones of the Garuda Court in the tones of the dusk, as softly as they are painted: a stone takes the ramp of its kind, but the
step from one of its pixels to the next stays the painter's own. `pk_hall_painted_boxes` makes those steps wider, which suits stones
in the sun; these lie in the shade, where every fleck would show."""
import numpy as np

from pk_hall_painted_roof_stones import JOINT, KINDS
from pk_hall_painted_stones import stones_of
from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_stones import grown

# so many steps in each half tone of a ramp, and the half tone of a stone's own colour
FINE, OWN = 2, 4
# the court's calm slabs: sand with a little grey in it
HONEY = (2 * KINDS['sand'] + KINDS['grey']) / 3
# the step between two pixels of a dark stone is not made wider than that of one with so much light
STEADY = 80
# and that is a little more than as painted, as the stones are quieter in colour
GAIN = 1.2
# a shade that is painted as a gradient lies in flat tones, so many steps apart
DIM = 3
# a joint is darker than this, and than so much of its stone's middle light; and its deepest is
DARK, SHARE, DEEP = 37, 0.6, 27
CARVED = 'carved-'
# so many steps less light beside a thing, pixel by pixel away from it
SHADES = (4, 4, 3, 2, 1)


def in_steps(ramp):
    """A ramp of half tones with so many steps in each."""
    at = np.arange((len(ramp) - 1) * FINE + 1) / FINE

    return np.stack([np.interp(at, np.arange(len(ramp)), ramp[:, channel]) for channel in range(3)], -1)


RAMPS = {kind: in_steps(ramp) for kind, ramp in {**KINDS, 'honey': HONEY}.items()}


def in_kind(piece, there, kind, lighter=0, most=10, dull=0):
    """The pixels of a mask in the ramp of a kind. `lighter`: so many half tones; `most`: the lightest half tone; `dull`: so many rows
    from the top are no lighter than the stone itself, as nobody walks on it."""
    ramp, light, out = RAMPS[kind], piece[..., :3] @ LUMA, piece.copy()
    levels, middle, own = ramp @ LUMA, np.median(light[there]), int((OWN + lighter) * FINE)
    wanted = levels[own] * (1 + GAIN * (light - middle) / max(middle, STEADY))
    step = np.minimum(np.abs(wanted[there][:, None] - levels).argmin(1), int(most * FINE))
    step = np.where(np.nonzero(there)[0] < dull, np.minimum(step, own), step)
    out[there, :3] = ramp[np.where(step < own - DIM, np.maximum(own - np.round((own - step) / DIM).astype(int) * DIM, 0), step)]

    return out


def joints(piece, there):
    out = piece.copy()
    out[there, :3] = np.array(JOINT, float)[((piece[..., :3] @ LUMA)[there] > DEEP).astype(int)]

    return out


def boxed(piece, boxes, first, lighter=0, most=8, dull=0):
    """`boxes`: (column, row, past the last, past the last, kind) in the painting, and the lightest half tone if it is another, where
    a later one lies over an earlier; `first`: the painting's column and row of the piece's own first."""
    out = piece.copy()
    for x0, y0, x1, y1, kind, *own_most in boxes:
        box = slice(y0 - first[1], y1 - first[1]), slice(x0 - first[0], x1 - first[0])
        part = piece[box]
        light = part[..., :3] @ LUMA
        dark = DARK if kind.startswith(CARVED) else min(DARK, SHARE * np.median(light[solid(part)]))
        body = solid(part) & (light > dark)
        out[box] = in_kind(joints(part, solid(part) & ~body), body, kind.removeprefix(CARVED), lighter, *(own_most or [most]), dull)

    return out


def walled(piece, kinds, lighter=0, most=8, but=None):
    """Every stone of a wall in its kind, by the number `stones_of` has for it. `but`: what is no stone of it."""
    but = np.zeros(piece.shape[:2], bool) if but is None else but
    wall = piece.copy()
    wall[but] = 0
    own = stones_of(wall)
    out = joints(piece, solid(wall) & (own == 0))
    for number in range(1, own.max() + 1):
        kind = kinds.get(number, kinds[0]) if isinstance(kinds, dict) else kinds[(number - 1) % len(kinds)]
        out = in_kind(out, own == number, kind, lighter, most)

    return out


def shaded(on, things, shades=SHADES):
    """What stands behind other things has a few steps less light beside them. `shades`: so many, pixel by pixel."""
    near, out = np.any([solid(one) for one in things], 0), on.copy()
    for steps in shades:
        ring = grown(near, 1) & ~near
        out = toned_as(out, ring, lambda step, less=steps: step - less, RAMPS)
        near |= ring

    return out


def worn(on, boxes, behind=0):
    """An upper edge that nobody walks on, with its corners gone: boxes of the screen that are cut out of it. `behind`: what is
    seen there, if nothing else stands behind it."""
    out = on.copy()
    for left, top, past, foot in boxes:
        out[top:foot, left:past] = behind

    return out
