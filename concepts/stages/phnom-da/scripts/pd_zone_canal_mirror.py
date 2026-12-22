"""What stands in the old canal lies on it too: its own picture turned over, half as tall, torn into level
strokes that open and close from beat to beat and thin toward the eye; and the straw break in the cloud, laid
on the near water while the ferry is still under it. Drawn over the flood's front, which hides what is
under it."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_fx_tools import long_runs, looped
from pd_zone_canal_drowned import on_silt
from pd_zone_canal_things import drawn

# the first row of the flood's front, where these take over from each thing's own picture, and how many rows
# they reach
TOP, DEEP = 197, 17
SQUASH = 1.9


def on_the_water(picture, line, stands, frame, strength=0.92):
    """The reflection of `picture`, whose water lies on its row `line`, the world's row `stands`."""
    pixels = np.array(picture)
    width = pixels.shape[1]
    out = drawn(width, DEEP)
    torn = looped((DEEP, width), 15, 0.8, 811, frame)
    swing = np.round(1.4 * np.sin(np.arange(DEEP) * 1.9 + frame * np.pi / 2)).astype(int)
    for row in range(DEEP):
        away = TOP + row - stands
        if away < 0:
            continue

        source = line - 2 - round(away * SQUASH)
        if source < 0:
            break

        share = row / DEEP
        shown = long_runs((torn[row] > share * 1.1 - 0.62)[None], 3)[0]
        line_of = np.roll(pixels[source], swing[row], 0)
        solid = shown & (line_of[:, 3] > 200)
        out[row, solid, :3] = on_silt(line_of)[solid]
        out[row, solid, 3] = round(255 * strength * (1 - share * 0.6))

    return picture_of(out)


STRAW = [(232, 222, 182), (206, 194, 150)]
# the rows it lies on: beyond the hulls, and nearer than they are
STRAW_ROWS = {'beyond': (187, 9), 'near': (201, 13)}


def straw_on_water(which, frame, width=420):
    """Level strokes of the pale sky, thick under its brightest part, thinning to both sides and toward the
    eye."""
    top, deep = STRAW_ROWS[which]
    strokes = looped((deep, width), 30, 0.7, 700 + top, frame)
    across = np.exp(-(((np.arange(width) - 190) / 130) ** 2))[None]
    down = np.interp(top + np.arange(deep), [183, 187, 213], [0.7, 1, 0.15])[:, None]
    share = across * down
    solid = long_runs(strokes > 0.72 - share * 0.9, 4)
    out = np.zeros((deep, width, 4))
    out[..., :3] = np.where((strokes > 1.1 - share * 0.8)[..., None], STRAW[0], STRAW[1])
    out[..., 3] = np.where(solid, np.round(share * 5) / 5 * 190, 0)

    return picture_of(out)
