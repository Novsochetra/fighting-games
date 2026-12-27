"""Brings a painted picture down to its colours, saves it to the game and says which line of the dress list lays it."""
import os

import numpy as np
from PIL import Image

from pk_sheet import OUT as GAME
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_check import SCREEN
from pk_wall_painted_cut import FIRST, solid
from pk_wall_painted_works import RISES

# a pixel with so much more red than blue is light and no stone
LIGHT, LIGHT_COLOURS = 78, 48
# the galleries' own offsets begin so far on: what stands past world 4740 is laid by their list as well
GALLERIES = 1452
# with fewer colours Pillow packs two pixels into a byte, which the game's tests do not read (`png-alpha.js`)
WHOLE_BYTES = 17


def in_colours(piece, colours):
    """The light has colours of its own, or the beam would take those of the stones' edges."""
    art = np.clip(piece, 0, 255)
    lit = solid(art) & (art[..., 0] - art[..., 2] > LIGHT)
    parts = []
    for mask, count in ((solid(art) & ~lit, colours), (lit, LIGHT_COLOURS)):
        part = art * mask[..., None]
        parts.append(onto(part, palette_of([part], count)) if mask.any() else part)

    return parts[0] + parts[1]


def indexed(picture):
    """The same pixels by the number of their colour, and how clear each colour is; none if they are too many for that."""
    art = np.asarray(picture.convert('RGBA'))
    colours, numbers = np.unique(art.reshape(-1, 4), axis=0, return_inverse=True)
    if len(colours) > 256:
        return picture, {}

    # the clear ones first, as only those are listed with how clear they are
    order = np.argsort(colours[:, 3], kind='stable')
    listed = np.zeros((max(len(colours), WHOLE_BYTES), 4), np.uint8)
    listed[:len(colours)] = colours[order]
    packed = Image.fromarray(np.argsort(order)[numbers].reshape(art.shape[:2]).astype(np.uint8), 'P')
    packed.putpalette(listed[:, :3].tobytes())
    clear = colours[order][:, 3]

    return packed, {'transparency': clear[:np.count_nonzero(clear < 255)].tobytes()} if (clear < 255).any() else {}


def written(picture, path):
    """Whole or not at all: the server may read it, or another build, while it is written."""
    path.parent.mkdir(exist_ok=True)
    half = path.with_suffix(f'.{os.getpid()}.half')
    packed, how = indexed(picture)
    packed.save(half, 'PNG', optimize=True, **how)
    os.replace(half, path)


def save(name, piece, colours, folder='wall'):
    done = in_colours(piece, colours)
    red, green, blue = (done[..., channel] for channel in range(3))
    if (solid(done) & (red - green > 70) & (blue - green > 20)).any():
        raise SystemExit(f'{name}: magenta')
    written(picture_of(done), GAME / folder / f'{name}.png')

    return done


def cropped(on, middle=None):
    rows, columns = np.flatnonzero(solid(on).any(1)), np.flatnonzero(solid(on).any(0))
    left, past = columns[0], columns[-1] + 1
    if middle is not None:
        half = max(middle - FIRST - left, past - middle + FIRST)
        left, past = middle - FIRST - half, middle - FIRST + half

    return on[rows[0]:rows[-1] + 1, left:past], left + FIRST, rows[0]


def line_of(name, piece, column, row, in_the_galleries=False):
    height, width = piece.shape[:2]
    offset = column + SCREEN + width // 2
    rise = [rise for start, rise in RISES if start <= offset][-1]
    at = offset - GALLERIES if in_the_galleries else offset

    return f"[{at}, '{name}', {184 - rise - row - height}]  // {width} x {height}, column {column}, row {row}"
