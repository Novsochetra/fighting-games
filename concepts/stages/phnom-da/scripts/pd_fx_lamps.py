"""The light of flames and lamps, to be added onto the picture (`lighter`). Every one fades out to
nothing over soft, patternless steps: no disc, no square, no rim.

    halo-candle, -lamp, -torch, -fire   26, 46, 64 and 92 across, round
    pool-lamp, -torch, -fire            64 x 11, 84 x 14, 116 x 19: light lying on a wet floor, in
                                        level streaks; the middle row on the walk line
    reflect-lamp-0..3, -torch-0..3      17 x 26 and 27 x 40: a flame's light broken on the flood,
                                        from the waterline down
    /glow-halo                          the disc the game breathes on every `lit` piece, 48
"""
import numpy as np

from pd_fx_tools import FRAMES, TURN, glow, long_runs, wavy

LAMP = (255, 186, 96)
CANDLE = (255, 204, 128)
TORCH = (255, 160, 72)
FIRE = (255, 138, 58)


def round_light(size, power=2.0, core=0.22):
    """Strongest in a small core, then a long soft skirt that reaches nothing before the edge."""
    ys, xs = np.mgrid[0:size, 0:size]
    middle = (size - 1) / 2
    away = np.hypot(xs - middle, ys - middle) / (size / 2)
    skirt = np.clip(1 - away, 0, 1) ** power

    return skirt * 0.76 + 0.24 * np.exp(-((away / core) ** 2))


def level_light(width, height, seed, power=1.5):
    """Light on a wet floor: an oval that breaks into level streaks toward its ends."""
    ys, xs = np.mgrid[0:height, 0:width]
    middle_x, middle_y = (width - 1) / 2, (height - 1) / 2
    away = np.hypot((xs - middle_x) / (width / 2), (ys - middle_y) / (height / 2))
    streaks = 1 + 0.42 * wavy((height, width), 12, 1, seed)

    return np.clip(np.clip(1 - away, 0, 1) ** power * streaks, 0, 1)


def broken(width, height, frame, seed, colour, peak):
    """A light's reflection: level dashes under each other, wide at the line, loose further down."""
    rng = np.random.default_rng(seed)
    share = np.zeros((height, width))
    for row in range(height):
        down = row / height
        if rng.random() < 0.18 + 0.4 * down:
            continue

        half = width / 2 * (0.42 + 0.4 * np.sin(np.pi * min(down * 1.5 + 0.1, 1))) * rng.uniform(0.45, 1) * (1 - 0.55 * down)
        half *= 1 + 0.22 * np.sin(TURN * frame + row * 1.9)
        shift = np.sin(TURN * frame + row * 1.3) * (0.5 + 1.4 * down) + rng.normal(0, 0.8 * down)
        columns = np.arange(width)
        near = np.clip(1 - (np.abs(columns - (width - 1) / 2 - shift) / max(half, 1)) ** 2, 0, 1)
        share[row] = np.where(near > 0, 0.45 + 0.55 * near, 0) * (1 - down) ** 0.9

    share[~long_runs(share > 0, 2)] = 0

    return glow(share, colour, peak, levels=5)


def build():
    out = {
        'halo-candle': glow(round_light(26, 1.9), CANDLE, 0.6),
        'halo-lamp': glow(round_light(46, 2.1), LAMP, 0.66),
        'halo-torch': glow(round_light(64, 2.1), TORCH, 0.7),
        'halo-fire': glow(round_light(92, 2.1), FIRE, 0.74),
        'pool-lamp': glow(level_light(64, 11, 11), LAMP, 0.62),
        'pool-torch': glow(level_light(84, 14, 12), TORCH, 0.66),
        'pool-fire': glow(level_light(116, 19, 13), FIRE, 0.7),
        '/glow-halo': glow(round_light(48, 2.0), LAMP, 0.6),
    }
    for frame in range(FRAMES):
        out[f'reflect-lamp-{frame}'] = broken(17, 26, frame, 21, LAMP, 0.7)
        out[f'reflect-torch-{frame}'] = broken(27, 40, frame, 22, TORCH, 0.75)

    return out


__all__ = ['build', 'broken', 'round_light', 'level_light', 'picture', 'stepped']
