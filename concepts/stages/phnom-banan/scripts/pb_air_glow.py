"""Phnom Banan's light: the nets and glints on its water (the engine's caustics and glints), shafts,
dapples of leaf light, lamp halos and pools, dust in the beams, thin smoke and the mist at the deep's
fall. Taken over from Neak Pean's np_water_light.py and np_air_light.py, in our own colours; soft light
is laid in a few flat steps and never dithered. Added onto the picture ('lighter') but for smoke and mist.

    caustics-0..7 256x64, caustics-bed-0..7 256x6, glints-0..3 512x24 (straw), glints-pale-0..3 (mint)
"""
import numpy as np

from pb_air_tools import FRAMES, glow, inked, looped, picture, stepped, toned

NET = (256, 64)
NET_FRAMES = 8
CAST = (182, 204, 134)

GOLD = (255, 214, 128)
MINT = (176, 240, 214)
COLD = (156, 204, 236)
EVENING = (255, 172, 88)
AMBER = (255, 170, 72)
HONEY = (244, 196, 110)
AQUA = (120, 232, 226)


def threads(turn, seed, size, grain):
    """Thin wandering threads of light where a slow noise crosses nought, kept only in patches, so
    they never close into a mesh. They tile both ways and are back where they began after a turn."""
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
    fade = np.array([0.42, 0.74, 0.56, 0.36, 0.22, 0.1])[:, None]

    return lit(rows * fade)


def glitter(frame, tones, seed, width=512, height=24):
    """Points and short dashes of sun in patches, thick under the far edge and few below."""
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    patch = looped((1, width), 74, 1, seed + 1, 0)[0]
    placed = 0
    while placed < 230:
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


STRAW_GLINTS = [(250, 232, 160), (196, 172, 92), (104, 94, 46)]
MINT_GLINTS = [(196, 232, 214), (108, 164, 152), (52, 90, 90)]


def shaft(colour, top, foot, height, slope, peak, seed=1):
    """A beam falling to the right, broad at the foot: a soft body with brighter rays in it, each
    going out in ragged steps on rows of its own, so it has no hard outline and no hard end."""
    width = int(top + slope * height + foot) + 2
    y = np.arange(height)[:, None].astype(float)
    x = np.arange(width)[None, :] + 0.5
    wide = top + (foot - top) * y / height
    across = (x - slope * y) / wide
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width))
    cuts = np.concatenate([[0.06], 0.06 + np.cumsum(rng.uniform(0.14, 0.24, 4)), [0.94]])
    rays = [(left, right, 0.5, rng.uniform(0.66, 1)) for left, right in zip(cuts, cuts[1:])]
    first, second = rng.uniform(0.14, 0.34), rng.uniform(0.5, 0.72)
    rays += [(first, first + 0.17, 0.32, 0.98), (second, second + 0.1, 0.22, 0.86), (0.0, 1.0, 0.16, 0.7)]
    for left, right, tone, reach in rays:
        ends = height * reach * (1 - 0.13 * np.arange(4) - rng.uniform(0, 0.08, 4))
        share = sum((y < end).astype(float) for end in ends) / 4
        out += ((across >= left) & (across < right)) * tone * share * np.where(y < height * 0.06, 0.45, 1)

    return toned(colour, np.clip(out, 0, 1) * peak * 255)


def dapples(frame, seed, width=72, height=10, colour=(255, 214, 118)):
    """Spots of low sun through leaves: flat ellipses that slide a pixel to and fro and fade by turns."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    out = np.zeros((height, width))
    for i in range(9):
        cx = 8 + (width - 16) * (i + rng.uniform(0.1, 0.9)) / 9
        cy, rx = rng.uniform(2, height - 3), rng.uniform(2.5, 8)
        when = rng.random()
        swing = np.sin(2 * np.pi * (frame / 8 + when))
        away = ((x - cx - 1.7 * swing) / rx) ** 2 + ((y - cy) / (rx * 0.38)) ** 2
        out = np.maximum(out, np.clip(1.5 - away, 0, 1) * (0.7 + 0.3 * swing))

    return glow(colour, out, 0.5, steps=3)


def cells(frame, seed, size, cell, stretch):
    """The bright net water throws: the joins between drifting cells, each cell's middle going round
    a little circle, so the loop has no jump."""
    width, height = size
    rng = np.random.default_rng(seed)
    across, down = max(2, width // cell), max(2, round(height * stretch / cell))
    spots = np.array([((i + rng.uniform(0.15, 0.85)) * width / across, (j + rng.uniform(0.15, 0.85)) * height / down,
                       rng.uniform(0, 2 * np.pi)) for i in range(across) for j in range(down)])
    turn = 2 * np.pi * frame / 8 + spots[:, 2]
    y, x = np.mgrid[0:height, 0:width]
    dx = x[..., None] - (spots[:, 0] + cell * 0.16 * np.cos(turn))
    dy = y[..., None] - (spots[:, 1] + cell * 0.1 * np.sin(turn))
    dx = (dx + width / 2) % width - width / 2
    far = np.sort(np.hypot(dx, dy * stretch), axis=-1)

    return np.clip(1.5 - (far[..., 1] - far[..., 0]), 0, 1)


def roof_caustics(frame, seed, width=96, height=40, peak=0.34):
    """A basin's light thrown up on the rock over it: a moving net, strongest in the middle and low,
    gone at every edge."""
    lines = cells(frame, seed, (128, 64), 15, 1.7)[:height, :width]
    y, x = np.mgrid[0:height, 0:width]
    away = ((x - width / 2) / (width / 2)) ** 2 + ((y - height * 0.6) / (height * 0.62)) ** 2
    fade = np.clip(1 - away, 0, 1) ** 0.7

    return glow((150, 236, 206), lines * fade, peak, steps=3)


def halo(size, colour=AMBER, peak=0.5):
    y, x = np.mgrid[0:size, 0:size]
    away = np.hypot(x - (size - 1) / 2, y - (size - 1) / 2) / (size / 2)

    return glow(colour, np.clip(1 - away, 0, 1) ** 1.2 * 1.25, peak, steps=4)


def floor_pool(width, height=9, colour=AMBER, peak=0.4):
    y, x = np.mgrid[0:height, 0:width]
    away = np.hypot((x - (width - 1) / 2) / (width / 2), (y - (height - 1) / 2) / (height / 2))

    return glow(colour, np.clip(1 - away, 0, 1) * 1.6, peak, steps=3)


def smoke(frame, width=13, height=64, frames=8):
    """A thin thread of smoke going straight up: it wavers a pixel, breaks and thins out."""
    out = np.zeros((height, width))
    for row in range(height):
        up = 1 - row / (height - 1)
        sway = np.sin(2 * np.pi * (row / 19 + frame / frames)) * (0.3 + 2.6 * up)
        at = int(round(width / 2 - 0.5 + sway))
        broken = 0.5 + 0.5 * np.sin(2 * np.pi * (row / 12 + frame / frames))
        strength = (1 - up) * 0.3 + 0.72 - up * 0.56 - (broken < 0.28) * up
        out[row, max(0, at):min(width, at + 1 + (0.35 < up < 0.85))] = max(0, strength)

    return toned((214, 208, 190), stepped(out, 4) * 175)


def mist(frame, width=96, height=28, frames=8, seed=5):
    """A low cloud of spray where a fall lands underground: round puffs that rise and thin by turns,
    in two flat tones, its foot level."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    out = np.zeros((height, width))
    for i in range(16):
        side = (i + 0.5) / 16 * 2 - 1 + rng.uniform(-0.08, 0.08)
        life = (frame / frames + rng.random()) % 1
        cx = width / 2 + side * width * 0.4 + side * life * 7
        cy = height - 4 - life * (10 + 9 * (1 - abs(side)))
        radius = (3 + 5 * np.sin(np.pi * life)) * (1.1 - 0.5 * abs(side))
        away = ((x - cx) / (radius * 1.7)) ** 2 + ((y - cy) / radius) ** 2
        out = np.maximum(out, (away < 1) * (0.35 + 0.65 * np.sin(np.pi * life)) * (1 - 0.4 * life))

    out[-3:] = np.maximum(out[-3:], (np.abs(x[-3:] - width / 2) < width * 0.42) * 0.6)

    return toned((214, 236, 240), stepped(out, 3) * 108)


def build():
    out = {
        'air-shaft-gold': shaft(GOLD, 22, 50, 172, 0.48, 0.26),
        'air-shaft-gold-thin': shaft(GOLD, 8, 18, 150, 0.48, 0.30, seed=4),
        'air-shaft-mouth': shaft(GOLD, 30, 92, 150, 0.62, 0.30, seed=12),
        'air-shaft-mint': shaft(MINT, 36, 62, 176, 0.36, 0.26, seed=3),
        'air-shaft-mint-thin': shaft(MINT, 12, 24, 150, 0.36, 0.30, seed=8),
        'air-shaft-cold': shaft(COLD, 26, 52, 190, 0.22, 0.26, seed=5),
        'air-shaft-cold-thin': shaft(COLD, 8, 16, 170, 0.22, 0.30, seed=9),
        'air-ray-evening': shaft(EVENING, 6, 14, 56, 2.4, 0.22, seed=14),
        'air-ray-evening-long': shaft(EVENING, 9, 24, 80, 2.4, 0.20, seed=17),
        'air-halo': halo(28),
        'air-halo-big': halo(48, peak=0.36),
        'air-halo-cold': halo(40, COLD, 0.34),
        'air-halo-aqua': halo(30, AQUA, 0.38),
        'air-halo-honey': halo(30, HONEY, 0.38),
        'air-pool': floor_pool(44),
        'air-pool-wide': floor_pool(72, 11),
        'air-pool-cold': floor_pool(64, 11, COLD, 0.3),
        'air-mote': inked(['a'], {'a': (255, 232, 170, 200)}),
        'air-mote-mint': inked(['a'], {'a': (206, 250, 226, 190)}),
        'air-mote-cold': inked(['a'], {'a': (196, 226, 248, 180)}),
    }
    for frame in range(NET_FRAMES):
        out[f'caustics-{frame}'] = net(frame)
        out[f'caustics-bed-{frame}'] = bed(frame)
        out[f'air-smoke-{frame}'] = smoke(frame)
        out[f'air-mist-{frame}'] = mist(frame)
        out[f'air-dapple-a-{frame}'] = dapples(frame, 31)
        out[f'air-dapple-b-{frame}'] = dapples(frame, 57)
        out[f'air-caustroof-{frame}'] = roof_caustics(frame, 61)

    for frame in range(FRAMES):
        out[f'glints-{frame}'] = glitter(frame, STRAW_GLINTS, 101)
        out[f'glints-pale-{frame}'] = glitter(frame, MINT_GLINTS, 102)

    return out
