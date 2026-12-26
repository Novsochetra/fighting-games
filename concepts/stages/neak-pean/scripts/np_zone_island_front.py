"""What grows before the Island's two lower corners, out of the light: the painted lotus at the left in its
four poses (`chatgpt/lotus-sway`), reeds at the right (`chatgpt/reeds-front`) that lean by a pixel, into
`dress/is-front-lotus-*` and `dress/is-front-reeds-*`. In the painter's colours, only darker, as they stand
in the bank's shade before the bright stone. Prints where each stands on the screen.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_front.py
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces, save
from np_jade_ink import inked
from np_settle import settled
from np_zone_island_kit import TALL, blank, lay, picture_of, unplummed, values_of

SHADE = (0.6, 0.74, 0.78)
WIDE = 384
# columns past the screen's sides that a shake of the camera bares
SPARE = 4
# where each stands: its left column and the row its foot is on, under the screen's last
LOTUS, REEDS = (-13, 240), (343, 228)


def shaded(picture):
    return inked(graded(unplummed(picture), SHADE, saturation=0.8))


def firm(poses):
    """Few colours, chosen for all the poses at once, so that none flickers."""
    strip = blank(sum(pose.width for pose in poses), max(pose.height for pose in poses))
    lefts = [sum(pose.width for pose in poses[:i]) for i in range(len(poses))]
    for left, pose in zip(lefts, poses):
        strip.paste(pose, (left, 0))

    strip = settled(strip, 0.025)

    return [strip.crop((left, 0, left + pose.width, pose.height)) for left, pose in zip(lefts, poses)]


def leaning(picture, beat):
    """The same reeds a pixel over from their middle up, and one more at their heads."""
    values = values_of(picture)
    reach = (0, 1, 2, 1)[beat]
    for row in range(picture.height):
        up = 1 - row / picture.height
        values[row] = np.roll(values[row], int(round(max(up - 0.25, 0) * reach * 1.3)), axis=0)

    return picture_of(values)


def stood(name, poses, place):
    """The poses cut to one box on the screen."""
    x, foot = place
    whole = [lay(blank(WIDE + SPARE * 2, TALL), pose, x + SPARE, foot) for pose in poses]
    boxes = [one.getbbox() for one in whole]
    lefts, tops, rights, _ = zip(*boxes)
    box = (min(lefts), min(tops), max(rights), TALL)
    for i, one in enumerate(whole):
        save(one.crop(box), f'dress/{name}-{i}.png')

    print(name, 'x', box[0] - SPARE + ((box[2] - box[0]) >> 1), 'y', box[1])


def build():
    lotus = pieces(painting(str(MISSION / 'chatgpt/lotus-sway.png')), smallest=400)
    tall = max(pose.height for pose in lotus)
    stood('is-front-lotus', firm([shaded(lay(blank(pose.width, tall), pose, 0, tall)) for pose in lotus]), LOTUS)
    reeds = firm([shaded(pieces(painting(str(MISSION / 'chatgpt/reeds-front.png')), smallest=400)[0])])[0]
    stood('is-front-reeds', [leaning(reeds, beat) for beat in range(4)], REEDS)


if __name__ == '__main__':
    build()
