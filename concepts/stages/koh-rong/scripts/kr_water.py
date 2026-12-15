"""The Hill's gully fall, drawn at the game's pixel (round-3 review row 20): a ribbon of water whose
edges break and flicker, streaks of two tones running down it, moonlit on its right, and a white
foot of spray and mist that boils where it lands. Four frames that loop: every streak moves a
quarter of the fall a frame.
"""
import numpy as np
from PIL import Image

WATER = {
    'body': (58, 128, 140),
    'deep': (36, 92, 108),
    'streak': (150, 206, 212),
    'white': (222, 242, 240),
    'moon': (186, 226, 230),
}


def edges(height, seed):
    # the ribbon's two sides down the fall: a little wider toward its foot, never ruled
    rng = np.random.default_rng(seed)
    wobble = np.convolve(rng.normal(0, 0.8, height + 4), np.ones(5) / 5, mode='valid')[:height]
    half = 3.5 + np.linspace(0, 1.5, height) + wobble

    return half


def streaks(rng, height, count=26):
    # (column offset from the middle, first row, length, white or pale)
    return [(int(rng.integers(-3, 4)), int(rng.integers(0, height)), int(rng.integers(4, 11)), rng.random() < 0.3) for _ in range(count)]


def fall_frame(i, frames, width, height, seed=5):
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    middle = width // 2
    half = edges(height, seed)
    flicker = np.random.default_rng(seed + 100 + i)
    for y in range(height - 8):
        reach = half[y] + flicker.choice([-0.6, 0, 0, 0.6])
        for x in range(width):
            off = x - middle + 0.5
            if abs(off) > reach:
                continue

            edge = abs(off) > reach - 1
            tone = WATER['moon'] if off > reach - 1.5 else WATER['deep'] if off < -reach + 1.5 else WATER['body']
            values[y, x, :3] = tone
            values[y, x, 3] = 150 if edge else 215

    shift = i * height // frames
    for column, start, length, white in streaks(rng, height):
        for k in range(length):
            y = (start + shift + k) % height
            x = middle + column
            if y < height - 8 and values[y, x, 3] > 0:
                values[y, x, :3] = WATER['white'] if white else WATER['streak']
                values[y, x, 3] = 235

    spray(values, np.random.default_rng(seed + 200 + i), middle)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def spray(values, rng, middle):
    # the foot: a white boil on the pool, mist rising either side of the fall
    height, width = values.shape[:2]
    for y in range(height - 10, height):
        depth = (y - (height - 10)) / 9
        reach = 4 + depth * (width / 2 - 4)
        for x in range(width):
            off = abs(x - middle + 0.5)
            if off <= reach and rng.random() < 0.85 - 0.5 * off / max(reach, 1):
                values[y, x, :3] = WATER['white'] if rng.random() < 0.55 else WATER['streak']
                values[y, x, 3] = 230 - 120 * off / max(reach, 1)

    for _ in range(18):
        x = int(np.clip(middle + rng.normal(0, width / 4), 0, width - 1))
        y = int(rng.integers(height - 22, height - 8))
        if values[y, x, 3] == 0:
            values[y, x, :3] = WATER['streak']
            values[y, x, 3] = 110


def waterfall(frames=4, width=24, height=50):
    return {f'waterfall-{i}': fall_frame(i, frames, width, height) for i in range(frames)}
