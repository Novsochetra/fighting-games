"""What the shared pieces of Preah Khan's road are cut with: whole pictures out of the paintings, their outline
closed, their blue-green shade on a ramp of our own.
"""
import numpy as np
from PIL import Image

from pk_props_lib import CLEAN
from pk_sheet import LINE, cut, light, regions, solid
from pk_sheet_runs import over
from pk_sheet_stones import INK


def painting(name, box=None):
    """A Krea painting on its own pixels, the magenta gone already."""
    values = np.asarray(Image.open(CLEAN / f'{name}.png').convert('RGBA')).astype(float).copy()
    values[~solid(values)] = 0

    return values if box is None else cut(values, box)


def trimmed(values):
    rows, columns = (np.flatnonzero(solid(values).any(axis)) for axis in (1, 0))

    return values[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]


def alone(values, join=2):
    """The largest thing in a box, without what the box caught of its neighbours."""
    left, top, right, bottom, _ = max(regions(solid(values), join), key=lambda one: one[4])

    return values[top:bottom, left:right].copy()


def set_on(canvas, art, x, y):
    """The art laid on the canvas, cut where it hangs over; both stay as they are."""
    out = canvas.copy()
    top, left = max(0, y), max(0, x)
    bottom, right = min(len(out), y + len(art)), min(out.shape[1], x + art.shape[1])
    if bottom > top and right > left:
        part = art[top - y:bottom - y, left - x:right - x]
        out[top:bottom, left:right] = over(out[top:bottom, left:right], part)

    return out


def near(mask):
    out = np.zeros_like(mask)
    out[1:] |= mask[:-1]
    out[:-1] |= mask[1:]
    out[:, 1:] |= mask[:, :-1]
    out[:, :-1] |= mask[:, 1:]

    return out


def lined(art, ink=INK):
    """A line in the air beside every light pixel that has none; the picture keeps its size."""
    out = art.copy()
    lit = solid(art) & (light(art) >= LINE)
    out[near(lit) & ~solid(art)] = [*ink, 255]

    return out


def inked(art, ink=INK, under=46):
    """The painter's black and maroon lines as one ink."""
    out = art.copy()
    out[solid(art) & (light(art) < under), :3] = ink

    return out


def onto_ramp(art, ramp, takes=None):
    """The pixels `takes` picks (all, if it is left out) go onto a ramp of inks, each to the ink of its lightness."""
    inks = np.array([[int(code[i:i + 2], 16) for i in (0, 2, 4)] for code in ramp], float)
    picked = solid(art) if takes is None else solid(art) & takes(art)
    out = art.copy()
    tone = light(art)[picked]
    out[picked, :3] = inks[np.abs(light(inks)[None] - tone[:, None]).argmin(1)]

    return out


def is_teal(art):
    """The blue-green the painter shades with."""
    red, green, blue = (art[..., i] for i in range(3))

    return (blue > red + 6) & (green > red + 2)
