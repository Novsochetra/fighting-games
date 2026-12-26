"""The evening behind the Gallery Roofs, out of ChatGPT's finished screens without their temple (`view-2`, `view-3`):
the sky, the sea of trees with the great heap far off, and its nearer half once more, which moves faster."""
import numpy as np

from bm_new_front import as_finished, unblushed
from bm_new_join import joined, seam
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
OVER = 24
# the sky is clear of trees down to the first row, and between these columns down to the second
CLEAR, GAP, GOLD = 72, (205, 334), 100
# how far on both sides of their join the two seas of trees take each other's tone
MEETING = 260
# the nearer trees begin on an edge that runs along their tops between these rows
NEARER = (104, 138)


def closed(values):
    return np.dstack([values, np.full(values.shape[:2], 255)])


def row_tone(part):
    solid = part[..., 3:] > 0

    return (part[..., :3] * solid).sum(axis=1) / np.maximum(solid.sum(axis=1), 1)


def towards(part, tone, share):
    """`share` of the way (a number for each column) to another picture's tone, row by row."""
    own = np.maximum(row_tone(part), 1)
    step = 1 + (np.where(tone > 0, tone, own) / own - 1)[:, None] * share[None, :, None]
    part = part.copy()
    part[..., :3] = np.clip(part[..., :3] * step, 0, 255)

    return part


def sky():
    whole = closed(picture('view-3'))
    evening = np.median(whole[:, slice(*GAP)], axis=1)
    beside = np.ones(whole.shape[1], bool)
    beside[slice(*GAP)] = False
    for row in range(CLEAR, len(whole)):
        # where trees stood nothing but the evening's own light of that row
        whole[row, beside | (row >= GOLD)] = evening[min(row, GOLD - 1)]

    return whole


def trees():
    left, right = (as_finished(unblushed(keyed(f'view-{i}-trees')), picture(f'view-{i}')) for i in (2, 3))
    near = np.clip(np.arange(MEETING) / MEETING, 0, 1) / 2
    width = left.shape[1]
    into, out = np.zeros(width), np.zeros(width)
    into[-MEETING:], out[:MEETING] = near, near[::-1]
    tones = row_tone(left[:, -MEETING:]), row_tone(right[:, :MEETING])

    return joined(towards(left, tones[1], into), towards(right, tones[0], out), 2 * width - OVER, OVER)


def nearer(whole):
    """The lower trees alone: the cut follows the line where light mist lies on a dark top."""
    light = whole[..., :3].sum(axis=2).astype(float)
    top, foot = NEARER
    above = sum(light[top - away : foot - away] for away in (1, 2, 3))
    below = sum(light[top + away : foot + away] for away in (0, 1, 2))
    path = seam((below - above).T - (below - above).min())
    part = whole.copy()
    rows = np.arange(len(whole))[:, None]
    part[rows < top + np.array(path)[None]] = 0

    return part


def main():
    whole = trees()
    saved(sky(), f'{GAME}/roofs-sky.png')
    saved(whole, f'{GAME}/roofs-trees.png')
    saved(nearer(whole), f'{GAME}/roofs-tops.png')


if __name__ == '__main__':
    main()
