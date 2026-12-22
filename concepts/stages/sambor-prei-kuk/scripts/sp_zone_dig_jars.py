"""What the raiders keep in the Dig's unlit openings (sp_zone_dig_rooms.py), drawn as the shade shows it: clay jars, cloth
folded and hung, straw hats, a dove asleep on straw. Lit a little on the left, blue-teal down the right.
"""
import numpy as np

CLAY = [(152, 112, 80), (118, 82, 60), (84, 62, 52), (46, 52, 56)]
GLAZE = [(132, 128, 100), (96, 98, 82), (66, 74, 70), (40, 50, 56)]
CLOTHS = {
    'red': [(144, 88, 64), (112, 66, 52), (72, 50, 48)],
    'cream': [(168, 154, 122), (128, 118, 98), (78, 82, 78)],
    'ochre': [(150, 118, 70), (116, 90, 58), (74, 66, 54)],
    'teal': [(92, 112, 108), (66, 86, 88), (42, 58, 64)],
}
STRAW = [(172, 146, 96), (136, 114, 78), (94, 84, 66), (52, 56, 54)]
CORD = (92, 80, 62)
DARK = (22, 32, 38)
# half a jar's width from its mouth to its foot, as shares of its height and of its widest
ROUND = ([0, 0.08, 0.16, 0.36, 0.55, 0.8, 1], [0.62, 0.52, 0.7, 1, 0.98, 0.76, 0.56])
TALL = ([0, 0.07, 0.14, 0.3, 0.6, 0.9, 1], [0.6, 0.48, 0.66, 1, 0.9, 0.6, 0.56])


def jar(size, tones=CLAY, shape=ROUND, lid=None):
    """One jar: its rim lit, a cord round its shoulder, and a cloth tied over its mouth if it has a `lid`."""
    height, width = size
    out = np.zeros((height, width, 4))
    middle = (width - 1) / 2
    for y in range(height):
        half = np.interp(y / (height - 1), *shape) * width / 2
        for x in range(width):
            share = (x - middle) / half
            if abs(share) > 1:
                continue

            step = 0 if -0.72 < share < -0.32 else 1 if share < 0.24 else 2 if share < 0.68 else 3
            step = min(3, step + (y > height * 0.82))
            # the wheel's marks and the kiln's, a pixel here and there
            step += (x * 5 + y * 11) % 17 == 0 and step < 3
            out[y, x] = (*tones[step], 255)

    out[0, :, :3] = np.minimum(255, out[0, :, :3] * 1.18)
    band = round(height * 0.24)
    out[band, out[band, :, 3] > 0, :3] *= 0.7
    if lid:
        covered(out, CLOTHS[lid], round(height * 0.18))

    return out


def covered(out, tones, deep):
    """A cloth over its mouth, tied under the rim, its hem uneven."""
    for y in range(deep + 2):
        columns = np.flatnonzero(out[min(y, deep), :, 3])
        for i, x in enumerate(columns):
            if y >= deep and (x * 7 + y) % 3:
                continue

            share = i / max(1, len(columns) - 1)
            out[y, x] = (*tones[0 if share < 0.4 else 1 if share < 0.75 else 2], 255)

    out[deep - 1, out[deep - 1, :, 3] > 0, :3] = CORD


def folded(width, names):
    """Cloths folded and laid one on another, each with its own fold and the shade under it."""
    out = np.zeros((4 * len(names), width, 4))
    for at, name in enumerate(names):
        top, tones = 4 * at, CLOTHS[name]
        left, right = (at * 3 + 1) % 3, width - (at * 5) % 4
        out[top:top + 4, left:right] = (*tones[1], 255)
        out[top, left + 1:right - 1, :3] = tones[0]
        out[top + 3, left:right, :3] = tones[2]
        out[top + 1:top + 4, right - 3:right, :3] = tones[2]
        # the check of a krama, two threads a hand apart
        for x in range(left + 4, right - 4, 5):
            out[top + 1:top + 3, x, :3] = tones[2 if name != 'red' else 0]

    return out


def hung(size, name, seed):
    """A cloth over a line: folds that fall straight, each lit on its left, its hem uneven."""
    height, width = size
    tones, random = CLOTHS[name], np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    x = 0
    while x < width:
        wide, short = int(random.integers(3, 6)), int(random.integers(0, 3))
        for i in range(wide):
            if x + i < width:
                step = 0 if i == 0 else 1 if i < wide - 1 else 2
                out[:height - short, x + i] = (*tones[step], 255)

        x += wide

    # two bands of its weave near the hem
    for y in (height - 7, height - 5):
        out[y, out[y, :, 3] > 0, :3] *= 0.76

    out[:1, :, :3] = np.minimum(255, out[:1, :, :3] * 1.15)

    return out


def hat(width=19):
    """A straw hat hung by its cord, seen from its side: a cone in rings, its brim a row wider."""
    high = width // 2
    out = np.zeros((high, width, 4))
    middle = width // 2
    for y in range(high):
        half = round((y + 1) * middle / high)
        for x in range(middle - half, middle + half + 1):
            share = (x - middle) / max(1, half)
            step = 0 if share < -0.3 else 1 if share < 0.3 else 2 if share < 0.8 else 3
            out[y, x] = (*STRAW[min(3, step + (y % 3 == 2))], 255)

    out[high - 1, out[high - 1, :, 3] > 0, :3] = STRAW[2]

    return out


DOVE = [
    '....lll..............',
    '...llhhh.............',
    '...lhhhhn............',
    '..kkeehhn............',
    '...hhhnnlllm.........',
    '...bbbbllmmmmm.......',
    '..lbbbbmmmmmmmmd.....',
    '..lbbbmmmwwwwmmmdd...',
    '..bbbbbmmmmwwwwwddtt.',
    '...bbbbbmmmmmwwdddttt',
    '....bbbbbbddddd..ttt.',
]
FEATHERS = {'l': (186, 160, 138), 'h': (150, 122, 112), 'n': (62, 70, 74), 'e': (30, 30, 34), 'k': (120, 100, 78),
            'b': (158, 122, 104), 'm': (120, 100, 90), 'w': (74, 78, 80), 'd': (84, 76, 72), 't': (54, 64, 68)}


def sleeper():
    """A dove asleep on the straw she brought in: her head drawn down on her breast, her eye shut, her tail behind."""
    out = np.zeros((15, 28, 4))
    random = np.random.default_rng(3)
    for y, row in enumerate(DOVE):
        for x, key in enumerate(row):
            if key != '.':
                out[y, x + 3] = (*FEATHERS[key], 255)

    for _ in range(52):
        x, y = int(random.integers(0, 24)), int(random.integers(10, 15))
        if y < 10 + abs(x - 13) // 5:
            continue

        for i in range(int(random.integers(3, 7))):
            if x + i < 28:
                out[min(14, y + (i > 3)), x + i] = (*STRAW[int(random.integers(1, 4))], 255)

    return out
