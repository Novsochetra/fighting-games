"""Her light far off: a small pale jade flame that drifts to the right and streams out behind itself, or
waits like a lamp somebody left, one thread of light hanging under it; its halo and the pool it lays on
the floor. Four frames a loop. The tail never comes apart from it, or that would read as a second one.

All of it is added onto the dusk she brings along, so the steps are what turns that dusk into her pale
jade: her own inks added there would only make white, and a blue wall takes less blue than red. The game
lays her heart `HEART` columns from the end she goes to, or `REACH` across and `HEART` down as she waits.
"""
import numpy as np

from bm_fx_lamps import hollow
from bm_fx_strokes import stroke
from bm_fx_tools import lit_by, loop_of, on_grid, rough

FRAMES = 4
REACH, HEART = 11, 8
STEPS = np.array([(0, 0, 0), (7, 24, 14), (17, 50, 29), (36, 80, 44), (84, 118, 70), (138, 150, 98), (240, 250, 216)])
HAZE = np.array([(0, 0, 0), (4, 13, 9), (9, 27, 18), (15, 42, 28), (22, 60, 41)])
POOL = np.vstack([HAZE, [(34, 84, 58)]])
# how long the light streams out, the strands of it (where along it each leaves, which way it bears, how
# long, how thick, how bright), and which way the flame's point lies: behind it as it flies, over it as
# it waits; `flame` is how far the point is from the heart, `heart` its white pixels
DRIFTS = dict(long=44, flame=(1, 12), heart=((0, 0), (0, -1), (-1, 0), (-1, -1)),
              strands=((0.0, 0.0, 1.0, 3.3, 0.72), (0.1, -5.2, 0.56, 1.1, 0.5), (0.22, 5.4, 0.54, 1.0, 0.46), (0.46, -4.0, 0.46, 0.7, 0.4)))
WAITS = dict(long=30, flame=(-1, 6.7), heart=((0, 0), (1, 0), (0, -1), (1, -1)),
             strands=((0.0, 0.0, 1.0, 1.5, 0.56), (0.2, -3.8, 0.6, 0.6, 0.36), (0.34, 3.6, 0.5, 0.5, 0.3)))


def tail(phase, look):
    """Threads of light behind the heart: one runs the whole way, the others leave it and curl off."""
    long, size = look['long'], (look['long'] + HEART, 2 * REACH + 1)
    cover = np.zeros(size[::-1])
    for leaves, bears, length, thick, bright in look['strands']:
        along = np.linspace(leaves, min(1, leaves + length), 80)
        away = np.clip((along - leaves) / length, 0, 1)
        sway = (3.4 * np.sin(along * 7.4 - phase) + 1.2 * np.sin(along * 15 - 2 * phase)) * along ** 0.9
        rows = REACH + sway + bears * away ** 0.8
        half = np.maximum(0.42, thick * (1 - away) ** 1.3)
        cover = np.maximum(cover, stroke(size, HEART + along * (long - 5), rows, half, bright * (1 - along) ** 0.42))

    torn = np.roll(rough(long, size[1], (8, 2.6), 12), round(phase / (2 * np.pi) * long), axis=1)
    thread = cover * 0
    thread[:, HEART:] = np.clip(0.85 - torn * 0.6, 0.6, 1)

    return cover * thread


def sparks(phase, cover):
    """Three motes that break off its end, one place further each frame."""
    first, last = HEART + 16, cover.shape[1] - 3
    for i, row in enumerate((-4, 5, 1)):
        back = (phase / (2 * np.pi) + i / 3) % 1
        cover[REACH + round(row * (0.6 + back)), round(first + back * (last - first))] = 0.66 - 0.4 * back

    return cover


def flame(phase, look, size):
    """A small drop of light, round at one end and drawn out to a point that wavers at the other: pale jade
    all through, but for the few white pixels a little off its middle."""
    way, reach = look['flame']
    x, y = np.arange(size[0])[None] - HEART, np.arange(size[1])[:, None] - REACH
    to_point = np.clip(x * way, 0, None) / (reach + 0.4 * np.cos(phase))
    wide = np.abs(y - 1.6 * np.sin(phase) * to_point ** 1.4) / 4.1
    round_end = np.hypot(np.clip(-x * way, 0, None) / 4.1, wide)
    drop = np.where(x * way > 0, 0.45 * np.hypot(wide, to_point) + 0.55 * (wide + to_point), round_end)
    # less of a rim over the point, or it would be cut by the picture's top
    drop = np.where(drop > 1, 1 + (drop - 1) * (1 + 1.8 * to_point), drop)
    cover = np.interp(drop, (0, 0.62, 0.66, 0.98, 1.02, 1.42), (5, 5, 4, 4, 2.7, 0)) / 6
    for across, down in look['heart']:
        cover[REACH + across, HEART + down] = 1

    return cover


def wisp(phase, look):
    """Its cover, the heart at the left and the tail running right."""
    streaming = sparks(phase, tail(phase, look))

    return np.maximum(streaming, flame(phase, look, streaming.shape[::-1]))


def drifting(phase):
    return lit_by(wisp(phase, DRIFTS)[:, ::-1], STEPS, seam=2)


def waiting(phase):
    return lit_by(wisp(phase, WAITS).T, STEPS, seam=2)


def bead(phase):
    """Seen through leaves, or at the far end of a gallery."""
    x, y = on_grid(11, 11)
    far = np.hypot(x, y) - 0.4 * np.cos(phase)

    return lit_by(np.select([far < 1.1, far < 1.8, far < 2.6, far < 5.2], [1, 5 / 6, 4 / 6, 0.46 * (5.2 - far) / 2.6], 0.0), STEPS)


def halo(width):
    x, y = on_grid(width, width)

    return lit_by(hollow(width, width, 5, 1, power=1.35) * np.clip((np.hypot(x, y) + 1) / 5, 0, 1), HAZE)


def pool(width, height):
    x, y = on_grid(width, height)
    far = np.hypot(x / (width / 2), y / (height / 2))

    return lit_by(np.clip((1 - far) / 0.8, 0, 1) ** 1.2, POOL)


def pictures():
    return {
        'her-light': loop_of(FRAMES, drifting),
        'her-wait': loop_of(FRAMES, waiting),
        'her-far': loop_of(FRAMES, bead),
        'her-halo': halo(84),
        'her-halo-small': halo(44),
        'her-pool': pool(86, 13),
    }
