"""What is done to the whole back wall once its stones stand: the haze of the day over the bays whose floor and
ledges the eye has to read first, no speck of the court through a sound stone, and the vault's own dark over the
top of the screen, where a shake would show the wall's."""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_scene_pass_parts import LEFT, OVERSCAN
from bm_scene_pass_road import VAULT, at
from bm_scene_pass_stone import great

# (from, to, how much of the wall's own drawing is left, how much paler it is)
HAZED = ((262, 376, 0.42, 0.07), (806, 934, 0.55, 0.05))
MEETS = 12
UNLIT = Path(__file__).resolve().parent.parent / 'sheets' / 'pass-unlit.png'


def hazed(out):
    """A stretch of the wall with less drawing in it and more air before it, let go of over a few columns."""
    x = np.arange(out.width) + LEFT
    middle = np.nanmedian(out.light)
    for first, last, left, paler in HAZED:
        much = np.clip(np.minimum(x - first, last - x) / MEETS, 0, 1)[None]
        calm = middle + (out.light - middle) * left + paler
        out.light = out.light + (calm - out.light) * much

    return out


def sound(out, least=14):
    """A hole of a few pixels is no opening: the stone goes on there, a little in shade."""
    empty = np.isnan(out.light)
    specks = empty & ~great(empty, least)
    out.light[specks], out.ink[specks] = 0.3, 'slate'

    return out


def topped(picture):
    """The rows over the screen's top, under the vault: its own stones, as the game shows them on the first rows."""
    pixels = np.asarray(picture).copy()
    few = Image.open(UNLIT).convert('RGB').crop((0, 0, 1152, OVERSCAN)).quantize(8, dither=Image.Dither.NONE)
    shown = np.maximum(np.asarray(few.convert('RGBA'))[::-1], (18, 27, 40, 255))
    for first, last, _ in VAULT:
        left, right = at(first), min(at(last), shown.shape[1])
        pixels[:OVERSCAN, left - LEFT:right - LEFT] = shown[:, left:right]

    return Image.fromarray(pixels)
