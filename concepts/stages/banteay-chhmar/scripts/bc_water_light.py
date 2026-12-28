"""Light on and in the water, all of it added onto the game's picture ('lighter'), so black adds
nothing: warm nets on what stands in it, and the sun or a pale sky broken on its face.

    caustics-0..7       256 x 64   on the face of whatever stands in the water, row 0 under the line
    caustics-bed-0..7   256 x 6    along the top of a bed, row 0 just over it
    glints-0..3         512 x 24   the sun broken on the face, gold
    glints-pale-0..3    512 x 24   the same of a pale sky
"""
import numpy as np

from bc_water_tools import FRAMES, looped, picture, wavy

NET = (256, 64)
NET_FRAMES = 8
CAST = (170, 196, 140)


def threads(turn, seed, size, grain):
    """Thin wandering threads of light, broken into short pieces; they tile and come back after a turn."""
    shape = size[::-1]
    across, down = grain
    crossing = np.abs(looped(shape, across, down, seed, turn))
    steep = np.hypot(*np.gradient(looped(shape, across, down, seed, turn))) + 0.02
    thin = np.interp(crossing / steep, [0.3, 0.95], [1, 0])
    patch = np.interp(looped(shape, across * 1.1, down * 1.7, seed + 5, turn), [0.05, 0.5], [0, 1])

    return thin * patch


def lit(strength, cast=CAST, levels=4):
    share = np.ceil(np.clip(strength, 0, 1) * levels - 0.35).clip(0, levels) / levels
    colours = np.array(cast, float) * share[..., None]

    return picture(np.dstack([colours, np.where(share > 0, 255, 0)]))


def net(frame, seed=81):
    lines = threads(frame / NET_FRAMES, seed, NET, (21, 3.4))
    fade = np.interp(np.arange(NET[1]), [0, 4, 10, 26], [0.24, 0.46, 0.3, 0])[:, None]

    return lit(lines * fade)


def bed(frame, seed=91):
    lines = threads(frame / NET_FRAMES, seed, (256, 48), (20, 6))
    rows = np.maximum(lines[6::4], lines[5::4][: len(lines[6::4])])[:6]
    fade = np.array([0.4, 0.72, 0.54, 0.36, 0.22, 0.1])[:, None]

    return lit(rows * fade)


def glitter(frame, tones, seed, width=512, height=24):
    """Points and short dashes of light in patches, thick under the far edge and few below."""
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    patch = wavy((1, width), 74, 1, seed + 1)[0]
    placed = 0
    while placed < 220:
        x, row = int(rng.integers(width)), int(rng.random() ** 1.9 * height)
        when, half = rng.random(), int(rng.integers(0, 4))
        if rng.random() > 0.42 + 0.62 * patch[x]:
            continue

        placed += 1
        shine = max(0, np.cos(2 * np.pi * (frame / FRAMES + when)))
        reach = round(half * shine)
        if shine > 0.2:
            tone = tones[0 if shine > 0.85 and reach else 1 if shine > 0.5 else 2]
            out[row, np.arange(x - reach, x + reach + 1) % width] = (*tone, 255)

    return picture(out)


GOLD = [(232, 200, 120), (180, 140, 66), (104, 80, 36)]
PALE = [(204, 210, 176), (128, 146, 120), (66, 84, 70)]


def build():
    out = {}
    for frame in range(NET_FRAMES):
        out[f'caustics-{frame}'] = net(frame)
        out[f'caustics-bed-{frame}'] = bed(frame)

    for frame in range(FRAMES):
        out[f'glints-{frame}'] = glitter(frame, GOLD, 101)
        out[f'glints-pale-{frame}'] = glitter(frame, PALE, 102)

    return out
