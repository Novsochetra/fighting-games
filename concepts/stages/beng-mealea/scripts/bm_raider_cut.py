"""A raider's poses, cut from a picture of six and shrunk to the size the other raiders are drawn at.

The pictures' own pixels are finer than the game's by half: cut to a width, a line one pixel thick is
there in one place and gone in the next. So a pose is shrunk here with its lines kept: what lies
inside its outline decides which pixels are its body, a crease that crosses a pixel wins it, and the
outline is laid round the body again, one pixel, whole.
"""
import numpy as np
from PIL import Image

from bm_pieces import grown
from bm_raider_inks import CLEAR
from bm_source import cleared

# the pictures' own outline is this many of their pixels thick, and none of it lighter than this
RIM = 3
OUTLINE_LIGHT = 28
# rows kept under the floor line, for a weapon that hangs lower than the feet
BELOW = 40


def without_leaks(figure):
    """Magenta mixed into an edge pixel leaves plum: it is the outline's or the crease's."""
    out = figure.copy()
    red, green, blue = (figure[..., part].astype(int) for part in range(3))
    plum = (red > green + 40) & (blue > green + 24) & (figure[..., 3] > 0)
    out[plum, :3] = (20, 6, 22)

    return out


def figure_in(picture, box):
    """What lies in the box, on the whole picture's canvas, so a pose keeps the picture's own rows
    and columns."""
    left, top, right, bottom = box
    only = np.zeros_like(picture)
    only[top:bottom, left:right] = picture[top:bottom, left:right]

    return without_leaks(only)


def figures(path, boxes):
    picture = np.asarray(cleared(Image.open(path)))

    return [figure_in(picture, box) for box in boxes]


def inside_outline(figure):
    """What the outline goes round: a thin pole keeps all of its light, which cutting the edge away
    by its width would break."""
    solid = figure[..., 3] > 0
    light = figure[..., :3] @ np.array([0.299, 0.587, 0.114])

    return solid & ~(grown(~solid, RIM + 1) & (light < OUTLINE_LIGHT))


def edges(figure):
    """Its left, top, right and bottom edges on the canvas."""
    rows, columns = np.nonzero(figure[..., 3])

    return columns.min(), rows.min(), columns.max() + 1, rows.max() + 1


def turned(figure, degrees, middle):
    """Turned to the left before it is shrunk, so no pixel is smeared."""
    if not degrees:
        return figure

    return np.asarray(Image.fromarray(figure).rotate(degrees, Image.NEAREST, center=middle))


def cell_ink(tones, inks, crease):
    """A pixel's ink: the one most of it has, or its darkest if a crease runs across it."""
    counts = np.bincount(tones, minlength=len(inks.dark))
    if counts[inks.dark].sum() >= crease * counts.sum():
        return np.where(inks.dark, counts, -1).argmax()

    return (np.where(inks.dark, 0, counts) * inks.loud).argmax()


def shrunk(figure, spot, step, inks, crease=0.42, cover=0.5):
    """The figure with every `step` pixels made one, as a grid of its raider's inks, CLEAR where
    nothing is; with it, where in the grid the canvas's `spot` (x, floor) lies. A sole's outline lies
    under the floor line, and no outline is on the grid yet."""
    body = inside_outline(figure)
    left, top, right, _ = edges(figure)
    ahead, up = int(np.ceil((spot[0] - left) / step)) + 1, int(np.ceil((spot[1] - top) / step)) + 1
    wide = ahead + int(np.ceil((right - spot[0]) / step)) + 1
    index = inks.of(figure[:, left:right, :3])
    grid = np.full((up + BELOW, wide), CLEAR)

    for y in range(up + BELOW):
        foot = spot[1] - RIM + (y - up + 1) * step
        band = slice(max(round(foot - step), 0), max(round(foot), 0))
        for x in range(wide):
            edge = spot[0] + (x - ahead) * step
            run = slice(max(round(edge), left), min(max(round(edge + step), left), right))
            inside = body[band, run]
            if inside.sum() >= cover * step * step:
                tones = index[band, slice(run.start - left, run.stop - left)][inside]
                grid[y, x] = cell_ink(tones, inks, crease)

    return grid, (ahead, up)
