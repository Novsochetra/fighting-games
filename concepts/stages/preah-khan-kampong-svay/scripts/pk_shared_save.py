"""The one door from the shared pieces to the game's folder: a family of pictures in one grade and one palette. It
refuses a soft pixel, a crumb of magenta, or a picture that does not stand on its last row.
"""
import numpy as np

from pk_sheet import OUT, onto, palette_of, picture_of, solid
from pk_sheet_tone import graded


def problems(name, art, standing):
    red, green, blue = (art[..., i] for i in range(3))
    found = []
    if not set(np.unique(art[..., 3])) <= {0, 255}:
        found.append('a soft pixel')
    if (solid(art) & (red - green > 70) & (blue - green > 34)).any():
        found.append('magenta')
    if standing and not solid(art)[-1].any():
        found.append('no feet on its last row')

    return [f'{name}: {one}' for one in found]


def save(pictures, colours=32, grade=None, hanging=()):
    """Pictures of one family in one palette, chosen for them or given as `colours`, each by its place in the backdrop's folder."""
    toned = {name: graded(art, **grade) if grade else art for name, art in pictures.items()}
    palette = palette_of(list(toned.values()), colours) if isinstance(colours, int) else colours
    wrong = []
    for name, art in toned.items():
        done = onto(art, palette)
        wrong += problems(name, done, name not in hanging)
        path = OUT / f'{name}.png'
        path.parent.mkdir(parents=True, exist_ok=True)
        picture_of(done).save(path, optimize=True)
        print(f'{name}.png', done.shape[1], 'x', done.shape[0])
    if wrong:
        raise SystemExit('\n'.join(wrong))
