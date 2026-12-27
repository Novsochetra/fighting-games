"""The two worn water jars the raider hides behind, `gallery/hide-jars`, out of `gal-landing-parts`: in the brown clay of the
split tower's own jars, not in the orange they are painted in, with every pit and speck of the painting.

    ~/flux3-env/bin/python pk_hall_painted_jars.py
"""
import numpy as np

from pk_hall_painted_keep import kept
from pk_hall_painted_west_find import middle_round
from pk_wall_painted_cut import LUMA, keyed, solid

JARS, JARS_AT = (98, 112, 160, 157), (134, 106)
# dark to light, and the light of the painting that is each of these tones: between two of them lies one more
CLAY = ((38, 25, 20), (56, 34, 25), (78, 46, 31), (98, 57, 36), (116, 69, 41), (138, 85, 48), (158, 101, 58), (180, 121, 70))
LIGHTS = (28, 41, 56, 72, 87, 102, 121, 142)
# a mark of the clay, by how much darker or lighter it is than what is round it, and how many tones it goes down or up
ROUND_IT, MARKS = 2, ((0.72, -2), (0.86, -1.5), (0.95, -0.5), (1.06, 0), (1.14, 0.5), (np.inf, 1))
# the first rows are the fine lines of its mouth
MOUTH = 7
# these rows of their bellies come twice: the raider's fist ends behind the mouth, two rows higher than painted
TWICE = (24, 32)
# the left side of the great one is turned away from the evening, and a raider stands before it: (column of its middle, row the
# belly begins at, half its width), and from which share of that half on it has no lighter tone than this
BELLY = (17, 8, 17)
AWAY = ((0.2, 5), (0.31, 4.5), (0.42, 4), (0.52, 3.5), (0.62, 3), (0.74, 2.5), (0.86, 2))


def turned_away(tone):
    middle, first, half = BELLY
    out, (rows, columns) = tone.copy(), np.mgrid[:len(tone), :tone.shape[1]]
    # its shadow goes round it: the farther down, the nearer it comes to its middle
    share = (middle - columns) / half + np.abs(rows - len(tone) * 0.45) / len(tone) * 0.6
    for from_there, lightest in AWAY:
        beyond = (rows >= first) & (columns < middle) & (share >= from_there)
        out[beyond] = np.minimum(out, lightest)[beyond]

    return out


def in_clay(tone):
    ramp, tone = np.array(CLAY, float), np.clip(np.round(tone * 2) / 2, 0, len(CLAY) - 1)

    return (ramp[np.floor(tone).astype(int)] + ramp[np.ceil(tone).astype(int)]) / 2


def jars():
    out = keyed('gal-landing-parts', JARS)
    own, light = solid(out), out[..., :3] @ LUMA
    body = middle_round(light, own, 1)
    grain = np.where(own, light / np.maximum(middle_round(light, own, ROUND_IT), 1), 1)
    marks = np.select([grain < most for most, _more in MARKS], [more for _most, more in MARKS])
    tone = turned_away(np.interp(body, LIGHTS, range(len(CLAY)))) + marks
    tone[:MOUTH] = np.interp(light[:MOUTH], LIGHTS, range(len(CLAY)))
    out[own, :3] = in_clay(tone)[own]

    return np.insert(out, TWICE, out[list(TWICE)], 0)


if __name__ == '__main__':
    kept('hide-jars', jars(), 32, camera=JARS_AT[0], top=JARS_AT[1], sink=1)
