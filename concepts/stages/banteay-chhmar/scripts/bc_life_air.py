"""What hangs and moves in the air of Banteay Chhmar: smoke, dust, sparks, drips and the heat.

    fx/bc-smoke-0..7       9 x 48    a thin straight thread of smoke from a fire, climbing
    fx/bc-motes-0..7       80 x 48   stone dust turning in the light over a lamp or a work bench
    fx/bc-motes-gold-0..7  80 x 48   the same, warm, added
    fx/bc-sparks-0..7      24 x 32   sparks up from a fire, added
    fx/bc-drip-0..11       11 x 40   one drop falls, strikes and rings out
    fx/bc-heat-0..5        128 x 7   far haze that trembles over baked ground

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_life_air.py
"""
import numpy as np
from PIL import Image

from bc_life_tools import blank, dot, framed, keep

SMOKE = [(160, 156, 156), (128, 134, 146), (108, 120, 138)]


def smoke(frame, height=48, frames=8):
    """Straight up at the foot, leaning and parting as it cools; its puffs climb a sixth of their
    spacing each frame, so it loops."""
    canvas = blank(9, height)
    for row in range(height):
        up = 1 - row / (height - 1)
        climb = (height - row) - frame * 12 / frames
        lean = 2.2 * up**2 * np.sin(climb * np.pi / 12) + 1.2 * up
        thick = 2 + (np.sin(climb * np.pi / 6) > 0.2) + (up > 0.55)
        alpha = round(200 * (1 - up) ** 0.45 + 50)
        if up > 0.7 and np.sin(climb * np.pi / 3) < -0.4:
            continue

        for step in range(thick):
            tone = SMOKE[min(2, step + (up > 0.5))]
            dot(canvas, 3 + lean + step, row, (*tone, alpha))

    return Image.fromarray(canvas)


def motes(frame, tone, seed, frames=8, size=(80, 48), count=34):
    canvas = blank(*size)
    rng = np.random.default_rng(seed)
    for _ in range(count):
        x, y, when = rng.uniform(4, size[0] - 4), rng.uniform(4, size[1] - 6), rng.random()
        turn = 2 * np.pi * (frame / frames + when)
        at = (x + 2.4 * np.sin(turn), y + 1.6 * np.cos(turn) + 1.4 * np.sin(2 * turn))
        shine = 0.5 + 0.5 * np.cos(turn)
        if shine > 0.15:
            dot(canvas, at[0], at[1], (*[round(part * (0.45 + 0.55 * shine)) for part in tone], 255))

    return Image.fromarray(canvas)


def sparks(frame, frames=8, size=(24, 32)):
    canvas = blank(*size)
    rng = np.random.default_rng(77)
    for _ in range(14):
        when, x, sway = rng.random(), rng.uniform(8, 16), rng.uniform(1, 4)
        age = (frame / frames + when) % 1
        row = size[1] - 2 - age * (size[1] - 4) * rng.uniform(0.5, 1)
        at = x + sway * np.sin(age * 7 + when * 9)
        tone = (255, 232, 160) if age < 0.3 else (255, 160, 62) if age < 0.65 else (156, 66, 30)
        dot(canvas, at, row, tone)
        if age < 0.4:
            dot(canvas, at, row + 1, (150, 80, 30))

    return Image.fromarray(canvas)


def drip(frame, height=40):
    """A bead swells for three frames, falls for five, and its ring spreads for four."""
    canvas = blank(11, height)
    pale, bright, mid = (176, 216, 204), (232, 248, 232), (112, 164, 160)
    floor = height - 3
    if frame < 3:
        for row in range(1 + frame // 2):
            dot(canvas, 5, 1 + row, bright if row == frame // 2 else pale)
    elif frame < 8:
        share = (frame - 2) / 5
        row = 2 + (floor - 2) * share**2
        for up, tone in enumerate((bright, pale, mid)):
            if up == 0 or share > 0.3:
                dot(canvas, 5, row - up, tone)
    else:
        age = frame - 8
        reach = 1 + age * 1.4
        alpha = 250 - age * 55
        for x in (-reach, reach):
            dot(canvas, 5 + x, floor + 1, (*bright, alpha))
            dot(canvas, 5 + x * 0.6, floor + 2, (*pale, max(0, alpha - 90)))
        if age < 2:
            for x, up in ((-2, 2 + age), (2, 2 + age), (0, 3 - age * 2)):
                dot(canvas, 5 + x, floor - up, bright)

    return Image.fromarray(canvas)


def heat(frame, frames=6, width=128):
    """Short pale strokes on four rows that slide and break, each row the other way."""
    canvas = blank(width, 7)
    rng = np.random.default_rng(31)
    for row, way in ((0, 1), (2, -1), (4, 1), (6, -1)):
        for _ in range(9):
            x, long, when = rng.integers(width), rng.integers(4, 13), rng.random()
            shine = np.sin(2 * np.pi * (frame / frames + when))
            if shine > -0.2:
                start = x + way * frame * 2
                for step in range(long):
                    edge = step in (0, long - 1)
                    canvas[row, (start + step) % width] = (246, 236, 204, 60 if edge else 120 if shine > 0.6 else 90)

    return Image.fromarray(canvas)


def build():
    return {
        **framed('bc-smoke', [smoke(frame) for frame in range(8)]),
        **framed('bc-motes', [motes(frame, (214, 206, 180), 5) for frame in range(8)]),
        **framed('bc-motes-gold', [motes(frame, (222, 170, 82), 9) for frame in range(8)]),
        **framed('bc-sparks', [sparks(frame) for frame in range(8)]),
        **framed('bc-drip', [drip(frame) for frame in range(12)]),
        **framed('bc-heat', [heat(frame) for frame in range(6)]),
        # nothing at all, for a loop that rests between its leaps
        'bc-none': Image.new('RGBA', (1, 1), (0, 0, 0, 0)),
    }


if __name__ == '__main__':
    keep(build())
