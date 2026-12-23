"""The Thorn Bearer's frame, and what he wears laid anew on it: his krama's checks and his dark breeches."""
import numpy as np

from bm_raider_inks import INKS
from bm_raider_layers import moved
from bm_raider_rig import Stage

STAGE = Stage((160, 104), (72, 100), INKS['thornman'])
# the krama's checks: a white one every so many pixels, and how many of them are laid either way
CHECK, REACH = 4, 50


def count_beside(where):
    """How many of the eight pixels round each one are of these."""
    steps = [(along, up) for along in (-1, 0, 1) for up in (-1, 0, 1) if along or up]

    return sum((moved(np.where(where, 1, 0), *step) == 1).astype(int) for step in steps)


def folded_over(cloth, shade):
    """The folds of the cloth that lie in shade, whole: the painter's shrink to blots of light and dark."""
    for _ in range(3):
        beside = count_beside(shade) + shade
        shade = cloth & (beside * 2 > count_beside(cloth) + cloth)

    return shade


def squares(degrees, along, up):
    """The left top places of the checks in every fourth row and column of the cloth, however it is turned."""
    turn = np.radians(degrees)
    for column, row in np.ndindex(REACH, REACH):
        x, y = (column - REACH // 2) * CHECK + along, (row - REACH // 2) * CHECK + up
        yield round(x * np.cos(turn) - y * np.sin(turn)), round(x * np.sin(turn) + y * np.cos(turn))


def check_at(x, y):
    """The four pixels of one check: it is set down whole, as a turned one would break into steps."""
    top, left = STAGE.feet[1] - 1 - y, STAGE.feet[0] + x
    inside = 0 <= top < STAGE.size[1] - 1 and 0 <= left < STAGE.size[0] - 1

    return (slice(top, top + 2), slice(left, left + 2)) if inside else None


def krama(layer):
    """The pixels of the cloth in a painted pose, its checks with it."""
    ink = STAGE.inks.at
    dyed = np.isin(layer, [ink['red'], ink['red_shade']])

    return dyed | (np.isin(layer, [ink[name] for name in ('cream', 'skin', 'skin_light')]) & (count_beside(dyed) >= 4))


def bare_of_krama(layer):
    """The painter's kilt taken off, his breeches run on under it."""
    return np.where(krama(layer), STAGE.inks.at['breech'], layer)


def checked(layer, shift=0, degrees=0, up=0):
    """The krama's checks laid anew, moved and turned with him."""
    cloth = krama(layer)
    shade = folded_over(cloth, cloth & (layer == STAGE.inks.at['red_shade']))

    return checks_laid(layer, cloth, shade, squares(degrees, shift, up), degrees)


def checks_laid(layer, cloth, shade, places, degrees=0):
    """Checks as on the krama round the other raiders' heads: white and dark squares of two pixels on the red, and in a
    fold's shade rust ones on dark red. A dark one lies aslant from each white one."""
    ink = STAGE.inks.at
    out = np.where(cloth, np.where(shade, ink['red_shade'], ink['red']), layer)
    turn = np.radians(degrees)
    aslant = round(2 * np.cos(turn) - 2 * np.sin(turn)), round(2 * np.sin(turn) + 2 * np.cos(turn))
    whites = list(places)
    for (ahead, over), bright, dim in ((aslant, 'red_shade', 'red_shade'), ((0, 0), 'cream', 'skin')):
        for x, y in whites:
            spot = check_at(x + ahead, y + over)
            if spot and cloth[spot].sum() > 1:
                out[spot] = np.where(cloth[spot], np.where(shade[spot], ink[dim], ink[bright]), out[spot])

    return out


def washed(layer, folds=7):
    """The painter's fine folds shrink to dirt on the red: specks of brown and black go back to its shade, but not a
    dark line with less than `folds` of red round it."""
    red = count_beside(np.isin(layer, [STAGE.inks.at[name] for name in ('red', 'red_shade')]))
    dirt = np.isin(layer, [STAGE.inks.at[name] for name in ('brown', 'breech', 'breech_light', 'tan', 'tan_shade')])
    line = layer == STAGE.inks.at['line']

    return np.where((dirt & (red >= 3)) | (line & (red >= folds)), STAGE.inks.at['red_shade'], layer)


def uncaned(layer):
    """No canes on his clothes: what is left of the painted hurdle where it was cut away from him takes the ink most
    of the cloth beside it has."""
    inks = STAGE.inks.at
    cane = [inks[name] for name in ('cane', 'cane_mid', 'cane_shade', 'cane_dark')]
    cloth = [inks[name] for name in ('tan', 'tan_shade', 'cream', 'skin_light', 'cream_shade', 'red', 'red_shade', 'breech', 'breech_light')]
    beside = np.array([count_beside(layer == ink) for ink in cloth])
    most = np.where(beside.max(axis=0) > 0, np.array(cloth)[beside.argmax(axis=0)], inks['line'])

    return np.where(np.isin(layer, cane), most, layer)


def lit_from_above(layer, where, deep=4):
    """The plane of a near leg the light falls on: so many pixels in from its upper and its left edge. A far leg, not
    `where`, keeps one row of it along its top."""
    ink = STAGE.inks.at
    cloth = np.isin(layer, [ink['breech'], ink['breech_light']])
    near, far = np.where(cloth & where, 1, 0), np.where(cloth & ~where, 1, 0)
    edge = sum((moved(near, step, 0) != 1) | (moved(near, 0, -step) != 1) for step in range(1, deep)) > 0
    top = (far == 1) & (moved(far, 0, -1) != 1)

    return np.where(((near == 1) & edge) | top, ink['breech_light'], np.where(cloth, ink['breech'], layer))


def trousered(layer, over=5):
    """His dark breeches given form: the painter's blots of shade thinned to creases, and light along the upper left
    of each thigh and knee, which also parts the near leg from the far one. None falls right under the skirt.
    What is not `over` so many rows from the floor is his feet."""
    ink = STAGE.inks.at
    cloth = np.isin(layer, [ink['breech'], ink['breech_light']])
    rust = np.zeros_like(cloth)
    for _ in range(9):
        rust |= (layer == ink['brown']) & (count_beside(cloth | rust) >= 3)

    line = layer == ink['line']
    blot = line & (count_beside(line) >= 5) & (count_beside(cloth | rust | line) == 8)
    speck = line & (count_beside(line) < 2) & (count_beside(cloth | rust) >= 6)
    leg = (cloth | rust | blot | speck) & (STAGE.spots()[1] > over)

    skirt = np.isin(layer, [ink['red'], ink['red_shade']])
    shadow = sum(moved(np.where(skirt, 1, 0), 0, -down) == 1 for down in (1, 2, 3)) > 0
    edge = leg & ~((moved(np.where(leg, 1, 0), 1, 0) == 1) & (moved(np.where(leg, 1, 0), 0, -1) == 1))
    lit = (edge & ~shadow) | (rust & leg) | (leg & (layer == ink['breech_light']))

    return np.where(lit, ink['breech_light'], np.where(leg, ink['breech'], layer))


def quilted(layer, where):
    """His vest laid anew where an arm hid it: padded squares, each with a light corner, darker to the floor."""
    x, y = (np.floor(place).astype(int) for place in STAGE.spots())
    across, up = (x + y // 4) % 6, y % 6
    seam = (across == 0) | (up == 0)
    light = ~seam & (up >= 4) & (across <= 3)
    low = y < 6
    names = np.select([seam | (y < 3), light & ~low], [2, 0], 1)
    inks = np.array([STAGE.inks.at[name] for name in ('tan', 'tan_shade', 'brown')])

    return np.where(where, inks[names], layer)
