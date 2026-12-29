"""The clear sheets of the Riverbank's own water (`flood: { look: 'river' }`): next to nothing on what lies
just under the line, then the river's jade, then a deep teal that swallows the foot of the picture, each
step with one broken edge. Run it after pb_air_water.py, which lays plain sheets under these names.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_water.py
"""
import numpy as np

from pb_air_tools import picture
from pb_air_water import HEIGHT, WIDTH, loose, ragged, rays

# each step: where it ends in rows under the line, its colour, how much of what is under it it hides
SHORE = ((4, (164, 180, 116), 0.10), (8, (112, 148, 104), 0.34), (13, (62, 112, 92), 0.58), (18, (34, 82, 78), 0.76), (99, (20, 58, 60), 0.88))
DEPTH = ((6, (164, 180, 116), 0.10), (13, (112, 148, 104), 0.32), (22, (62, 112, 92), 0.54), (34, (34, 82, 78), 0.72), (199, (20, 58, 60), 0.86))
SUN = (240, 232, 160)


def sheet(steps, seed):
    index = np.zeros((HEIGHT, WIDTH), int)
    for i, (end, _, _) in enumerate(steps[:-1]):
        away = np.arange(HEIGHT)[:, None] - ragged(end, seed + 17 * i)
        below = (away >= 0) & ~loose(seed + 70 + i, away, (1, 3))
        index[below | loose(seed + 80 + i, away, (-3, -1))] = i + 1

    colours = np.array([colour for _, colour, _ in steps], float)[index]
    shares = np.array([share for *_, share in steps])[index]
    light = rays(seed + 5) * 0.1
    whole = 1 - (1 - shares) * (1 - light)
    mixed = (colours * (shares * (1 - light))[..., None] + np.array(SUN) * light[..., None]) / whole[..., None]

    return picture(np.dstack([mixed, whole * 255]))


if __name__ == '__main__':
    from pb_art import save

    save(sheet(SHORE, 911), 'fx/river-clear-shore-0.png')
    save(sheet(DEPTH, 947), 'fx/river-clear-depth-0.png')
