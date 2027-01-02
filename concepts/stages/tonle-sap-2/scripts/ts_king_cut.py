"""The Pressure King's poses: plain cuts of ChatGPT's paintings, through Pixelize on one sheet. Nothing is drawn on him.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_king_cut.py
"""
import numpy as np
from PIL import Image

from ts_art import MISSION, cleared, graded, labelled, raw_path
from ts_calm import calm
from ts_cut import HOT_RED, OVER_GREEN
from ts_one_sheet import pixelized

OUT = MISSION / 'art/king'
SCALE, COLOURS = 4, 32
# the sheet turns his bone plates a little pink beside all the orange, so they go in cooler
BONE = {'multiply': (0.93, 1, 0.97), 'saturation': 0.8}
# the paintings in their order, each with the pose at its left and at its right
POSES = (
    ('rest', 'breath'), ('step-a', 'step-b'), ('aim', 'fired'), ('claw-up', 'claw-down'),
    ('ready', 'run'), ('bombs', 'pressure'), ('stuck', 'struck'), ('beaten', 'asleep'),
)

THINGS = {
    # name: box in the painting; the pieces of glass have the magenta in them and stay out
    'harpoon': (32, 128, 208, 252), 'cable': (244, 176, 852, 204),
    'bomb-1': (888, 96, 1024, 260), 'bomb-2': (1048, 96, 1184, 260), 'bomb-3': (1208, 96, 1344, 260), 'bomb-hot': (1368, 96, 1504, 260),
    'pilot-looks': (92, 380, 216, 652), 'pilot-runs-1': (320, 400, 516, 652), 'pilot-runs-2': (608, 400, 792, 648),
    'pilot-fist': (872, 400, 1024, 652), 'pilot-bubble': (1116, 320, 1464, 668),
    'plate-1': (20, 768, 216, 936), 'plate-2': (240, 768, 364, 948), 'plate-3': (384, 816, 532, 932),
    'plate-4': (548, 848, 636, 932), 'plate-5': (664, 868, 720, 916), 'pipe': (760, 784, 892, 948), 'moss': (1328, 796, 1484, 952),
}
# the bombs were painted bigger than they fly
SMALLER = {'bomb': 8, 'pilot': 7}


def nearer(mine, other):
    """every cell goes to the pose it is nearest to, so the thin rim round a pose stays with it"""
    mine, other = mine.copy(), other.copy()
    while not (mine | other).all():
        free = ~(mine | other)
        mine, other = mine | (beside(mine) & free), other | (beside(other) & free & ~beside(mine))

    return mine


def beside(cells):
    grown = cells.copy()
    grown[1:] |= cells[:-1]
    grown[:-1] |= cells[1:]
    grown[:, 1:] |= cells[:, :-1]
    grown[:, :-1] |= cells[:, 1:]

    return grown


def toned(painted):
    """his plates get cooler; what is hot orange stays as it was painted"""
    before, after = np.asarray(painted), np.asarray(graded(painted, **BONE)).copy()
    hot = (before[..., 0] > HOT_RED) & (before[..., 0].astype(int) - before[..., 1] > OVER_GREEN)
    after[hot] = before[hot]

    return Image.fromarray(after)


def halves(number):
    """the two poses of one painting: an arm may reach over the middle, so what hangs together stays together"""
    whole = cleared(Image.open(raw_path(f'boss/pose-{number}')))
    pixels = np.asarray(whole)
    small = pixels[::SCALE, ::SCALE, 3] > 0
    labels, count = labelled(small)
    to_the_right = [np.nonzero(labels == label)[1].mean() > small.shape[1] / 2 for label in range(1, count + 1)]
    right = np.isin(labels, 1 + np.flatnonzero(to_the_right))
    right = nearer(right, small & ~right).repeat(SCALE, 0).repeat(SCALE, 1)
    right = right[: whole.height, : whole.width]
    found = []
    for mine in (~right, right):
        half = Image.fromarray(np.where(mine[..., None], pixels, 0).astype(np.uint8))
        found.append(half.crop(half.getbbox()))

    return found


def thing(name):
    painted = cleared(Image.open(raw_path('boss/king-things'))).crop(THINGS[name])
    scale = SMALLER.get(name.split('-')[0], 5)

    return toned(painted), tuple(round(side / scale) for side in painted.size)


if __name__ == '__main__':
    found = [n for n in range(1, len(POSES) + 1) if raw_path(f'boss/pose-{n}').exists()]
    names = [name for number in found for name in POSES[number - 1]]
    parts = [half for number in found for half in halves(number)]
    made = pixelized('king', [(toned(part), tuple(round(side / SCALE) for side in part.size)) for part in parts], COLOURS)
    names += THINGS
    made += pixelized('king-things', [thing(name) for name in THINGS], COLOURS)

    # only he who sleeps and one loose piece wear moss: beside the other poses its green goes under
    mossy = [names.index('asleep'), names.index('moss')]
    made_again = pixelized('king-asleep', [(toned(parts[-1]), made[mossy[0]].size), thing('moss')], COLOURS)
    for place, picture in zip(mossy, made_again):
        made[place] = picture

    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in zip(names, made):
        picture = calm(picture)
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
