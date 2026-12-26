"""What the False Naga spits, into `assets/sprites/fx/`: ChatGPT's `chatgpt/rework/x-shot.png` and, falling
steeply, `x-shot-b.png`, a pixel of the painter's to one of the road's, its water in the inks of the rest of the snake's (np_false_naga_water.py).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_shot.py
"""
import numpy as np
from PIL import Image

from np_false_naga_water import FX, PAINTED, stirred
from np_spray import REWORK, cells, rows, strip, water

WIDE, INKS = 146, 12
QUARTERS = [0, 384, 768, 1152]
EIGHT, FOUR = rows(QUARTERS, 384, (150, 420), (560, 890)), rows(QUARTERS, 384, (380, 660))


def is_hot(picture):
    colours = np.asarray(picture)[..., :3].astype(int)

    return (np.asarray(picture)[..., 3] > 0) & (colours[..., 0] - colours[..., 2] > 60)


def cooled(picture):
    """Its water in the snake's inks, what glows in it left as it is painted."""
    return Image.fromarray(np.where(is_hot(picture)[..., None], np.asarray(picture), np.asarray(stirred(picture))))


def shot(flying):
    hearts = [np.argwhere(is_hot(frame)) for frame in flying]
    spots = [tuple((heart.min(0) + heart.max(0)) // 2)[::-1] for heart in hearts]

    return strip(flying, (40, 38), (32, 24), spots, grown=2)


def burst(bursting):
    frames = [frame.crop((0, 0, frame.width, frame.getbbox()[3])) for frame in bursting]
    middles = [(frame.getbbox()[0] + frame.getbbox()[2]) // 2 for frame in frames]

    return strip(frames, (36, 32), (18, 30), [(x, frame.height - 1) for x, frame in zip(middles, frames)], grown=2)


def main():
    painted, falling = (cooled(water(REWORK / f'{name}.png', width=WIDE, count=INKS, on_stone=False)) for name in ('x-shot', 'x-shot-b'))
    eight = cells(painted, EIGHT, PAINTED)
    made = {'falseNagaShot': shot([*eight[:4], *cells(falling, FOUR, PAINTED)]), 'falseNagaShotBurst': burst(eight[4:])}
    for name, picture in made.items():
        picture.save(FX / f'{name}.png', optimize=True)
        print(name, picture.size)


if __name__ == '__main__':
    main()
