"""Puffs and wisps under the names the game's own air asks for, drawn as they are.

    tide-part-3                40 x 36: a torn rag of spray (a raider's leap out of his cover)
    steam-wisp-0..3            16 x 44: a thread of incense or cooking smoke, its foot in the middle
                               of its last row (`steamWisps`)
"""
import numpy as np

from pd_fx_tools import FRAMES, TURN, veil, wavy

PUFF = (226, 226, 212)
SMOKE = (208, 208, 198)


def puff(seed, torn, width=40, height=36):
    ys, xs = np.mgrid[0:height, 0:width]
    away = np.hypot((xs - (width - 1) / 2) / (width / 2), (ys - (height - 1) / 2) / (height / 2))
    rags = wavy((height, width), 11, 8, seed) + 0.5 * wavy((height, width), 5, 4, seed + 1)

    return veil(np.clip((1 - away) * 1.5 + rags * torn - torn * 0.35, 0, 1) * (away < 0.98), PUFF, levels=5, peak=0.72)


def wisp(frame, width=16, height=44):
    """One thread that leans and curls, wider and thinner as it climbs, and is gone at the top."""
    share = np.zeros((height, width))
    columns = np.arange(width)
    for row in range(height):
        up = 1 - row / (height - 1)
        middle = width / 2 + np.sin(up * 6.2 - TURN * frame) * 3.4 * up**0.8 + np.sin(up * 2.7) * 1.2
        half = 0.8 + 1.9 * up
        share[row] = np.clip(1.15 - np.abs(columns + 0.5 - middle) / half, 0, 1) * (0.85 * (1 - up) ** 0.7 + 0.1 * (up < 0.92))

    return veil(share, SMOKE, levels=5, peak=0.66)


def build():
    return {
        'tide-part-3': puff(124, 0.95),
        **{f'steam-wisp-{frame}': wisp(frame) for frame in range(FRAMES)},
    }
