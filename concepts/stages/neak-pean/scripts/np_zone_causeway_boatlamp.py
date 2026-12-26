"""The boat house's painted lamp burning: eight frames cut from the finished dress/cw-boathouse.png.

    ~/flux3-env/bin/python np_touch.py lay                       # the flame is mended by hand, so lay that first
    ~/flux3-env/bin/python np_zone_causeway_boatlamp.py

The flame's own pixels duck and lean by one, and the light round it falls a shade with them.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, save

# in the picture of the boat house
LAMP = (70, 14, 86, 26)
# in the lamp's own frame: the flame, and how far its light is seen to change
FLAME = (5, 3, 10, 8)
HEART, NEAR = (7.5, 6), 6.2
SHADES = ('3e2d27', '4b362b', '533a2e', '5d4333', '694b37', '78583e', '856544', '91744e', '9e8f6b', 'c19f6d')
# each beat: the flame's step right, its step down, and whether the light falls a shade
BEATS = ((0, 0, False), (0, 0, False), (0, 1, True), (0, 0, False),
         (1, 0, False), (0, 0, False), (0, 1, True), (-1, 0, True))


def colour(word):
    return tuple(int(word[i:i + 2], 16) for i in (0, 2, 4))


def darker(pixels):
    """The light near the flame one shade down its own ramp, the lamp's bowl left as it is."""
    out = pixels.copy()
    ramp = [colour(word) for word in SHADES]
    below = dict(zip(ramp[1:], ramp[:-1]))
    rows, columns = np.mgrid[:pixels.shape[0], :pixels.shape[1]]
    near = np.hypot(columns - HEART[0], rows - HEART[1]) < NEAR
    for y, x in zip(*np.nonzero(near)):
        out[y, x, :3] = below.get(tuple(int(part) for part in pixels[y, x, :3]), pixels[y, x, :3])

    return out


def moved(pixels, right, down):
    """The flame's upper part a pixel over: its foot stays in the bowl."""
    left, top, end, foot = FLAME
    out = pixels.copy()
    flame = pixels[top:foot, left:end]
    tip = 3 if right else foot - top - 1
    for y in range(tip):
        for x in range(end - left):
            source = flame[max(y - down, 0), min(max(x - right, 0), end - left - 1)]
            out[top + y, left + x] = source

    return out


def frames():
    house = Image.open(BACKDROPS / 'dress/cw-boathouse.png').convert('RGBA')
    lamp = np.asarray(house.crop(LAMP))
    for right, down, low in BEATS:
        beat = moved(lamp, right, down)
        yield Image.fromarray(darker(beat) if low else beat)


if __name__ == '__main__':
    for i, frame in enumerate(frames()):
        print(save(frame, f'dress/cw-boat-lamp-{i}.png').name, frame.size)
