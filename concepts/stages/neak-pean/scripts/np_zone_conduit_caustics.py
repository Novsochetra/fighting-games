"""The water's light on the drain's wall, `fx/conduit-wallnet-0..7`, the wall's size and moving with it: the
painted nets of np-fx-caustics, seen aslant and dim, gathered just over the sump, the root hall's basin and
the cistern and gone a few courses up; none on the dry bays, and none in the wall's openings.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from np_art import BACKDROPS, painting
from np_water_tools import picture

SHEETS = Path.home() / 'ComfyUI-Shared/output/neak-pean'
FRAMES = 8
# the wall's columns seen behind each water as it stands in the screen's middle, the row of its line,
# how strong, and which net lies there: (from, to, row, share, net)
WATERS = [(252, 352, 176, 0.2, 0), (436, 560, 140, 0.28, 1), (566, 668, 176, 0.2, 0)]
REACH = 46
CAST = np.array((132, 206, 182), float)
# the net slides a little and comes back
SLIDE = (0, 1, 2, 3, 3, 2, 1, 0)


def aslant(net):
    """Five rows to three, the brightest kept, so no thin line of it is lost."""
    rows = np.arange(net.shape[0]) * 3 // 5

    return np.array([net[rows == row].max(0) for row in range(rows.max() + 1)])


def nets():
    """(both states of the first sheet, both of the second), each as how bright it is, 0 to 1."""
    out = []
    for name in ('np-fx-caustics', 'np-fx-caustics-b'):
        sheet = np.asarray(painting(str(SHEETS / f'{name}_00001_.png'), None, 64, False)).astype(float)
        light = np.where(sheet[..., :3].max(-1) > 60, sheet[..., :3].max(-1) / 255, 0)
        half = light.shape[1] // 2
        states = [light[:, :half], light[:, half:]]
        out.append([aslant(state[np.flatnonzero(state.max(1))][:, np.flatnonzero(state.max(0))]) for state in states])

    return out


NETS = nets()


def net_over(shape, frame):
    rows, columns = np.arange(shape[0])[:, None], np.arange(shape[1])[None]
    out = np.zeros(shape)
    for first, last, line, share, which in WATERS:
        net = NETS[which][frame // 2 % 2]
        laid = net[(line - rows) % net.shape[0], (columns + SLIDE[frame]) % net.shape[1]]
        near = np.interp(line - rows, [0, 3, 12, REACH], [0, 0.8, 1, 0])
        side = np.interp(np.minimum(columns - first, last - columns), [0, 26], [0, 1])
        # it thins out in four steps, not in a haze
        out = np.maximum(out, laid * np.ceil(near * side * 4) / 4 * share * (near * side > 0.12))

    return out


def build():
    wall = np.asarray(Image.open(BACKDROPS / 'conduit-drain.png').convert('RGBA'))[..., 3] > 0
    out = {}
    for frame in range(FRAMES):
        light = net_over(wall.shape, frame) * wall
        out[f'conduit-wallnet-{frame}'] = picture(np.dstack([CAST * light[..., None], np.where(light > 0, 255, 0)]))

    return out
