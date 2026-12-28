"""What stands in the hollows of the Dry Baray's bank, cut from ChatGPT's paintings (chatgpt/baray-*.png, dike-arch.png):
each at the size of its opening in the grid. Its water and its flames move by turns of their own painted pixels."""
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

from bc_art import MISSION, painting, pieces, save, trimmed
from bc_zone_baray import parted

COLOURS = 32


def halves(name, wide):
    """the two pieces of a painting, left and right, `wide` game pixels across each"""
    source = Image.open(MISSION / 'chatgpt' / f'{name}.png')
    own = pieces(painting(MISSION / 'chatgpt' / f'{name}.png', source.width // 4, COLOURS), smallest=400)
    across = max(piece.width for piece in own)
    whole = painting(MISSION / 'chatgpt' / f'{name}.png', round(source.width / 4 * wide / across), COLOURS)

    return pieces(whole, smallest=150)


def part_of(name, box, wide):
    """one part of a painting, so what is in it is large enough to read at the game's size"""
    with tempfile.TemporaryDirectory() as folder:
        cut = Path(folder) / f"{name}-{'-'.join(map(str, box))}.png"
        Image.open(MISSION / 'chatgpt' / f'{name}.png').convert('RGB').crop(box).save(cut)

        return painting(cut, wide, COLOURS, keyed=False)


def one(name, wide):
    return trimmed(painting(MISSION / 'chatgpt' / f'{name}.png', wide, COLOURS))


FRAMES = 4
SWAYS = (0, 1, 2, 1)


def is_water(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (green > red + 6) & (blue > red - 8) & (values[..., 3] > 0)


def fallen(values, box, frame):
    """water that falls in the box: its painted streaks go down it, once round in all the frames"""
    left, top, right, bottom = box
    part = values[top:bottom, left:right].copy()
    wet = is_water(part) | (part[..., :3].min(axis=2) > 170)
    rolled = np.roll(part, (bottom - top) * frame // FRAMES, axis=0)
    both = wet & np.roll(wet, (bottom - top) * frame // FRAMES, axis=0)
    part[both] = rolled[both]
    values[top:bottom, left:right] = part


def rippled(values, top, frame):
    """still water from row `top` down: each row goes a little to one side and back, its neighbour the other way"""
    for y in range(top + 1, values.shape[0]):
        values[y] = np.roll(values[y], SWAYS[frame] * (1 if y % 2 else -1), axis=0)


def flickered(values, box, frame):
    """a flame's tip leans over and back, and is a pixel lower while it leans"""
    left, top, right, bottom = box
    if frame % 2:
        part = values[top:bottom, left:right][:, ::-1].copy()
        values[top:bottom, left:right] = part


def moving(picture, falls=(), flames=(), pool=None):
    frames = []
    for frame in range(FRAMES):
        values = np.asarray(picture).copy()
        for box in falls:
            fallen(values, box, frame)
        for box in flames:
            flickered(values, box, frame)
        if pool:
            rippled(values, pool, frame)
        frames.append(Image.fromarray(values))

    return frames


def written(name, frames):
    for part, pictures in (parted(name, frames) if len(frames) > 1 else {name: frames}).items():
        for i, picture in enumerate(pictures):
            save(picture, f"dress/{part}{f'-{i}' if len(pictures) > 1 else ''}.png")
    print(name, frames[0].size, len(frames[0].getcolors(4096)) - 1, 'colours')


if __name__ == '__main__':
    culvert, conduit = halves('baray-hollows-1', 88)
    store = part_of('baray-hollows-2', (150, 190, 975, 655), 84)
    buried = part_of('baray-hollows-2', (1270, 210, 2010, 640), 84)
    written('bz-culvert', moving(culvert, falls=[(60, 19, 66, 41), (49, 42, 56, 49)], flames=[(23, 29, 30, 35), (17, 36, 20, 38), (32, 37, 36, 39)], pool=49))
    written('bz-conduit', moving(conduit, falls=[(42, 26, 49, 46)], pool=48))
    written('bz-store', moving(store, flames=[(34, 13, 41, 19)]))
    written('bz-buried', [buried])
    outlet = halves('baray-outlet', 88)[0]
    written('bz-outlet', moving(outlet, flames=[(7, 23, 11, 27), (16, 25, 20, 28)], pool=49))
    written('bz-dike-arch', [one('dike-arch', 108)])
