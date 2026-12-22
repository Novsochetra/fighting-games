"""Weathered timber: the grain of boards, round posts and beams."""
import numpy as np

from pd_kit_matter import noise


def grained(tones, field, seed):
    """Upright grain, checks that open along it, and a knot in a few boards."""
    size = tones.shape[::-1]
    out = tones + noise(size, (1.6, 16), seed) * 0.75 + noise(size, (3, 40), seed + 1) * 0.4
    split = noise(size, (1.4, 11), seed + 2)
    out[(split > 0.72) & (field['gap'] > 1)] -= 1.0
    out[field['gap'] < 0.5] = tones[field['gap'] < 0.5]

    inside = np.argwhere((field['gap'] > 2) & (np.abs(field['place'][..., 0]) < 0.4))
    random = np.random.default_rng(seed)
    for y, x in inside[random.choice(len(inside), 18, replace=False)]:
        for dy, dx, tone in ((0, 0, 0.6), (-1, 0, 1.4), (1, 0, 3.2), (0, -1, 1.5), (0, 1, 1.5)):
            out[(y + dy) % size[1], (x + dx) % size[0]] = tone
        if random.random() < 0.7:
            out[(y - 3) % size[1], x] -= 0.6

    return out


def post(tall, wide, seed, base):
    """An upright log: a bright line left of its middle, dark on its right, its grain wrapped."""
    across = (np.arange(wide) + 0.5) / wide * 2 - 1
    round_ = np.interp(across, (-1, -0.75, -0.35, 0.2, 0.7, 1), (-0.9, 0.5, 1.5, 0.2, -1.1, -2.2))
    grain = noise((16, tall), (1.6, 8), seed)[:, :wide] * 0.65

    out = base + round_[None] + grain
    out[:, -1] = np.minimum(out[:, -1], 0.7)

    return out


def log(wide, tall, seed, base):
    """A level beam seen along its side: lit along its back, dark along its foot."""
    down = (np.arange(tall) + 0.5) / tall * 2 - 1
    round_ = np.interp(down, (-1, -0.6, 0, 0.6, 1), (0.9, 1.3, 0.1, -1.2, -2.6))
    grain = noise((max(wide, 16), 16), (12, 1.6), seed)[:tall, :wide] * 0.4

    return np.maximum(base + round_[:, None] + grain, 1)
