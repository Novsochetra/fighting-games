"""Small things that move in the Cave's air and on its water: moths round the squeeze's lamp, the
thread of incense out of the cell, and each light's broken image on the flood under it."""
import numpy as np

from pd_fx_tools import glow
from pd_hill_kit import picture_of
from pd_kit_matter import noise, ramp

MOTH = ramp('#4a3c30', '#8c7656', '#d8c08c')
SMOKE = np.array([196, 190, 186])
# a fire's smoke is dark against its glow and pale over it
SOOTY = np.array([84, 66, 62])


def moths(frame, frames=12):
    """Three moths on loops of their own, wings open on one beat and shut on the next."""
    out = np.zeros((34, 40, 4))
    for i, (wide, tall, lag, turns) in enumerate(((13, 8, 0.0, 1), (9, 12, 0.37, -1), (16, 6, 0.7, 2))):
        turn = (frame / frames * turns + lag) * 2 * np.pi
        x = int(round(19 + np.cos(turn) * wide + np.sin(turn * 2) * 2))
        y = int(round(16 + np.sin(turn) * tall + np.cos(turn * 3)))
        out[y, x] = (*MOTH[1], 255)
        if (frame + i) % 2:
            out[y - 1, x - 1] = out[y - 1, x + 1] = (*MOTH[2], 230)
        else:
            out[y - 1, x] = (*MOTH[2], 230)

    return picture_of(out)


def incense(frame, frames=8):
    """One thread, straight where it leaves the bowl, curling as it climbs, gone before the lintel."""
    height, width = 32, 22
    out = np.zeros((height, width, 4))
    for up in range(height):
        share = up / height
        phase = share * 7.5 - frame / frames * 2 * np.pi
        x = 9 + np.sin(phase) * share * 4.6 + share * 3
        strength = 128 * (1 - share) ** 0.7 * (0.55 + 0.45 * np.sin(phase * 1.7 + 0.6) ** 2)
        for column, part in ((int(np.floor(x)), 1 - x % 1), (int(np.floor(x)) + 1, x % 1)):
            out[height - 1 - up, column] = (*SMOKE, strength * (0.35 + 0.65 * part))

    return picture_of(out)


# how a puff goes, by its share of the way: its column and row on the canvas, half its width, how dense it is
RISE = [(0, 8, 70, 1.2, 0), (0.1, 8, 64, 2.8, 0.8), (0.3, 9, 53, 3.8, 1), (0.5, 15, 43, 4.8, 0.86),
        (0.66, 27, 37, 5.8, 0.66), (0.82, 43, 29, 7.4, 0.4), (1, 58, 16, 9, 0)]
PUFFS = 9


def smoke(frame, frames=12):
    """The raiders' fire's breath: soft puffs that go up nearly straight, turn over as they grow, and lie out
    to the crack's draught, under the drapery and round its end. Lower than any light in the cave."""
    height, width = 74, 74
    y, x = np.mgrid[0:height, 0:width]
    share = np.zeros((height, width))
    turning = noise((128, 128), (5, 4), 235)
    for puff in range(PUFFS):
        way = (puff + frame / frames) / PUFFS
        middle, row, half, dense = (np.interp(way, *zip(*[(step[0], step[part]) for step in RISE])) for part in (1, 2, 3, 4))
        middle += np.sin(way * 9 + puff * 0.4) * 1.4
        flat = 1 + max(way - 0.6, 0) * 2.2
        for lobe, reach, big in ((0.0, 0.0, 1.0), (2.1, 0.7, 0.7), (4.4, 0.75, 0.62)):
            turn = lobe + way * 5 + puff
            away = np.hypot(x - middle - np.cos(turn) * half * reach, (y - row - np.sin(turn) * half * reach / flat) * flat) / (half * big)
            away += turning[(y + puff * 21) % 128, (x + puff * 37) % 128] * 0.34
            share = np.maximum(share, np.clip((1 - away) * 2.2, 0, 1) * dense)
    level = np.ceil(share * 4) / 4
    pale = np.clip((60 - y) / 34, 0, 0.8)[..., None]

    return picture_of(np.dstack([SOOTY + (SMOKE * 0.86 - SOOTY) * pale, level * 124]))


def gleam(size, colour, frame, seed, strength=0.8, dashes=5):
    """A light's image on moving water: short level dashes one under the other, each shorter, fainter
    and further off its line than the one over it, none of them where it was a beat ago."""
    width, height = size
    share = np.zeros((height, width))
    random = np.random.default_rng(seed * 10 + frame)
    rows = np.cumsum([1] + [2 + i // 2 + int(random.integers(0, 2)) for i in range(dashes - 1)])
    for i, row in enumerate(rows):
        if row >= height - 1:
            break

        half = (width / 2 - 2) * (1 - i / dashes * 0.55) * random.uniform(0.55, 1)
        middle = width / 2 + random.uniform(-1, 1) * (0.6 + i * 0.7)
        across = np.abs(np.arange(width) + 0.5 - middle) / half
        level = np.clip((1 - across) * 2.4, 0, 1) * (1 - i / (dashes + 1.5))
        share[row] = np.maximum(share[row], level)
        share[row + 1] = np.maximum(share[row + 1], level * 0.45 * (across < 0.6))

    return glow(share, colour, strength)


def patch(frame):
    """The day where it lies on the lake under the chimney: many short pale dashes, thickest in the
    middle, sliding a little to and fro."""
    width, height = 84, 22
    share = np.zeros((height, width))
    field = np.vstack([noise((width, 8), (6 + row * 0.3, 8), 231 + row * 3 + frame % 2)[0] for row in range(height)])
    x = np.arange(width)
    for row in range(height):
        slid = np.roll(field[row], (frame if row % 2 else -frame) + (1 if frame == 3 else 0))
        edge = np.clip(1.15 - np.abs(x - width / 2 - (row - 8) * 0.5) / (width / 2 - row * 0.9), 0, 1)
        share[row] = np.where(slid > 0.24, edge * (1 - row / height) ** 0.7, 0)

    return glow(share, (186, 208, 212), 0.62)
