"""The air of the flood year, drawn as it is in a few steps of alpha.

    mist-0, mist-1        384 x 34: low banks over the water with torn tops and thin feet, their
                          ends clear, so one may stand alone or drift
    spray-0..3            64 x 36: the cloud at a fall's foot
    /rain-curtain         768 x 216: rain seen far off in uneven veils, leaning the storm's way (from
                          the left: down and to the RIGHT); tiles sideways, thins out to nothing
"""
import numpy as np

from pd_fx_tools import FRAMES, veil, wavy

MIST = (206, 212, 204)
# far rain is a mid slate: a grey veil on a pale sky, a pale one on a dark cloud
RAIN = (138, 153, 162)
STREAK = (206, 215, 216)
SPRAY = (232, 228, 210)
# columns a streak moves to the right for every row it falls, as the game's own rain does
LEAN = 1 / 3


def smoothed(share):
    return share * share * (3 - 2 * share)


def bank(width, height, seed, ends=0):
    """Level rags of mist: thick low down, torn along the top, clear at its very foot."""
    shape = (height, width)
    down = (np.arange(height) / (height - 1))[:, None]
    rags = 0.5 * wavy(shape, 56, 7, seed) + 0.34 * wavy(shape, 24, 3.4, seed + 1) + 0.2 * wavy(shape, 11, 2, seed + 2)
    lie = np.interp(down, [0, 0.3, 0.68, 0.86, 1], [-0.62, -0.06, 0.4, 0.3, -0.3])
    share = smoothed(np.clip(lie + rags * 0.95 + 0.1, 0, 1))
    if ends:
        columns = np.arange(width)
        share = share * np.clip(np.minimum(columns, width - 1 - columns) / ends, 0, 1)[None, :]

    return share


def spray(frame, width=64, height=36):
    """It boils up and thins: torn rags inside a low dome, the rags climbing a little each frame."""
    ys, xs = np.mgrid[0:height, 0:width]
    up = 1 - ys / (height - 1)
    aside = np.abs(xs - (width - 1) / 2) / (width / 2)
    dome = np.clip(1 - (aside / (0.95 - 0.3 * up)) ** 2 - up**1.6 * 0.95, 0, 1)
    rags = wavy((height * 2, width), 10, 6, 86) + 0.6 * wavy((height * 2, width), 5, 3.4, 87)
    rags = np.roll(rags, -frame * height * 2 // FRAMES, axis=0)[:height]
    share = dome * np.clip(0.52 + rags * 0.62, 0, 1) * np.clip(up * 9 + 0.4, 0, 1)

    return veil(np.clip(share, 0, 1), SPRAY, levels=5, peak=0.62)


def leaning(shape, across, down, seed):
    """Noise drawn out along the rain's slant, tiling sideways."""
    height, width = shape
    field = wavy(shape, across, down, seed)
    shift = np.round(np.arange(height) * LEAN).astype(int)

    return np.stack([np.roll(field[row], shift[row]) for row in range(height)])


def curtain(width=768, height=216, seed=88):
    """Broad veils of uneven weight with gaps between, ragged below, and the fine streaks in them."""
    shape = (height, width)
    down = (np.arange(height) / (height - 1))[:, None]
    veils = 0.72 * leaning(shape, 72, 420, seed) + 0.36 * leaning(shape, 26, 300, seed + 1)
    foot = np.clip((1.0 + 0.16 * leaning(shape, 18, 200, seed + 3) - down) / 0.34, 0, 1)
    head = np.clip(0.35 + down / 0.2, 0, 1)
    share = np.clip(0.42 + veils * 0.62, 0, 1) * head * foot
    streaks = np.clip((leaning(shape, 1.6, 34, seed + 2) - 0.72) * 2, 0, 1) * np.sqrt(share)

    return smoothed(np.clip(share, 0, 1)), streaks


def leading_edge(width=512, height=216):
    """The curtain's front as it comes in from the left: thick there, single streaks at the right."""
    share, streaks = curtain(width, height, 98)
    columns = np.arange(width)[None, :] - np.arange(height)[:, None] * LEAN
    rag = 40 * leaning((height, width), 14, 260, 99)
    fade = smoothed(np.clip((width * 0.62 + rag - columns) / (width * 0.42), 0, 1))
    ends = np.clip((width - 1 - np.arange(width)) / 24, 0, 1)

    return share * fade * ends, streaks * np.sqrt(fade) * ends


def rain(share, streaks):
    out = veil(share, RAIN, levels=9, peak=0.66)
    out.alpha_composite(veil(streaks, STREAK, levels=4, peak=0.46))

    return out


def build():
    out = {
        'mist-0': veil(bank(384, 34, 82, 64), MIST, peak=0.6, stretch=2),
        'mist-1': veil(bank(384, 34, 92, 64), MIST, peak=0.6, stretch=2),
        '/rain-curtain': rain(*curtain()),
    }
    for frame in range(FRAMES):
        out[f'spray-{frame}'] = spray(frame)

    return out
