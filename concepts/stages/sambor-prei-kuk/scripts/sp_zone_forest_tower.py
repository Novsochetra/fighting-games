"""The eight-sided tower across the old moat, as the Dry Forest's last screens see it: the raft builder's own far
picture of it (sp_zone_raft_round_tower.py `far_tower`), on a rise of the far bank so the camp hides none but its foot. Called by
sp_layers_west_forest.py, as is the tower's light on the water, which moves:

    forest-mirror.png   four frames of 68 x 24, the `flow` of `forest-far`

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_tower.py
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import hazed, image
from sp_zone_forest_ink import chances, saved
from sp_zone_forest_shrines import SKY, bunch
from sp_zone_raft_round_tower import far_tower

BANK_WIDTH, BANK_ROWS, SUNK = 92, 18, 5
EARTH = [(214, 190, 126), (176, 150, 104), (132, 128, 104), (98, 116, 112)]


def bank():
    """earth and dry grass in two steps, each lit along its top, its ends run out into the water"""
    array, chance = np.zeros((BANK_ROWS, BANK_WIDTH, 4)), chances(29)
    for x in range(BANK_WIDTH):
        share = abs(x - BANK_WIDTH * 0.46) / (BANK_WIDTH * 0.5)
        top = round(4 + 14 * share ** 3.4 + 0.8 * np.sin(x * 0.7) * (share > 0.4))
        step = round(11 + 1.4 * np.sin(x * 0.31) + 5 * share ** 4)
        for y in range(top, BANK_ROWS):
            lit = y in (top, step)
            tone = 0 if lit else 1 if y < top + 2 or step < y < step + 2 else 2 if y < BANK_ROWS - 1 else 3
            array[y, x] = (*EARTH[min(3, tone + (x > BANK_WIDTH * 0.7))], 255)

        if chance.random() < 0.3 and top < BANK_ROWS:
            array[top - 1, x] = (*EARTH[0], 255)

    return array


def bushes(array):
    """at the tower's corners, never before its door"""
    for x, row, half in ((13, 9, 2), (19, 5, 3), (25, 7, 2), (34, 13, 1), (64, 4, 3), (70, 6, 2), (77, 10, 2), (59, 12, 1)):
        bunch(array, x, row, half)

    return array


def on_its_bank():
    # paler than the raft sees it: more of the moat's air lies between
    tower = far_tower(0.38, SKY)
    out = Image.new('RGBA', (BANK_WIDTH, tower.height + BANK_ROWS - SUNK))
    foot = out.height - BANK_ROWS
    out.alpha_composite(hazed(image(bank()), SKY, 0.2), (0, foot))
    out.alpha_composite(tower, ((BANK_WIDTH - tower.width) // 2, 0))
    out.alpha_composite(hazed(image(bushes(np.zeros((BANK_ROWS, BANK_WIDTH, 4)))), SKY, 0.2), (0, foot))

    return out


def mirror(frame, width=68, rows=24):
    """what the tower lets down on the water: level strokes of its sunlit side, its front and its shade, broken
    farther apart the nearer they lie and sliding a pixel or two along as the water does"""
    rng, array = chances(17), np.zeros((rows, width, 4))
    middle, tones = width // 2, ((236, 208, 160), (216, 164, 124), (134, 146, 144))
    for y in range(rows):
        keep, slide = 0.8 - 0.55 * y / rows, round(1.6 * np.sin(y * 1.3 + frame * np.pi / 2))
        for start in range(-18, 18, 6):
            long, along, seen = rng.randint(3, 7), rng.randint(0, 3), rng.random()
            if seen > keep + 0.14 * np.sin(frame * np.pi / 2 + start * 0.9 + y):
                continue

            tone = tones[0 if start < -6 else 1 if start < 6 else 2]
            for x in range(start + along, start + along + long):
                array[y, middle + x + slide] = (*tone, 232 - 5 * y)

    return array


def mirrors():
    frames = [np.clip(mirror(frame), 0, 255).astype(np.uint8) for frame in range(4)]

    return np.concatenate(frames, axis=1)


if __name__ == '__main__':
    saved(mirrors(), 'forest-mirror.png')
