"""Grades a kit's parts, folds its four pictures to one palette and writes them where the game reads them."""
import numpy as np

from pk_sheet import OUT, picture_of, solid
from pk_sheet_cells import atlas, mat, problems
from pk_sheet_runs import unspecked
from pk_sheet_tone import folded, graded

# the walk line at rise 0 is world row 184, half a cell past the grid: the wall's courses start there
ROAD_ROW = 184


def all_graded(part, grade):
    if isinstance(part, dict):
        return {key: all_graded(value, grade) for key, value in part.items()}
    if isinstance(part, list):
        return [all_graded(value, grade) for value in part]

    return graded(part, **grade)


def save_kit(name, parts, fringe, grade, colours=36, low=None):
    """`low`: the parts of the kit's low tops, where they differ (`kit-<name>-low.png`, `mat-<name>-low.png`)."""
    parts = all_graded(parts, grade)
    parts['fill'] = np.roll(parts['fill'], ROAD_ROW % 16, axis=0)
    # over a low gap the drawer keeps a fringe's last rows, so they hold its longest tips
    fringe = fringe[:np.flatnonzero(solid(fringe).any(1)).max() + 1]
    pictures = [unspecked(atlas(parts)), parts['fill'], unspecked(mat(parts)), unspecked(graded(fringe, **grade))]
    names = [f'{part}-{name}' for part in ('kit', 'fill', 'mat', 'fringe')]
    if low:
        beneath = {**all_graded(low, grade), 'fill': parts['fill']}
        pictures += [unspecked(atlas(beneath)), unspecked(mat(beneath))]
        names += [f'kit-{name}-low', f'mat-{name}-low']
    done = dict(zip(names, folded(pictures, colours)))
    wrong = problems({part.replace(f'-{name}', ''): picture for part, picture in done.items()})
    if wrong:
        raise SystemExit(f'{name}: ' + '; '.join(wrong))

    OUT.mkdir(parents=True, exist_ok=True)
    for part, picture in done.items():
        picture_of(picture).save(OUT / f'{part}.png', optimize=True)
        print(f'{part}.png', picture.shape[1], 'x', picture.shape[0])
