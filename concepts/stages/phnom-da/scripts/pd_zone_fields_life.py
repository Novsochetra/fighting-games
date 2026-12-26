"""The dragonflies over the rice, and the egret of the fields, which stands on the rick over the raider it
gives away: the dressing's heron, that also looks back over its shoulder. 0 it stands, 1 draws its neck in,
2 looks back."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_painted import animal, packed

DRAGONFLY_BEATS = (0, 2, 3, 2)


def heron(frame):
    return np.asarray(Image.open(BACKDROPS / f'dress/heron-{frame}.png').convert('RGBA')).copy()


def looking_back(stood):
    """The head turned over the shoulder: its rows mirrored about the neck."""
    out = stood.copy()
    out[:5] = 0
    for row in range(5):
        for column in range(12, 26):
            if stood[row, column, 3]:
                out[row, 31 - column] = stood[row, column]

    return out


def dragonfly(frame):
    """In the fields' own straw gold: one thing alone is red here, the krama."""
    return packed((11, 11), (animal('pv-life-insects', DRAGONFLY_BEATS[frame], width=11, sat=0.85), 0, 10))


def life_pieces():
    stood = heron(0)
    egrets = {f'fields-egret-{i}': Image.fromarray(frame) for i, frame in enumerate((stood, heron(1), looking_back(stood)))}

    return {**egrets, **{f'fields-dragonfly-{frame}': dragonfly(frame) for frame in range(4)}}
