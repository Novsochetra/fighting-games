"""The clumps of lotus the rafts pass, each at another time of its year, so no two on a screen are the same plant: one in
flower, one gone to seed, its brown pod bowed over, one young, its leaves still rolled and its flower shut.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_lotus_late.py; then sp_zone_raft_wet.py
"""
import numpy as np
from PIL import Image

from sp_art import save
from sp_layers_west_kit import folded, hazed
from sp_zone_raft_lotus import LEAF, STALK, cluster, put

HIGH = 37
# the pod's own face up, its holes dark in it, narrowing to the stalk: l lit, m, d shade, o a hole
POD = ['.lllmm.', 'llolomd', 'lmmomdd', '.lmmdd.', '..mdd..', '...d...']
POD_TONES = {'l': (206, 176, 116), 'm': (160, 126, 82), 'd': (92, 82, 70), 'o': (58, 66, 66)}
FLOWERING = [
    ('pad', 2, 34, 14), ('under', 20, 20, 21, HIGH - 1, 0.05), ('under', 67, 23, 21, HIGH - 1, 0.09), ('leaf', 34, 24, 27, HIGH - 1, -0.04),
    ('bud', 64, 13, HIGH - 1), ('leaf', 60, 28, 25, HIGH - 1, 0.05), ('open', 11, 26, HIGH - 1), ('pad', 40, 34, 18), ('pad', 70, 35, 11),
]
SEED = [
    ('pad', 1, 33, 14), ('under', 15, 17, 19, HIGH - 1, 0.06), ('leaf', 47, 20, 25, HIGH - 1, -0.05), ('leaf', 27, 29, 19, HIGH - 1, 0.04),
    ('bud', 60, 15, HIGH - 1), ('pad', 46, 34, 16),
]
YOUNG = [
    ('leaf', 13, 24, 21, HIGH - 1, -0.06), ('pad', 20, 31, 13), ('leaf', 49, 29, 17, HIGH - 1, 0.05), ('bud', 27, 14, HIGH - 1), ('pad', 0, 34, 12),
    ('pad', 33, 35, 17),
]


def pod(out, x, y):
    # on its stalk, bowed over to the right by its own weight
    for row in range(y + 5, HIGH):
        share = (HIGH - 1 - row) / (HIGH - 6 - y)
        put(out, round(x - 3 + 4 * share ** 2.4), row, STALK[1])
        put(out, round(x - 3 + 4 * share ** 2.4) + 1, row, STALK[0])

    for down, line in enumerate(POD):
        for across, tone in enumerate(line):
            if tone in POD_TONES:
                put(out, x + across - 2 + down // 3, y + down, POD_TONES[tone])


def rolled(out, x, y, tall):
    # a leaf not yet open: a green spear, its lit edge to the left
    for row in range(y, HIGH):
        put(out, x, row, STALK[1])
        put(out, x + 1, row, STALK[0])

    for i in range(tall):
        half = 1.9 * np.sin((i + 0.6) / tall * np.pi) ** 0.7
        for dx in range(-round(half), round(half) + 1):
            put(out, x + dx + (tall - i) // 5, y - tall + 2 + i, LEAF[5 if dx < 0 else 3 if dx == 0 else 1])


def seeding():
    out = cluster(66, HIGH, SEED, 23)
    pod(out, 33, 9)

    return out


def young():
    out = cluster(60, HIGH, YOUNG, 41)
    rolled(out, 40, 19, 11)
    rolled(out, 5, 27, 8)

    return out


if __name__ == '__main__':
    flowering = cluster(82, HIGH, FLOWERING, 57)
    for name, made in (('lotus', flowering), ('lotus-seed', seeding()), ('lotus-young', young())):
        # a little back in the light over the water
        done = folded(hazed(Image.fromarray(made, 'RGBA'), (190, 208, 196), 0.08), 20)
        done = done.crop(done.getbbox())
        save(done, f'backdrops/sambor-prei-kuk/dress/pass-{name}.png')
        print(name, done.size)
