"""Where each pose stands in its raider's pictures: its box, the column his feet stand round, the row
under his soles, and `step`, how many of the picture's pixels make one of the game's, set so that he
is as big in both pictures."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bm_raider_cut import figures, shrunk, turned
from bm_raider_inks import INKS

PICTURES = Path(__file__).resolve().parents[1] / 'chatgpt'


def boxes(rows, above, below):
    """Two rows of three, by the row between them and the two columns between each three."""
    top, bottom = ((0, rows), (rows, 1024))

    return [
        (left, high, right, low)
        for (high, low), cuts in ((top, above), (bottom, below))
        for left, right in zip((0, *cuts), (*cuts, 1536))
    ]


RAIDERS = dict(
    vaulter=[
        dict(file='vaulter-run', step=6.5, boxes=boxes(470, (512, 1024), (512, 1024)), poses=dict(
            planted=(262, 418), push=(750, 418), flight=(1240, 418), reach=(290, 948), stance=(714, 950), hit=(1206, 950),
        )),
        dict(file='vaulter-fight', step=6.5, boxes=boxes(470, (460, 1150), (500, 990)), poses=dict(
            drawn=(266, 433), lunge=(658, 433), hang=(1240, 433), over=(290, 640), landed=(698, 970), lying=(1246, 954),
        )),
    ],
    sawyer=[
        dict(file='sawyer-walk', step=7.0, boxes=boxes(500, (512, 1024), (512, 1024)), poses=dict(
            wide=(224, 441), heel=(712, 441), trail=(1224, 441), knee=(196, 964), stance=(710, 964), hit=(1218, 964),
        )),
        dict(file='sawyer-fight', step=7.0, boxes=boxes(500, (450, 1000), (450, 980)), poses=dict(
            raised=(230, 438), hacked=(668, 438), pushed=(1182, 436), pulled=(226, 944), thrown=(712, 900), lying=(1246, 946),
        )),
    ],
    thornman=[
        dict(file='thornman-walk', step=6.05, boxes=boxes(480, (490, 1000), (460, 1000)), poses=dict(
            wide=(154, 436), lift=(690, 436), trail=(1190, 436), pass_=(166, 948), stance=(646, 948), hit=(1172, 950),
        )),
        dict(file='thornman-fight', step=6.05, boxes=boxes(500, (440, 1050), (500, 1100)), poses=dict(
            drawn=(152, 464), shove=(640, 464), overhead=(1258, 464), thrown=(250, 900), lying=(776, 966), hurdle=(1264, 974),
        )),
    ],
)


def shrunken(name, wanted=None):
    """Every pose of a raider by its name: its grid of inks and where in it his feet stand."""
    found = {}
    for picture in RAIDERS[name]:
        spots = picture['poses']
        if wanted and not set(wanted) & set(spots):
            continue

        cut = figures(PICTURES / f'{picture["file"]}.png', picture['boxes'])
        for pose, figure in zip(spots, cut):
            if not wanted or pose in wanted:
                found[pose] = shrunk(figure, spots[pose], picture['step'], INKS[name])

    return found


def inside(figure, shapes):
    """The figure's pixels inside any of the shapes, told in the picture's own pixels."""
    sheet = Image.new('1', (figure.shape[1], figure.shape[0]))
    for shape in shapes:
        ImageDraw.Draw(sheet).polygon(shape, fill=1, outline=1)

    return np.asarray(sheet)


def part_of(figure, rub, only):
    """A figure without what lies in the shapes to rub out, or nothing but what lies in `only`."""
    out = figure.copy()
    out[inside(figure, rub) | (~inside(figure, only) if only else False)] = 0

    return out


def leaning(name, pose, degrees, middle, rub=(), only=()):
    """One pose, or a part of it, turned to the left round a point of its picture."""
    for picture in RAIDERS[name]:
        if pose in picture['poses']:
            cut = figures(PICTURES / f'{picture["file"]}.png', picture['boxes'])
            figure = part_of(cut[list(picture['poses']).index(pose)], rub, only)
            return shrunk(turned(figure, degrees, middle), picture['poses'][pose], picture['step'], INKS[name])

    raise KeyError(pose)
