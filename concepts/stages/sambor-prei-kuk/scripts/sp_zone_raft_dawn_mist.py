"""The mist of the old moat's morning: banks of it lying on the far water, level and torn at their ends, the haze that
stands between the ruins and the eye, and the low light on the rafts. Used by sp_zone_raft_dawn.py.
"""
import numpy as np

from sp_layers_west_kit import image

# it drifts, so it runs on into its own start
TILE, TALL = 504, 40
PALE = [(255, 248, 218), (252, 238, 198), (248, 228, 180)]
# banks: (middle, row of its level foot, half its length, how high it stands)
BANKS = [
    (40, 14, 58, 6), (150, 11, 40, 4), (236, 16, 66, 7), (352, 12, 46, 5), (446, 15, 54, 6),
    (92, 26, 74, 5), (214, 29, 52, 4), (318, 25, 60, 6), (430, 30, 70, 5), (6, 36, 48, 3), (272, 37, 64, 3), (388, 37, 40, 3),
]


def bank(out, middle, foot, half, high, rng):
    # humps shoulder to shoulder over a level foot; its ends and its underside are torn into dashes
    lumps = [(rng.uniform(-0.85, 0.85), rng.uniform(0.14, 0.34), rng.uniform(0.5, 1)) for _ in range(9)]
    for dx in range(-half, half + 1):
        along = dx / half
        rise = max((tall * (1 - ((along - at) / wide) ** 2) for at, wide, tall in lumps if abs(along - at) < wide), default=0.15)
        rise = max(0.0, rise) * (1 - along ** 4) * high
        for up in range(round(rise) + 1):
            tone = 0 if up >= round(rise) - 1 and rise > 2 else 1 if up > 0 else 2
            out[foot - up, (middle + dx) % TILE] = (*PALE[tone], 255)

    for down in range(1, 4):
        x = -half
        while x < half:
            gap, dash = int(rng.integers(3, 9 + down * 5)), int(rng.integers(4, 15 - down * 2))
            for dx in range(x + gap, min(half, x + gap + dash)):
                if foot + down < TALL:
                    out[foot + down, (middle + dx) % TILE] = (*PALE[2], 255)

            x += gap + dash


def banks():
    out, rng = np.zeros((TALL, TILE, 4)), np.random.default_rng(8)
    for middle, foot, half, high in BANKS:
        bank(out, middle, foot, half, high, rng)

    return image(np.concatenate([out, out], axis=1))


# the near water from the landing on, as far as is seen of it before the morning has gone, and its rows on the screen
SWELL, HULL = (760, 30), 9
SKYLIT = [(250, 236, 192), (242, 220, 170), (226, 206, 160), (206, 192, 156)]


def swell():
    """the pale sky lying on the near water in level dashes with the teal between them, fewer and longer the nearer they lie, a little
    gold on a crest here and there; hardly any in the first rows, which lie over the rafts' own sides"""
    wide, tall = SWELL
    out, rng = np.zeros((tall, wide, 4)), np.random.default_rng(21)
    for y in range(tall):
        near = y / tall
        full, tone = 0.12 if y < HULL else 0.78 - 0.55 * near ** 0.8, min(3, int(near * 3.4))
        # torn where it meets the bank
        x = int(rng.integers(0, 26))
        while x < wide:
            dash = int(rng.integers(5, 14) * (1 + near * 1.6))
            gap = max(1, round(dash * (1 - full) / full * rng.uniform(0.5, 1.5)))
            step = max(0, tone - (rng.random() < 0.22))
            out[y, x:x + dash] = (*SKYLIT[step], 255)
            x += dash + gap

    return image(out)


def haze():
    # one tone, laid thin (`alpha` in the scene)
    out = np.zeros((216, 384, 4))
    out[...] = (*(250, 228, 176), 255)

    return image(out)


def light():
    """the low sun on whatever is on the water, added: strongest at the upper left, in steps with a broken edge"""
    rows, columns = np.indices((216, 384)).astype(float)
    away = np.hypot(columns * 0.62, (rows - 70) * 0.9)
    away *= 1 + 0.03 * np.sin(np.arctan2(rows - 70, columns + 40) * 17)
    step = np.floor(np.clip(1 - away / 250, 0, 1) * 10 + ((columns * 3 + rows * 7) % 5) * 0.05) / 10
    out = np.zeros((216, 384, 4))
    out[..., :3] = step[..., None] * np.array((255.0, 206.0, 138.0))
    out[..., 3] = 255

    return image(out)
