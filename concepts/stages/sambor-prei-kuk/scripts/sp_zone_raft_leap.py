"""The silver fish that leaps between the seed lotus and the tall stump, cut from the paintings: the water swells, it comes
out in a crown of drops, turns over in the air, goes in again and leaves rings. Nine frames after an empty one, `raft-leap-0` to `-9`.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_leap.py
"""
import numpy as np
from PIL import Image

from sp_art import save
from sp_layers_west_kit import FOLDER, image
from sp_painted import animal

# the row of the water line, and where the fish comes out and goes in
WIDE, TALL, LINE, OUT, IN, HIGH = 66, 50, 45, 14, 51, 33
BRIGHT = dict(sat=1.1, light=1.12)
FOAM, SPRAY, DEEP = (246, 252, 236), (200, 230, 220), (132, 190, 186)


def put(out, x, y, tone):
    if 0 <= x < WIDE and 0 <= y < TALL:
        out[y, x] = (*tone, 255)


def flight(t):
    return OUT + (IN - OUT) * t, LINE - HIGH * 4 * t * (1 - t)


def leaps(out, t, picture):
    """`picture` with its middle on its line of flight, what is still under the water left out"""
    x, y = flight(t)
    rows = np.asarray(picture)
    top, left = round(y - rows.shape[0] / 2), round(x - rows.shape[1] / 2)
    shown = rows[:max(0, LINE - top)]
    seen = shown[..., 3] > 0
    out[top:top + len(shown), left:left + rows.shape[1]][seen] = shown[seen]


def poses():
    """the way it points along its flight: up, over, level, down and nearly in"""
    rises = animal('bs-life-moat', 4, box=(0, 0, 34, 32), height=19, **BRIGHT)
    turns = animal('kk-life-critters', 7, width=20, sat=0.45, light=1.05)
    level = animal('np-life-fish', 1, width=21, flip=True, **BRIGHT)
    falls = animal('np-life-fish', 2, width=20, **BRIGHT)

    return rises, turns, level, falls, falls.rotate(-40, expand=True, resample=Image.Resampling.NEAREST)


def crown(out, x, high, reach, seed):
    # drops thrown up and out, highest at the sides, and the ragged lip of water under them
    rng = np.random.default_rng(seed)
    for side in (-1, 1):
        for i in range(5):
            away = reach * (0.35 + 0.65 * i / 4)
            y = LINE - high * np.sin(np.pi * min(1, 0.35 + i / 5)) - rng.uniform(0, 3)
            put(out, round(x + side * away), round(y), FOAM)
            if i % 2 == 0:
                put(out, round(x + side * away), round(y) + 1, SPRAY)

        for i in range(round(high * 0.7)):
            put(out, round(x + side * (reach * 0.3 + i * 0.35)), LINE - i, FOAM if i % 3 else SPRAY)

    # the water thrown up between them, in tongues, lowest in the middle
    wide = round(reach * 0.62)
    for dx in range(-wide, wide + 1):
        tall = round(high * (0.18 + 0.5 * abs(dx) / wide) * rng.uniform(0.6, 1.2))
        for row in range(tall + 1):
            put(out, round(x) + dx, LINE - row, FOAM if row >= tall - 1 or dx < -wide // 2 else DEEP if (row + dx) % 3 == 0 else SPRAY)


def ring(out, x, reach, seed):
    # a ring on the water seen from the side: two flat arcs in broken dashes
    for dx in range(-reach, reach + 1):
        bow = 2.2 * np.sqrt(max(0, 1 - (dx / reach) ** 2))
        for side in (-1, 1):
            if (dx * side + seed) % 7 < 5:
                put(out, round(x) + dx, round(LINE + 1 + side * bow), FOAM if side > 0 else SPRAY)


def frames():
    made = [np.zeros((TALL, WIDE, 4)) for _ in range(10)]
    rises, turns, level, falls, dives = poses()
    ring(made[1], OUT, 5, 1)
    leaps(made[2], 0.1, rises)
    crown(made[2], OUT, 9, 8, 2)

    leaps(made[3], 0.32, turns)
    crown(made[3], OUT, 5, 11, 3)
    leaps(made[4], 0.5, level)
    ring(made[4], OUT, 9, 2)

    leaps(made[5], 0.7, falls)
    ring(made[5], OUT, 12, 5)
    leaps(made[6], 0.92, dives)
    crown(made[6], IN, 7, 7, 4)

    crown(made[7], IN, 13, 10, 5)
    crown(made[8], IN, 6, 13, 6)
    ring(made[8], IN, 8, 3)
    ring(made[9], IN, 13, 4)

    return [image(one) for one in made]


if __name__ == '__main__':
    for number, picture in enumerate(frames()):
        save(picture, f'{FOLDER}/dress/raft-leap-{number}.png', 12)
    print('raft-leap', WIDE, TALL)
