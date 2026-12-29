"""The Naga Stair's two broken galleries, whole out of one painting (chatgpt/galleries), where they stand free, with
nothing of a wall behind them. The user's Pixelize makes the pixels, in one set of colours. Run it after
`pb_dress_day.py` and `pb_zone_stair_decks.py`, which make older ones under the same names.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_galleries.py
"""
import numpy as np
from PIL import Image

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes, quieter

# from the top of the painting: the deck, and its size in the game, a row for the moss over its walk line with it
GALLERIES = [('stPavilion112', (128, 65)), ('pbGalleryRoof80', (96, 49))]
COLOURS = 16
QUIET = 0.12, 0.94
# the painting is a little redder than the old gallery beside them
TONE = np.array([0.97, 0.985, 0.89])
# the last flight climbs before the pavilion's right pillar: from which column on, down to which row it shows
STEPS = {'stPavilion112': ((104, 57), (120, 49))}


def behind_steps(picture, steps):
    values = np.asarray(picture).copy()
    for column, foot in steps:
        values[foot:, column:] = 0

    return Image.fromarray(values, 'RGBA')


def toned(picture):
    values = np.asarray(picture).astype(float)
    values[..., :3] *= TONE

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def build():
    painted = toned(quieter(cleared(Image.open(MISSION / 'chatgpt/galleries.png')), *QUIET))
    places = sorted(boxes(painted), key=lambda box: box[1])
    parts = [(painted.crop(box), size) for box, (_, size) in zip(places, GALLERIES)]
    for (name, _), picture in zip(GALLERIES, pixelized('galleries', parts, COLOURS)):
        save(behind_steps(picture, STEPS.get(name, ())), f'decks/{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    build()
