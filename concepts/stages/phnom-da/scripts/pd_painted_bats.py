"""What flies in Phnom Da's dark, cut from the paintings of the bat caves of other missions: a bat that hangs asleep
till a hero comes near, those that wheel and those that pass, and the moths about a lamp."""
import numpy as np
from PIL import Image

from pd_painted import FLIP, animal, packed

# the cave's own dark, brown and violet
DARK = dict(sat=0.5, light=0.8, air=(48, 38, 52), share=0.2)
# painted as small as the game shows them, so none is made smaller
UP, DOWN = ('bk-life-bats', 4, (8, 11, 23, 21)), ('bk-life-bats', 4, (0, 0, 14, 10))
HALF, ASLEEP = ('bk-life-bats', 4, (17, 22, 31, 32)), ('pd-life-bats', 10, None)


def seen(pose):
    sheet, number, box = pose

    return animal(sheet, number, box=box, **DARK)


def bat(frame):
    """One bat's frames: asleep, stirring, let go, wings up, wings down."""
    asleep = seen(ASLEEP)
    poses = ((asleep, 2, 8), (asleep.transpose(FLIP), 2, 9), (seen(DOWN), 0, 10), (seen(UP), 0, 12), (seen(DOWN), 0, 11))

    return packed((15, 13), poses[frame])


def flock(frame, frames=8):
    """Four bats round a ring of air, each on its own beat and height, wings beating."""
    width, height = 96, 44
    placed = []
    for i, (wide, tall, lag, tilt) in enumerate(((40, 13, 0.0, 0.2), (34, 10, 0.31, -0.3), (44, 15, 0.55, 0.1),
                                                  (30, 9, 0.8, -0.1))):
        turn = (frame / frames + lag) * 2 * np.pi
        x = width / 2 + np.cos(turn) * wide - 4
        y = height / 2 + np.sin(turn) * tall + np.cos(turn) * wide * tilt * 0.2 - 3
        way = seen(UP if (frame + i) % 2 else DOWN)
        placed.append((way, int(np.clip(x, 0, width - 10)), int(np.clip(y, 0, height - 10)) + 9))

    return packed((width, height), *placed)


SKY_BAT = (100, 76)
SKY_FRAMES = 11


def sky_bat(frame):
    """Frame 0 is the empty air it rests on; on the others a bat comes up from the right under the hole
    and goes out through it, wings beating."""
    if not frame:
        return Image.new('RGBA', SKY_BAT)

    share = (frame - 1) / (SKY_FRAMES - 2)
    x = 90 - 62 * share + 6 * np.sin(share * np.pi)
    y = 66 - 80 * share ** 1.15
    way = seen(UP if frame % 2 else DOWN)

    return packed(SKY_BAT, (way, round(x) - 6, round(y) + 8))


def spots_of(random, count, size):
    width, height = size
    taken = []
    while len(taken) < count:
        x = int(np.clip(random.normal(0.5, 0.23), 0.02, 0.98) * (width - 16))
        y = int(np.clip(random.normal(0.45, 0.24), 0, 1) * (height - 12)) + 10
        if all(abs(x - near_x) > 12 or abs(y - near_y) > 8 for near_x, near_y in taken):
            taken.append((x, y))

    return taken


def passing(size, count, seed):
    """Four frames of a flock that passes the hoist, every bat on a beat of its own and darting a pixel or two."""
    random = np.random.default_rng(seed)
    beats = [seen(pose) for pose in (UP, HALF, DOWN, HALF)]
    spots = [(spot, int(random.integers(0, 4))) for spot in spots_of(random, count, size)]
    frames = []
    for frame in range(4):
        placed = []
        for (x, y), beat in spots:
            dart = round(np.sin((frame + beat) / 2 * np.pi) * 1.5)
            placed.append((beats[(frame + beat) % 4], x + dart, y + (frame + beat) % 2))
        frames.append(packed(size, *placed))

    return frames


def moths(frame, frames=12):
    """Three moths on loops of their own about the lamp, wings open on one beat and shut on the next."""
    placed = []
    for i, (wide, tall, lag, turns) in enumerate(((13, 8, 0.0, 1), (9, 12, 0.37, -1), (16, 6, 0.7, 2))):
        turn = (frame / frames * turns + lag) * 2 * np.pi
        x = int(round(19 + np.cos(turn) * wide + np.sin(turn * 2) * 2))
        y = int(round(16 + np.sin(turn) * tall + np.cos(turn * 3)))
        way = animal('kr-life-village', 10 if (frame + i) % 2 else 11, by=2, light=0.92)
        placed.append((way.transpose(FLIP) if np.sin(turn) * turns > 0 else way, x - 3, y + 3))

    return packed((40, 34), *placed)
