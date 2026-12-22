"""The far landing's bank, the last ground of the ride: the moat's own blocks laid whole under the walk line, each
with the sun on its upper left and its joints in blue-teal shade, the lip over them hanging in ragged points.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_bank.py     dress/pass-bank.png, pass-block.png
"""
import numpy as np

from sp_art import save
from sp_layers_west_kit import folded, image
from sp_zone_raft_blocks import block

# it lies from 953 along the zone, its last row at the bottom of the screen
WIDTH, HEIGHT, WALK = 186, 42, 10
# how far each course runs on into the causeway's own dark wall, stone by stone, and where its kerb takes over
RUNS_ON, KERBED = (152, 166, 184, 172), 146
# (from this column, how high the ground stands there): the zone's steps, a kerb running on a little under the next
STEPS = [(0, 0), (53, 8), (85, 16), (121, 8), (138, 0)]
# the rows its grassed kerb takes under the walk line
KERB = 8
JOINT, DEEP = np.array((46.0, 72.0, 82.0)), np.array((34.0, 56.0, 68.0))
# laterite and the worn grey blocks among it, from the sun on their upper edge to the teal under them
RED = [(212, 144, 100), (172, 98, 72), (144, 76, 60), (116, 64, 56), (80, 62, 64), (54, 72, 82)]
GREY = [(218, 204, 154), (176, 166, 128), (144, 140, 114), (112, 114, 102), (80, 94, 96), (54, 76, 86)]
# the same red in the causeway's shade, and its joints
DUSK, DUSK_JOINT = [(150, 80, 66), (122, 60, 54), (100, 50, 50), (78, 44, 50), (54, 42, 50), (34, 42, 54)], np.array((28.0, 38.0, 52.0))
HUNG = [(126, 108, 74), (84, 86, 66), (48, 72, 72)]


def tops():
    out = np.zeros(WIDTH, int)
    for start, rise in STEPS:
        out[start:] = WALK - rise + KERB

    return np.maximum(out, 0)


def dusk(x):
    # how far into the causeway's shade a column lies: from none under the niche to all of it at the bank's end
    return np.clip((x - 104) / 56, 0, 1)


def wall(rng):
    """uneven courses, no two stones as long as each other, no joint over a joint; the last of each goes in among the
    causeway's own stones, and `packed` is what earth fills between them"""
    out, packed = np.zeros((HEIGHT, WIDTH, 4)), np.zeros((HEIGHT, WIDTH), bool)
    y, number = 1, 0
    while y < HEIGHT:
        course = int(rng.integers(11, 15))
        x, last = -int(rng.integers(0, 14)), 0
        while x < RUNS_ON[number] - 12:
            wide = int(rng.integers(14, 29))
            # it goes into the shade toward the causeway's own ground, a stone at a time
            share = dusk(x + wide / 2)
            ramp = np.array(GREY if rng.random() < 0.34 * (1 - share) else RED) * (1 - share) + np.array(DUSK) * share
            stone = block(wide, course, ramp, rng, share * 0.7)
            left, right, foot = max(0, x), min(WIDTH, x + wide), min(HEIGHT, y + course)
            part = stone[:foot - y, left - x:right - x]
            out[y:foot, left:right][part[..., 3] > 0] = part[part[..., 3] > 0]
            last = x
            x += wide + int(rng.integers(0, 2))

        packed[y - 1:y + course, :last] = True
        y, number = y + course, number + 1

    return out, packed


def jointed(out, packed):
    # earth packed between the stones: cool, a tone deeper right under each of them and toward the causeway
    empty = packed & (out[..., 3] == 0)
    under = empty & np.roll(out[..., 3] > 0, 1, axis=0)
    share = np.round(dusk(np.arange(WIDTH)) * 4)[None, :, None] / 4
    for where, tone in ((empty, JOINT), (under, DEEP)):
        shaded = np.broadcast_to(tone * (1 - share) + DUSK_JOINT * share, (*empty.shape, 3))
        out[where, :3] = shaded[where]
        out[where, 3] = 255


def lip(out, line, rng):
    """what hangs from the kerb: roots and moss in points of many lengths, and its shade on the stones"""
    x = 0
    while x < KERBED:
        wide, long = int(rng.integers(4, 11)), int(rng.integers(2, 10))
        for i in range(min(wide, KERBED - x)):
            reach = round(long * (1 - abs(i - wide * 0.4) / wide * 1.5) + rng.uniform(-0.8, 0.8))
            for down in range(min(max(1, reach) + 3, HEIGHT - line[x + i])):
                y = line[x + i] + down
                if down < max(1, reach):
                    out[y, x + i, :3] = HUNG[min(2, down * 3 // max(3, reach) + (i > wide * 0.6))]
                else:
                    out[y, x + i, :3] = out[y, x + i, :3] * 0.62 + DEEP * 0.38

        x += wide + int(rng.integers(0, 6))


def wetted(out):
    # the moat's stain along the foot by the water
    for x in range(30):
        out[HEIGHT - 20 + x // 3:, x, :3] = out[HEIGHT - 20 + x // 3:, x, :3] * 0.72 + DEEP * 0.28


def bank():
    rng = np.random.default_rng(17)
    (out, packed), line = wall(rng), tops()
    jointed(out, packed)
    lip(out, line, rng)
    wetted(out)
    for x in range(WIDTH):
        out[:line[x], x] = 0

    return image(out)


def fallen(rng):
    """a block of it that lies on the bank, one corner sunk in, its cool shade beside it on the ground"""
    wide, tall = 21, 13
    out = np.zeros((tall + 1, wide + 5, 4))
    stone = block(wide, tall, RED, rng)
    for x in range(wide):
        # it leans to the right: its foot goes down a row at a time into the earth
        drop = x // 9
        solid = stone[:tall + 1 - drop, x, 3] > 0
        out[drop:drop + len(solid), x][solid] = stone[:len(solid), x][solid]

    for x in range(3, wide + 5):
        for y in (tall - 1, tall):
            if out[y, x, 3] == 0 and x + (tall - y) * 2 < wide + 4 + y % 2:
                out[y, x] = (*DEEP, 255)

    return image(out)


if __name__ == '__main__':
    for name, picture in (('bank', bank()), ('block', fallen(np.random.default_rng(8)))):
        done = folded(picture, 40)
        save(done, f'backdrops/sambor-prei-kuk/dress/pass-{name}.png')
        print(name, done.size)
