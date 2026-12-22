"""The big silver barb that leaps between the seed lotus and the tall stump: the water swells, it comes out in a crown of
drops, turns over in the air, goes in again and leaves rings. Nine frames after an empty one, `raft-leap-0` to `-9`.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_leap.py
"""
import numpy as np

from sp_art import save
from sp_layers_west_kit import FOLDER, image

# the row of the water line, and where the fish comes out and goes in
WIDE, TALL, LINE, OUT, IN, HIGH = 66, 50, 45, 14, 51, 33
BACK, SIDE, PALE, BELLY = (46, 92, 104), (126, 172, 170), (206, 226, 206), (255, 250, 224)
# its fins, the sun on their upper edge, and the dark line that holds it together over brick, leaf or sky
FIN, SUNNY, EDGE, EYE = (206, 112, 58), (244, 186, 104), (44, 50, 58), (20, 40, 52)
FOAM, SPRAY, DEEP = (246, 252, 236), (200, 230, 220), (132, 190, 186)


def put(out, x, y, tone):
    if 0 <= x < WIDE and 0 <= y < TALL:
        out[y, x] = (*tone, 255)


def flight(t):
    return OUT + (IN - OUT) * t, LINE - HIGH * 4 * t * (1 - t)


def beside(mask, step, axis=0):
    # what lies a pixel under it (or over it, or to its side)
    moved = np.roll(mask, step, axis)
    moved[(slice(None), 0 if step > 0 else -1) if axis else (0 if step > 0 else -1)] = False

    return moved


def fish(out, t):
    """drawn along its own line of flight, what is still under the water left out"""
    x0, y0 = flight(t)
    dx, dy = IN - OUT, -HIGH * 4 * (1 - 2 * t)
    long = np.hypot(dx, dy)
    ahead_x, ahead_y = dx / long, dy / long
    ys, xs = np.mgrid[0:TALL, 0:WIDE].astype(float)
    along = (xs - x0) * ahead_x + (ys - y0) * ahead_y

    # its back is on the upper side whichever way it points
    across = -(xs - x0) * ahead_y + (ys - y0) * ahead_x
    half = 3.7 * np.clip(1 - (along / 9.4) ** 2, 0, 1) ** 0.64 - 0.2
    body = (np.abs(across) <= half) & (ys < LINE)
    tail = (along < -7) & (along > -13) & (np.abs(across) < (-7 - along) * 0.75 + 1) & (np.abs(across) > (-10 - along) * 0.8) & (ys < LINE)
    fins = (np.abs(along + 0.5 - across * 0.4) < 2) & (np.abs(across) > half) & (np.abs(across) < half + 2.4) & (np.abs(along) < 5) & (ys < LINE)

    share = across / 3.6
    tones = np.select([share < -0.5, share < -0.05, share < 0.5], [0, 1, 2], 3)
    out[body, :3] = np.array([BACK, SIDE, PALE, BELLY], float)[tones][body]

    finned = (tail | fins) & ~body
    out[finned, :3] = FIN
    out[finned & ~beside(finned, 1) & ~beside(body, 1), :3] = SUNNY
    whole = body | finned
    out[whole, 3] = 255

    under = (beside(whole, 1) | beside(finned, 1, axis=1) | beside(finned, -1, axis=1)) & ~whole & (ys < LINE)
    out[under] = (*EDGE, 255)
    head_x, head_y = round(x0 + ahead_x * 6 + ahead_y * 0.8), round(y0 + ahead_y * 6 - ahead_x * 0.8)
    if head_y < LINE:
        put(out, head_x, head_y, EYE)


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
    ring(made[1], OUT, 5, 1)
    fish(made[2], 0.1)
    crown(made[2], OUT, 9, 8, 2)

    fish(made[3], 0.32)
    crown(made[3], OUT, 5, 11, 3)
    fish(made[4], 0.5)
    ring(made[4], OUT, 9, 2)

    fish(made[5], 0.7)
    ring(made[5], OUT, 12, 5)
    fish(made[6], 0.92)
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
