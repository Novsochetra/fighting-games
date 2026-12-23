"""The back walls of the hollows under the Rubble Field's great blocks, each a picture of its own as big as its
hollow: the gallery's old masonry, small squared stones in green shade with their upper left edges still seen,
deeper dark along the ceiling, and in two of them the light of a lamp that burns there.

    python bm_kit_rubble_backs.py          # into the game, dress/field-kit-back-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import LAMPLIT, MOSS, STONE
from bm_kit_atlas import stacked
from bm_kit_cause_moss import in_joints
from bm_kit_cause_relief import relief
from bm_kit_cause_wall import widths
from bm_kit_heap_light import patchy
from bm_kit_matter import calmed, paint

STONES, GREEN, LIT = STONE['field'], MOSS['field'], LAMPLIT
LOOK = dict(base=1.75, own=0.4, round=0.35, rough=0.12, fine=0, top=1.5, left=1.0, low=0.5, joint=0.2, faint=0.6)
# (how wide, how tall, the heights of its courses, where its lamp is: column and row, how far it reaches)
WALLS = {
    'low': (48, 24, (7, 10, 7), (33, 15), 15),
    'vault': (48, 32, (9, 7, 10, 6), None, 0),
    'vault-lit': (48, 32, (7, 11, 6, 8), (14, 20), 17),
}


def courses(width, talls, seed):
    """Blocks of eight to fourteen pixels, some slipped, one gone here and there."""
    random = np.random.default_rng(seed)
    labels, top, name = np.full((sum(talls), width), -1), 0, 0
    for tall in talls:
        left = -int(random.integers(0, 8))
        for wide in widths(width + 16, (8, 14), random):
            slip = int(random.choice((0, 0, 0, 1)))
            for column in range(max(0, left), min(width, left + wide)):
                labels[top + slip:top + tall, column] = name

            left, name = left + wide, name + 1

        top += tall

    return labels


def gone(labels, count, seed):
    """Stones that fell out of it: dark places, each with the lit edge of the one under it."""
    names = np.random.default_rng(seed).permutation(np.unique(labels[labels >= 0]))[:count]

    return np.isin(labels, names)


def wall(plan, seed):
    width, _, talls, lamp, reach = plan
    labels = courses(width, talls, seed)
    height = len(labels)
    down, across = np.mgrid[0:height, 0:width]
    tones = calmed(relief(labels, LOOK, seed + 1, wrap=False))
    tones = np.where(gone(labels, 2, seed + 2), 0.2, tones)
    ragged = patchy((width, height), (5, 3), seed + 3) * 1.6
    tones = tones - np.select([down < 3 + ragged, down < 7 + ragged], [1.0, 0.5], 0)
    art = paint(np.clip(tones, 0, 3.4), STONES)

    if lamp:
        # a pool of three steps: the stone itself lighter, then amber on the edges alone, then on the faces
        far = np.hypot(across - lamp[0], (down - lamp[1]) * 1.25) + ragged * 1.6
        warmer = np.where(tones > 0.6, np.clip(tones + 0.9, 0, 4.4), tones)
        art = stacked(art, paint(np.where(far < reach, warmer, np.nan), STONES))
        edges = (far < reach * 0.72) & (tones > 2.6) | (far < reach * 0.4) & (tones > 0.6)
        art = stacked(art, paint(np.where(edges, np.clip(tones + 0.7, 1, 4), np.nan), LIT))

    moss = in_joints(np.pad(labels, 8, mode='edge'), dict(share=0.25, wide=5, long=6, light=2.4), seed + 4)[8:8 + height, 8:8 + width]
    moss = moss if not lamp else np.where(np.hypot(across - lamp[0], down - lamp[1]) < reach, np.nan, moss)

    return Image.fromarray(stacked(art, paint(moss, GREEN)))


if __name__ == '__main__':
    for i, (name, plan) in enumerate(WALLS.items()):
        picture = wall(plan, 21 + i * 9)
        save(picture, f'backdrops/beng-mealea/dress/field-kit-back-{name}.png', 24)
        print(name, picture.size)
