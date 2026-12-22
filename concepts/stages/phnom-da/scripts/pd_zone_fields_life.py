"""The dragonflies over the rice, and the egret of the fields, which stands on the rick over the raider it
gives away: the dressing's heron, that also looks back over its shoulder and preens. 0 it stands, 1 draws its
neck in, 2 looks back, 3 and 4 preens."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, home

FEATHER = {'k': (14, 14, 16), 'c': (66, 74, 72), 'd': (194, 191, 161), 'w': (236, 233, 208), 'h': (143, 145, 121),
           'e': (72, 54, 16), 'f': (98, 80, 26)}
# the neck bent back on itself, the bill in the feathers of the back; rows 3 to 8 of the picture
PREENS = (['................kkk..........', '..............kkdddk.........', '............kkddkcdk.........',
           '..........effedk.kcdk........', '............kkk..kcdb........'.replace('b', 'k'), '.................cdk.........'],
          ['................kkk..........', '..............kkdddk.........', '.............kddkcdk.........',
           '...........fedkk.kcdk........', '..........effkk..kcdk........', '.................cdk.........'])
NECK = (0, 9)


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


def preening(stood, rows):
    out = stood.copy()
    out[slice(*NECK)] = 0
    for j, row in enumerate(rows):
        for i, letter in enumerate(row):
            if letter != '.':
                out[3 + j, i - 2] = (*FEATHER[letter], 255)

    return out


def amber(frame):
    """The dressing's red dragonfly in the fields' own straw gold: one thing alone is red here, the krama."""
    pixels = np.asarray(Image.open(home(f'dress/dragonfly-{frame}.png')).convert('RGBA')).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    body = (pixels[..., 3] > 0) & (red > green + 40)
    tone = red[body][:, None] / 255
    pixels[body, :3] = (np.array((222, 172, 78)) * (0.25 + 0.75 * tone)).round().astype(np.uint8)

    return Image.fromarray(pixels)


def life_pieces():
    stood = heron(0)
    frames = [stood, heron(1), looking_back(stood), *(preening(stood, rows) for rows in PREENS)]

    egrets = {f'fields-egret-{i}': Image.fromarray(frame) for i, frame in enumerate(frames)}

    return {**egrets, **{f'fields-dragonfly-{frame}': amber(frame) for frame in range(4)}}
