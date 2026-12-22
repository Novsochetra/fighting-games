"""Light that the water throws and carries, to be added onto the picture (`lighter`).

    water-light-band-0..3   160 x 22: the flood's light wavering under a deck or along a beam; the
                            four laid on one spot with one `pulse` melt into each other
"""
import numpy as np

from pd_fx_tools import FRAMES, TURN, glow, long_runs, wavy

STRAW_LIGHT = (232, 222, 176)


def folds(shape, frame, seed, waves):
    """Light bent by a moving surface onto a wall: where rays crowd it is bright. The waves come
    back after four frames. Drawn out level, so it is seen as light off water, not as a net."""
    rng = np.random.default_rng(seed)
    height, width = shape
    fine = 6
    ys, xs = np.mgrid[0 : height * fine, 0 : width * fine] / fine
    move_x, move_y = np.zeros(xs.shape), np.zeros(xs.shape)
    for i in range(8):
        long, aim, turn = rng.uniform(*waves), rng.normal(np.pi / 2, 0.55), rng.uniform(0, 2 * np.pi)
        kx, ky = 2 * np.pi * np.cos(aim) / long / 2.6, 2 * np.pi * np.sin(aim) / long
        phase = kx * xs + ky * ys + turn + TURN * frame * (1 if i % 2 else -1)
        move_x += np.cos(phase) * kx * waves[1] * 0.36
        move_y += np.cos(phase) * ky * waves[1] * 0.2

    edges = ((0, height), (0, width))
    crowd = np.histogram2d((ys + move_y).ravel(), (xs + move_x).ravel(), bins=shape, range=edges)[0] / fine**2
    smooth = (np.roll(crowd, 1, 1) + crowd * 2 + np.roll(crowd, -1, 1)) / 4

    return np.clip((smooth - 1.0) / 1.7, 0, 1) ** 0.75


def water_light(shape, frame, seed, waves):
    height, width = shape
    ys, xs = np.mgrid[0:height, 0:width]
    away = np.hypot((xs - (width - 1) / 2) / (width / 2), (ys - (height - 1) / 2) / (height / 2))
    torn = np.clip(0.8 + 0.4 * wavy(shape, 20, 9, seed + 9), 0, 1)
    share = folds(shape, frame, seed, waves) * np.clip((1 - away) * 2.4, 0, 1) * torn
    share[~long_runs(share > 0.1, 3)] = 0

    return glow(share, STRAW_LIGHT, 0.62, levels=5)


def build():
    out = {}
    for frame in range(FRAMES):
        out[f'water-light-band-{frame}'] = water_light((22, 160), frame, 63, (7, 17))

    return out
