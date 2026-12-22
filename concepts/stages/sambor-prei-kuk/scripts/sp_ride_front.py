"""What passes close in front of the Dig's rides, each hung from something: ledges of dark earth that stand in from
the screen's sides with roots or leaves over their lips, and the hoist's guide poles, each stood on a proud stone and
lashed to putlogs let into the wall.

dress/ride-ledge-l|r        a ledge from the left side and from the right, the fig's roots under it; sp_ride_fall.py lays
                            its own down the fall, the upper ones under creepers
sp-hoist-rail-low, sp-hoist-rail   the poles of the two hoists, whole from putlog to putlog

Run: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_ride_front.py
"""
import numpy as np

from sp_zone_dig_draw import LOG, SHADE, fill, lay, lit_edges, save

# near the eye and out of the light: the shade's own dark, a little of each thing's colour left
NEAR = 0.5
ROOTS = [(26, 34, 36), (66, 72, 64), (116, 118, 94)]
LEAVES = [(22, 34, 28), (44, 60, 38), (82, 94, 50)]


def lip(width, height, random):
    """A ledge that grows out of the screen's left side: thick there, broken to nothing at its end."""
    xs = np.arange(width)
    top = np.rint(4 + 3 * np.sin(xs / 9 + 1) + 5 * (xs / width) ** 2) + np.repeat(random.integers(0, 3, width // 4 + 1), 4)[:width]
    foot = np.rint(height * (1 - 0.72 * (xs / width) ** 1.3)) - np.repeat(random.integers(0, 6, width // 5 + 1), 5)[:width]
    rows = np.arange(height)[:, None]
    earth = fill()[60:60 + height, 200:200 + width].copy()
    earth[..., :3] = earth[..., :3] * NEAR + SHADE * 0.35
    earth[..., 3] = np.where((rows >= top) & (rows < foot), 255, 0)

    return lit_edges(earth, 26), foot.astype(int)


def strand(canvas, start, long, tones, random):
    """One root down from under the lip, lit on its left, thinning, with a slow bend of its own."""
    y, x = start
    bend, phase = random.uniform(0.8, 2.2), random.uniform(0, 6)
    for i in range(long):
        left = int(round(x + bend * (np.sin(i / 14 + phase) - np.sin(phase))))
        wide = (tones[2], tones[1], tones[0]) if i < long * 0.6 else (tones[2], tones[0]) if i < long * 0.88 else (tones[1],)
        for dx, tone in enumerate(wide):
            if y + i < canvas.shape[0] and 0 <= left + dx < canvas.shape[1]:
                canvas[y + i, left + dx] = (*tone, 255)


def leafed(canvas, random):
    """Leaves in pairs down every strand, so it is a creeper and not a root."""
    solid = np.argwhere(canvas[..., 3] > 0)
    for y, x in solid[random.random(len(solid)) < 0.34]:
        tone = LEAVES[int(random.integers(0, 3))]
        for dy, dx in ((0, -2), (0, -1), (1, -2), (0, 2), (1, 1), (1, 2)):
            if random.random() < 0.7 and 0 <= y + dy < canvas.shape[0] and 0 <= x + dx < canvas.shape[1]:
                canvas[y + dy, x + dx] = (*tone, 255)


def ledge(seed, leaves=False):
    random = np.random.default_rng(seed)
    width, height = 58, 30
    earth, foot = lip(width, height, random)
    out = np.zeros((132, width, 4))
    for x in np.sort(random.choice(np.arange(1, 46), 9, replace=False)):
        long = int((96 - 1.6 * x) * random.uniform(0.4, 1))
        strand(out, (int(foot[x]) - 4, int(x)), long, LEAVES if leaves else ROOTS, random)

    if leaves:
        leafed(out, random)

    lay(out, earth, (0, 0))

    return out


BAMBOO = [(46, 34, 30), (96, 70, 48), (142, 106, 70), (178, 140, 94)]
LASH = [(70, 54, 42), (150, 120, 80)]
STONE = [(26, 32, 36), (54, 54, 52), (88, 80, 70), (124, 110, 90), (166, 148, 118)]
# the stone a pole stands on, below its foot
SHELF = 9


def socket(canvas, row):
    """The hole a log goes into: a brick knocked out, dark behind the log, the course under it lit along its lip."""
    canvas[row - 4:row + 11, 1:10] = (*STONE[0], 255)
    canvas[row - 5, 2:9] = (*STONE[1], 255)
    canvas[row + 11, 1:10] = (*STONE[3], 255)
    canvas[row + 12, 2:8] = (*STONE[2], 255)


def shelf(canvas, top):
    """The proud stone a pole's foot stands on, its underside cut back to the wall, the foot's shade beside it."""
    for i, tone in enumerate((4, 3, 2, 2, 2, 1, 1, 0, 0)):
        left, right = 3 + max(0, i - 5), 25 - max(0, i - 5) * 2
        canvas[top + i, left:right] = (*STONE[tone], 255)
        canvas[top + i, right - 4:right] = (*STONE[max(0, tone - 1)], 255)

    canvas[top, 18:23] = canvas[top + 1, 18:21] = (*STONE[1], 255)


def putlog(canvas, row, random):
    """A log let into the wall behind the pole, its near end sawn, two turns of rope round the pair."""
    socket(canvas, row)
    for x in range(3, canvas.shape[1]):
        light = 0.42 if x < 5 else 0.68 if x < 8 else 1
        for i in range(8):
            tone = LOG[4] if i == 0 else LOG[3] if i < 3 else LOG[2] if i < 6 else LOG[0]
            canvas[row + i, x] = (*(np.array(tone) * light), 255)

    canvas[row + 1:row + 7, -2:, :3] = LOG[4]
    for step in range(12):
        for turn in (0, 5):
            y, x = row - 2 + step, 9 + (step + turn) % 11
            canvas[y, x] = (*LASH[1], 255)
            canvas[y, x + 1] = (*LASH[0], 255)


def rail(height, putlogs, seed):
    """One bamboo pole stood on a stone of the wall, its joints a hand and a half apart, a little out of true."""
    random = np.random.default_rng(seed)
    canvas = np.zeros((height + SHELF, 30, 4))
    joint = 12
    for y in range(6, height):
        x = 11 + int(round(0.9 * np.sin(y / 60)))
        if y == joint:
            joint += int(random.integers(17, 24))

        for i, tone in enumerate((1, 3, 2, 2, 2, 1, 0)):
            tone = max(0, tone - 1) if y in (joint - 1, joint) else tone
            canvas[y, x + i] = (*BAMBOO[tone], 255)

    for row in putlogs:
        putlog(canvas, row, random)

    shelf(canvas, height)
    canvas[..., :3] = canvas[..., :3] * 0.8

    return canvas


def main():
    save(ledge(11), 'dress/ride-ledge-l')
    save(ledge(15)[:, ::-1], 'dress/ride-ledge-r')
    save(rail(176, (10, 156), 3), 'sp-hoist-rail-low')
    save(rail(392, (10, 128, 252, 372), 4), 'sp-hoist-rail')


if __name__ == '__main__':
    main()
