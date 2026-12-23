"""The leaf dapple of the Rubble Field: the sun through the gaps of a crown, thrown on walls and trunks
and on the floor. Every spot is a small round sun a little drawn out along the way that zone's shafts
fall, brightest in its middle; they lie closest and largest in the middle of a group. Four frames, in
which each swells, sinks and shifts by a pixel at a time of its own, so the crown breathes."""
import numpy as np

from bm_fx_shafts import SHAFTS
from bm_fx_tools import lit_by, loop_of

# what each step of a spot adds to a mossy wall: its thin rim, its body, its middle
GOLD = np.array([(0, 0, 0), (19, 16, 4), (41, 36, 13), (67, 60, 25), (88, 79, 38)])
WALL, FLOOR = (80, 50), (96, 11)
# each group: (across, down, how far it reaches to the side and down, how many spots)
ON_WALL = ((26, 18, 21, 13, 19), (56, 33, 18, 12, 16), (62, 9, 11, 6, 6), (12, 41, 8, 5, 4))
ON_FLOOR = ((20, 5, 16, 2.2, 8), (52, 5.5, 15, 2.2, 8), (81, 5, 11, 2, 6))


def spots(groups, random):
    """Every sun of the groups: where, half its size, how bright, and its own time in the wind."""
    for middle, row, wide, tall, count in groups:
        for i in range(count):
            turn, far = i * 2.4 + random.uniform(-0.35, 0.35), np.sqrt((i + 0.3) / count)
            place = (middle + np.cos(turn) * far * wide, row + np.sin(turn) * far * tall)
            half, bright = random.uniform(2.2, 3.3) * (1.12 - 0.5 * far), random.uniform(0.8, 1) * (1.05 - 0.3 * far)
            yield place, half, bright, random.uniform(0, 2 * np.pi)


def sun(size, place, half, stretch):
    """How near its middle each pixel of one sun is, 1 there and 0 at its rim."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    lean = SHAFTS['field']['lean'] if stretch[1] >= 1 else 0
    down = (y - place[1]) / stretch[1]
    across = (x - place[0] - lean * (y - place[1])) / stretch[0]

    return np.clip(1 - np.hypot(across, down) / half, 0, 1)


def crown(size, groups, seed, flat):
    """The dapple at any moment of its loop. On the floor a sun is seen edge on, wide and low."""
    every = list(spots(groups, np.random.default_rng(seed)))
    stretch = (1.75, 0.5) if flat else (1, 1.22)

    def at(phase):
        cover = np.zeros(size[::-1])
        for (across, row), half, bright, time in every:
            breath = np.sin(phase + time)
            moved = (across + 0.7 * np.cos(phase + time), row + (0 if flat else 0.4 * breath))
            deep = sun(size, moved, half * (1 + 0.13 * breath), stretch)
            cover = np.maximum(cover, np.clip(deep * 2.1, 0, 1) * bright * (1 + 0.06 * breath))

        return lit_by(np.clip(cover, 0, 1), GOLD, seam=2.2)

    return at


def pictures():
    return {
        'dapple-wall': loop_of(4, crown(WALL, ON_WALL, 5, False)),
        'dapple-floor': loop_of(4, crown(FLOOR, ON_FLOOR, 8, True)),
    }
