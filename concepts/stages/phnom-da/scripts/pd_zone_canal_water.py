"""The old canal's weather and water: the silt that thickens from the far bank to the near water, the
rain front that comes over it, and the torn cloud before it."""
import numpy as np
from PIL import Image

from pd_back_water_kit import picture_of
from pd_fx_air import LEAN, leading_edge, leaning, rain, smoothed
from pd_fx_tools import veil, wavy

HEIGHT = 216
# ochre of the fields' mud, paler the further off it lies, its lights still the sky's pewter
SILT = [(102, 88, 58), (124, 108, 72), (147, 131, 92), (168, 154, 118)]
SKYLIGHT = (190, 196, 188)
SQUALL = (96, 114, 124)
SPRAY = (190, 201, 201)
SCUD = (58, 76, 86)


def silt(width, top=163, foot=182):
    """Level strokes of silt between the bank's own reflection and the near water, few and thin at
    `top`, closing up toward `foot`, so that the grey water turns brown in no one row."""
    out = np.zeros((HEIGHT, width, 4))
    rows = foot - top
    strokes = 0.6 * wavy((rows, width), 64, 1.1, 401) + 0.5 * wavy((rows, width), 22, 1.0, 402)
    tone = wavy((rows, width), 40, 1.3, 403)
    down = (np.arange(rows) / (rows - 1))[:, None]
    laid = strokes + down * 2.3 - 1.15
    solid = laid > 0
    index = np.clip(np.round(1.6 + tone * 1.3 + (laid > 0.9) * 0.4), 0, len(SILT) - 1).astype(int)
    out[top:foot, :, :3] = np.array(SILT)[index]
    out[top:foot, :, 3] = np.where(solid, np.where(laid > 0.35, 235, 150), 0)

    light = (wavy((rows, width), 26, 1.0, 404) > 0.86) & (down > 0.25)
    out[top:foot][light] = (*SKYLIGHT, 210)

    return picture_of(out)


# the whole canal's own colour under everything that stands in it: pale far off, deeper nearer
FAR_OCHRE, OCHRE = np.array((170, 158, 124)), np.array((150, 132, 90))


def ochre(width=560, top=146, foot=184):
    """The flood's silt over the sky-grey water of the plate: level strokes closing up toward `foot`, pewter
    left open between them where the light lies."""
    rows = foot - top
    down = (np.arange(rows) / (rows - 1))[:, None]
    strokes = 0.6 * wavy((rows, width), 58, 1.0, 421) + 0.4 * wavy((rows, width), 17, 0.9, 422)
    share = np.clip(0.42 + down * 0.38 - strokes * 0.3, 0.1, 0.9) * np.clip(np.arange(rows) / 3, 0.3, 1)[:, None]
    out = np.zeros((HEIGHT, width, 4))
    out[top:foot, :, :3] = np.round((FAR_OCHRE + (OCHRE - FAR_OCHRE) * down)[:, None] / 6) * 6
    out[top:foot, :, 3] = np.round(share * 8) / 8 * 255

    return picture_of(out)


def squall(width=1400, height=HEIGHT, foot=170):
    """The rain front from its leading edge, at the right, back to where it is all rain: slanted
    veils that lie on the water at row `foot` in a pale beaten mist, darker aloft under the cloud."""
    columns = np.arange(width)[None, :] - np.arange(height)[:, None] * LEAN
    edge = 512
    join = smoothed(np.clip((width - edge * 0.72 - columns) / 180, 0, 1))
    shape = (height, width)
    veils = 0.6 * leaning(shape, 84, 420, 411) + 0.3 * leaning(shape, 30, 300, 412)
    body = np.clip(0.34 + veils * 0.5, 0, 0.72)
    body = body * join
    fine = np.clip((leaning(shape, 1.6, 34, 413) - 0.76) * 2, 0, 1)
    fine = fine * join
    share, streaks = leading_edge(edge, height)
    body[:, width - edge:] = np.maximum(body[:, width - edge:], share)
    fine[:, width - edge:] = np.maximum(fine[:, width - edge:], streaks)

    # heaviest just behind its edge, where the far bank is half lost in it
    front = np.exp(-(((width - edge * 0.72 - 40 - columns) / 105) ** 2))
    body = np.clip(body + front * (0.62 + veils * 0.34) * join, 0, 1)

    rows = np.arange(height)[:, None]
    under = np.clip(1 - (rows - foot + 4) / 9, 0, 1)
    out = veil(body * under, SQUALL, levels=10, peak=0.62)
    out.alpha_composite(veil(fine * under, SPRAY, levels=4, peak=0.42))
    out.alpha_composite(veil(beaten(body, foot), SPRAY, levels=5, peak=0.5, stretch=2))

    return out


def beaten(body, foot):
    """Where the rain meets the far water: a low white line of spray, as thick as the rain over it."""
    height, width = body.shape
    out = np.zeros((height, width))
    rags = 0.5 + 0.5 * wavy((14, width), 34, 3, 421)
    up = np.clip(1 - np.abs(np.arange(14) - 9) / 9, 0, 1)[:, None]
    out[foot - 9:foot + 5] = up * rags * body[foot - 9:foot + 5]

    return np.clip(out * 1.2, 0, 1)


def scud(width=960, height=92):
    """Torn low cloud that runs before the storm: flat dark feet, ragged heads, clear sky between;
    it tiles sideways."""
    shape = (height, width)
    down = (np.arange(height) / (height - 1))[:, None]
    rags = 0.62 * wavy(shape, 120, 15, 431) + 0.34 * wavy(shape, 46, 7, 432) + 0.16 * wavy(shape, 17, 3.4, 433)
    lie = np.interp(down, [0, 0.25, 0.6, 0.85, 1], [0.24, 0.1, -0.12, -0.42, -0.9])
    share = smoothed(np.clip((lie + rags) * 1.25, 0, 1))
    full = np.zeros((HEIGHT, width))
    full[:height] = share

    return veil(full, SCUD, levels=8, peak=0.52, stretch=2)


GLOOM = (44, 58, 68)


def gloom(width=440):
    """The storm's shade over the sky, deepest aloft; low down the pale break stays open under the shelf."""
    share = np.interp(np.arange(HEIGHT), [0, 40, 66, 100, 126], [1, 0.8, 0.4, 0.22, 0])[:, None]
    uneven = 0.12 * wavy((HEIGHT, width), 150, 20, 441)

    return veil(np.clip(share * (1 + uneven), 0, 1) * np.ones((1, width)), GLOOM, levels=24, peak=0.44)


def gusts():
    """A veil of heavier rain that goes round and round: the front's own ragged leading edge, its trailing
    end thinned out down the rain's slant too, or the round would show a straight upright edge."""
    drops = np.array(rain(*leading_edge()))
    rows, columns = np.mgrid[0:drops.shape[0], 0:drops.shape[1]]
    ragged = wavy(drops.shape[:2], 26, 60, 407)
    share = np.clip((columns - rows / 3 - 6 + ragged * 14) / 190, 0, 1)
    drops[..., 3] = (drops[..., 3] * share ** 1.4).astype(np.uint8)

    return Image.fromarray(drops)
