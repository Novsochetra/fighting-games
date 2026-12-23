"""Thorny bamboo at the game's own size, drawn after thorns.png, whose canes and thorns are twice too
big for a fence of 40 rows: canes four and five wide with a cut top, long pale thorns with a red-brown tip,
fewer and bolder than the painting's, so they still say THORNS at one pixel to a pixel."""
import numpy as np

from bm_props_matter import drawn, lay
from bm_sets_cut import LINE
from bm_sets_parts import flipped

THORN_INKS = dict(
    k=('stone', LINE), h=('lotus', 0.9), m=('lotus', 0.66), t=('rope', 0.62), R=('clay', 0.62), r=('clay', 0.3),
)
# each points to the left; `flipped` for the other side
THORNS = dict(
    long=('kk..........', 'krkk........', 'kRRhkkk.....', '.kkhhhhkkk..', '...kkhhhhhkk', '.....kkmhhht', '.......kkmmt', '.........kkk'),
    up=('.k.......', 'krk......', 'kRk......', 'kRhkk....', '.khhhk...', '.kkhhhkk.', '..kkhhhhk', '....kmhht', '.....kkmt', '.......kk'),
    down=('......kkk', '...kkkhht', '.kkhhhhmt', 'kRhhmmkkt', 'kRkkkk.kk', 'krk......', '.k.......'),
    high=('.k....', 'krk...', 'kRk...', 'kRhk..', '.khhk.', '.khhk.', '..khhk', '..kmht', '...kmt', '....kk'),
    short=('kk....', 'kRkkk.', 'kRhhhk', '.kkhmt', '...kkt'),
)
# how light a cane is from its left line to its right one, by how wide it is
ROUND = {
    3: (LINE, 0.62, LINE), 4: (LINE, 0.78, 0.5, LINE), 5: (LINE, 0.86, 0.64, 0.42, LINE),
    6: (LINE, 0.7, 0.88, 0.6, 0.4, LINE),
}


def thorn(kind, side='left'):
    out = drawn(THORNS[kind], THORN_INKS)

    return out if side == 'left' else flipped(out)


def leaning(x, y, top, foot, lean):
    return round(x + lean * (foot - y) / max(1, foot - top))


def cane(out, x, top, foot, wide=5, ink='bamboo', lean=0, dim=0.0, joints=(9,), snapped=False):
    """A cane on its foot at `x`, its top `lean` columns aside. `joints` are rows down from its top."""
    profile = np.array(ROUND[wide])
    for y in range(top, foot + 1):
        left = leaning(x, y, top, foot, lean)
        light = np.where(profile < 0, LINE, np.maximum(0.12, profile - dim))
        down = y - top
        if down == 0 or y == foot:
            light = np.full(wide, LINE)
        elif down <= 2 and not snapped:
            light = np.where(profile < 0, LINE, 0.98 - 0.12 * (down - 1) - dim * 0.6)
        elif down in joints:
            light = np.where(profile < 0, LINE, np.minimum(1, profile + 0.2 - dim))
        elif down - 1 in joints:
            light = np.where(profile < 0, LINE, 0.2)

        inside = (np.arange(wide) + left >= 0) & (np.arange(wide) + left < out.width)
        at = (np.arange(wide) + left)[inside]
        out.light[y, at] = light[inside]
        out.ink[y, at] = 'rope' if down in (1, 2) and not snapped else ink

    if snapped:
        splinter(out, leaning(x, top, top, foot, lean), top, wide)

    return out


def splinter(out, x, top, wide):
    """The pale spikes a cane breaks into."""
    for i in range(1, wide - 1):
        for step in range((i * 2 + x) % 3 + 1):
            y = top - step + 1
            if 0 <= y and 0 <= x + i < out.width:
                out.light[y, x + i], out.ink[y, x + i] = 0.95 - 0.12 * step, 'straw'


def band(out, y, left, right, sag=0):
    """A rope round the canes, two rows thick, its shadow under it."""
    for x in range(left, right + 1):
        row = y + round(sag * 4 * (x - left) * (right - x) / max(1, (right - left) ** 2))
        for step, tone in enumerate((0.95 if x % 3 else 0.6, 0.66 if x % 3 else 0.36)):
            out.light[row + step, x], out.ink[row + step, x] = tone, 'rope'

        out.light[row + 2, x], out.ink[row + 2, x] = LINE, 'stone'

    return out


KNOT = ('.kkkkk.', 'krrmmdk', 'kkkkkkk', 'krmmddk', '.kkkkk.')
KNOT_INKS = dict(k=('rope', LINE), r=('rope', 1.0), m=('rope', 0.72), d=('rope', 0.44))


def knot(out, x, y):
    return lay(out, drawn(KNOT, KNOT_INKS), x, y)


def thorned(out, places):
    """(kind, side, x, y): a thorn by the corner of its picture."""
    for kind, side, x, y in places:
        lay(out, thorn(kind, side), x, y)

    return out
