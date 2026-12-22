"""The dust a block of the Dig's footing throws up as it lands (src/render/scene/collapse-dust.js): lumps of it lit from
the upper left by the lamps, eaten away frame by frame as it settles.

dig-roll    6 frames of 60 x 26, the roll that runs along the floor to the right, its thick end leading
dig-plume   6 frames of 72 x 56, what goes up over the block and thins there

Run: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_dust.py  (writes into the game's fx folder)
"""

import numpy as np
from PIL import Image

from sp_zone_dig_fx import save

FRAMES = 6
# lit crown to shaded foot: the Dig's own umber dust, never as pale as the towers' under the sun
TONES = np.array([(206, 172, 126), (170, 134, 96), (126, 98, 76), (88, 70, 60)], float)
GRAIN = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def lumps(size, balls):
    """How high each pixel stands in a heap of round lumps (x, y, radius), 0 in the air, and how lit it is."""
    height, width = size
    ys, xs = np.mgrid[:height, :width].astype(float)
    body, light = np.zeros(size), np.zeros(size)
    for x, y, radius in balls:
        far = np.hypot(xs - x, ys - y) / max(radius, 0.1)
        inside = far < 1
        facing = ((x - xs) * 0.45 + (y - ys) * 0.9) / max(radius, 0.1)
        closer = inside & (1 - far > body * 0.6)
        light[closer] = facing[closer]
        body = np.maximum(body, np.where(inside, 1 - far, 0))

    return body, light


def frame(size, balls, eaten, random):
    """One frame: four flat tones by how a lump faces the light, its edges and thin places dithered away."""
    height, width = size
    body, light = lumps(size, balls)
    grain = np.tile(GRAIN, (height // 4 + 1, width // 4 + 1))[:height, :width]
    holes = np.repeat(np.repeat(random.random((height // 3 + 1, width // 3 + 1)), 3, 0), 3, 1)[:height, :width]
    solid = body > 0.1 + eaten * (0.55 * holes + 0.35 * grain)

    tone = np.clip(np.round(1.6 - 2.1 * light + (grain - 0.5) * 0.7), 0, 3).astype(int)
    out = np.zeros((height, width, 4))
    out[solid, :3] = TONES[tone[solid]]
    out[solid, 3] = 235 - 90 * eaten

    return out


def roll(random):
    balls = [(50, 16, 9), (42, 13, 10), (33, 16, 9), (25, 18, 7), (17, 20, 5.5), (9, 22, 4), (54, 21, 5)]
    out = []
    for i in range(FRAMES):
        grown = (0.55, 0.85, 1, 1.02, 1, 0.92)[i]
        moved = [(x + random.uniform(-1.5, 1.5), 26 - (26 - y) * grown, radius * grown) for x, y, radius in balls]
        out.append(frame((26, 60), moved, (0, 0.05, 0.2, 0.45, 0.75, 1.05)[i], random))

    return np.concatenate(out, axis=1)


def plume(random):
    balls = [(35, 40, 14), (21, 43, 12), (51, 41, 13), (27, 29, 9), (45, 27, 10), (11, 49, 8), (62, 48, 9), (36, 20, 7), (52, 15, 5)]
    out = []
    for i in range(FRAMES):
        grown = (0.35, 0.7, 0.95, 1.05, 1.1, 1.12)[i]
        moved = [(36 + (x - 36) * grown, 56 - (56 - y) * grown, radius * min(1, grown)) for x, y, radius in balls]
        out.append(frame((56, 72), moved, (0.1, 0.2, 0.42, 0.68, 0.92, 1.15)[i], random))

    return np.concatenate(out, axis=1)


def main():
    random = np.random.default_rng(27)
    save('dig-roll', roll(random))
    save('dig-plume', plume(random))


if __name__ == '__main__':
    main()
