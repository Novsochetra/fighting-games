"""What the flood does where something touches it, all drawn as they are (`source-over`) with their
last row, or the row given, on the waterline.

    splash-s/-l-0..4      a thing goes in: 18 x 12, 52 x 38; five frames, once
    ring-0..3             8 to 40 wide rings that spread and thin out; the middle row on the line
    rain-ring-0..2        a drop's ring on the flood
    wade-0..3             44 x 9, the water round legs that stand; row 5 is the line
    wake-0..3             56 x 12, a wader going RIGHT: the bow wave ahead, the wake behind; row 8
"""
import numpy as np

from pd_fx_falls import froth
from pd_fx_tools import FOAM, FRAMES, PEWTER, SPILL, TURN, long_runs, picture, wavy

HALF = 175


def dot(out, x, y, tone, alpha=255):
    row, column = round(y), round(x)
    if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
        out[row, column] = (*tone, alpha)


# how high the crown stands in each frame, and from where up it has already torn off the water
RISES = [(0.42, 0.0), (0.86, 0.0), (1.0, 0.22), (0.86, 0.55), (0.62, 0.86)]


def splash(width, height, frame, seed):
    """A crown: tongues of white water thrown up and out of the line, tapering to a bright drop;
    they stretch, tear off from below and fall back, over a low heap of froth."""
    out = np.zeros((height, width, 4))
    rng = np.random.default_rng(seed)
    high, torn = RISES[frame]
    count = max(5, width // 5)

    for i in sorted(range(count), key=lambda one: abs(one - count / 2)):
        aim = (i + 0.5) / count * 2 - 1 + rng.uniform(-0.12, 0.12)
        reach = (height - 1) * high * rng.uniform(0.62, 1) * (1 - 0.34 * abs(aim))
        lay_tongue(out, aim, reach, torn + rng.uniform(-0.1, 0.1), frame)

    if frame < 4:
        heap = froth(width, max(3, round(height * [0.3, 0.34, 0.26, 0.14][frame])), frame % FRAMES, seed)
        spot = out[height - heap.shape[0] :]
        spot[heap[..., 3] > 0] = heap[heap[..., 3] > 0]

    return lay_foot(out, frame, seed, 0.45 + 0.13 * frame)


def lay_tongue(out, aim, reach, torn, frame):
    height, width = out.shape[:2]
    middle = (width - 1) / 2
    spread = width * (0.2 + 0.055 * frame)
    steps = max(round(reach * 1.6), 3)
    for step in range(steps + 1):
        share = step / steps
        if share < torn or (frame > 1 and 0.72 < share < 0.86):
            continue

        x = middle + aim * width * 0.13 + aim * spread * share**1.5
        y = height - 1 - reach * (1 - (1 - share) ** 1.7) * (1 - 0.12 * frame * share * abs(aim))
        thick = max(1, round((width / 13 + 1) * (1 - share) ** 0.8 * (1 - 0.14 * frame)))
        for wide in range(thick):
            tone = 4 if share > 0.75 or wide < max(thick - 1, 1) * 0.6 else 3 if wide < thick - 1 else 2
            dot(out, x - thick / 2 + wide + 0.5, y, SPILL[tone])


def lay_foot(out, frame, seed, reach):
    height, width = out.shape[:2]
    away = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    line = wavy((1, width), 5, 1, seed + 20 + frame)[0]
    lit = long_runs((line > (-0.4 if frame < 3 else 0.3))[None], 3)[0] & (away < reach) & (out[height - 1, :, 3] == 0)
    out[height - 1, lit] = (*FOAM, 255)

    return out


def ring(width, height, half, alpha, gap, seed):
    """A flat ring on the water: its near side bright, its far side grey, broken more as it goes."""
    out = np.zeros((height, width, 4))
    middle, line = (width - 1) / 2, height // 2
    lift = min((height - 1) // 2, max(half > 3, round(half * 0.15)))
    torn = wavy((1, 72), 6, 1, seed)[0]
    for i in range(720):
        if torn[i // 10] < gap:
            continue

        angle = i * np.pi / 360
        side = np.sin(angle)
        tone = FOAM if side > 0.25 else PEWTER[2]
        dot(out, middle + half * np.cos(angle), line + lift * side, tone, alpha)

    return out


def wade(frame, width=44, height=9, line=5):
    out = np.zeros((height, width, 4))
    middle = (width - 1) / 2
    breath = np.sin(TURN * frame)
    for reach, drop, tone, alpha in ((9 + breath, 0, FOAM, 255), (14 + breath * 2, 1, PEWTER[3], 255), (20 + breath, 2, PEWTER[2], HALF)):
        for x in range(width):
            away = abs(x - middle) / reach
            if 0.45 < away <= 1 and (x * 7 + frame * 3 + drop * 5) % 11 > 2:
                dot(out, x, line + drop - (1 if away < 0.7 and drop == 0 else 0), tone, alpha)

    return out


def wake(frame, width=56, height=12, line=8):
    """The bow wave stands ahead of the legs, two rows high; behind, dashes fall back and thin."""
    out = np.zeros((height, width, 4))
    for x, up in ((44, 1), (45, 2), (46, 3), (47, 3), (48, 3), (49, 2), (50, 2), (51, 1), (52, 1)):
        lift = up + (1 if (frame + x) % 4 == 0 and up > 2 else 0)
        for row in range(lift):
            dot(out, x, line - row, FOAM if row == lift - 1 else SPILL[3] if row else SPILL[2])

    dot(out, 50 + frame % 2, line - 4 - frame % 2, FOAM)
    for i in range(9):
        age = ((i / 9) + frame / FRAMES / 3) % 1
        x, row = 43 - age * 40, line + (i % 3)
        long = round(7 - 4 * age)
        for step in range(long):
            tone = FOAM if age < 0.45 and row == line else PEWTER[3 if age < 0.6 else 2]
            dot(out, x - step, row, tone, 255 if age < 0.7 else HALF)

    return out


def build():
    out = {f'rain-ring-{i}': picture(ring(13, 3, half, alpha, gap, 41)) for i, (half, alpha, gap) in enumerate([(2, 255, -9), (4, 255, -0.6), (6, 140, 0)])}
    for frame in range(5):
        for name, width, height, seed in (('s', 18, 12, 23), ('l', 52, 38, 25)):
            out[f'splash-{name}-{frame}'] = picture(splash(width, height, frame, seed))

    for frame, (half, alpha, gap) in enumerate([(4, 255, -9), (9, 255, -0.8), (15, 255, -0.35), (20, 150, 0.05)]):
        out[f'ring-{frame}'] = picture(ring(42, 7, half, alpha, gap, 40))
        out[f'wade-{frame}'] = picture(wade(frame))
        out[f'wake-{frame}'] = picture(wake(frame))

    return out
