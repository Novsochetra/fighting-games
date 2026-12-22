"""What passes the hoist and the falling hero: a flock of bats, stones shaken loose, the fall of water
that breaks in under the well, and the dark things close to the eye: a rock lip and a bundle of roots."""
import numpy as np
from PIL import Image

import pd_fx_falls as falls
import pd_kit_cave as cave_kit
from pd_art import graded
from pd_dress_hill_lift import finished, lift
from pd_kit_drips import spikes
from pd_kit_matter import calmed, cells, ramp, shaded
from pd_rides_limb import limb
from pd_rides_matter import edges, spread
from pd_rides_roots import grown

BAT = [(34, 25, 24), (112, 82, 70)]
WINGS = [
    ['x.......x', 'xx.....xx', '.oxx.xxo.', '...xxx...', '....x....'],
    ['.........', '.xx...xx.', 'xoxxxxxox', '...xxx...', '....x....'],
    ['.........', '...x.x...', '.xxxxxxx.', 'xox.x.xox', 'x.......x'],
    ['.........', '.xx...xx.', 'xoxxxxxox', '...xxx...', '....x....'],
]
SMALL = [
    ['x.....x', 'xx...xx', '.xxxxx.', '...x...'],
    ['.......', 'xxx.xxx', '.xxxxx.', '...x...'],
    ['.......', '..x.x..', '.xxxxx.', 'xx...xx'],
    ['.......', 'xxx.xxx', '.xxxxx.', '...x...'],
]
NEAR = ramp('#120e0d', '#1b1513', '#261d19', '#33271f', '#403226', '#4e3e2e', '#5c4b38')


def stamp(canvas, rows, left, top):
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.' and 0 <= top + y < canvas.shape[0] and 0 <= left + x < canvas.shape[1]:
                canvas[top + y, left + x] = (*BAT[letter == 'o'], 255)


def flock(size, count, seed):
    """Four frames of a flock: thick in its middle, thin where it begins and ends, every bat on a beat
    of its own and darting a pixel or two."""
    width, height = size
    random = np.random.default_rng(seed)
    taken = []
    while len(taken) < count:
        x = int(np.clip(random.normal(0.5, 0.23), 0.02, 0.98) * (width - 12))
        y = int(np.clip(random.normal(0.45, 0.24), 0, 1) * (height - 9)) + 2
        if all(abs(x - near_x) > 9 or abs(y - near_y) > 6 for near_x, near_y in taken):
            taken.append((x, y))

    frames = [np.zeros((height, width, 4), np.uint8) for _ in range(4)]
    for i, (x, y) in enumerate(taken):
        wings = SMALL if i % 3 else WINGS
        beat = int(random.integers(0, 4))
        for frame, canvas in enumerate(frames):
            dart = round(np.sin((frame + beat) / 2 * np.pi) * 1.5)
            stamp(canvas, wings[(frame + beat) % 4], x + dart, y + (frame + beat) % 2)

    return frames


def loose_stones(seed=6):
    """Blocks and chips shaken out of the lining, falling together, turning a little from frame to
    frame with the dust they drag."""
    random = np.random.default_rng(seed)
    pieces = [np.asarray(finished(lift('fx-debris-r2', index, width), 'cut')) for index, width in ((6, 13), (4, 10), (5, 9), (3, 11))]
    spots = [(8, 118, 0), (34, 92, 1), (20, 62, 2), (44, 130, 3), (52, 44, 1), (12, 22, 2)]
    frames = []
    for frame in range(4):
        canvas = np.zeros((150, 70, 4), np.uint8)
        for x, y, which in spots:
            piece = pieces[which]
            piece = [piece, piece[:, ::-1], piece[::-1, ::-1], piece[::-1]][(frame + which) % 4]
            spot = canvas[y : y + piece.shape[0], x : x + piece.shape[1]]
            solid = piece[: spot.shape[0], : spot.shape[1], 3] > 0
            spot[solid] = piece[: spot.shape[0], : spot.shape[1]][solid]
        for _ in range(26):
            x, y = int(random.integers(2, 66)), int(random.integers(0, 140))
            canvas[y : y + int(random.integers(1, 4)), x, :] = (186, 122, 84, 255)
        frames.append(canvas)

    return frames


def dark(tones, solid):
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(NEAR) - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = NEAR[steps[solid]]
    out[solid, 3] = 255

    return out


def near_lip(size=(84, 460), seed=3):
    """A lip of the cave's rock close to the eye, all but black, its upper edges catching a little
    light; it stands in from the picture's left edge, whole stones to its end, and drips hang under it."""
    width, height = size
    field = cells((128, 464), (22, 15), seed, sizes=0.5, warp=2.0)
    laid = spread(field, calmed(shaded(field, cave_kit.FILL)), size)
    shrink = np.clip(np.minimum(laid['y'] - 4, height - 54 - laid['y']) / 70, 0, 1)
    solid = laid['x'] < (30 + 22 * np.sin(laid['y'] / 31) + 9 * np.sin(laid['y'] / 11 + 1)) * shrink
    solid &= shrink > 0
    solid &= (laid['y'] > 6) & (laid['y'] < height - 50)
    tones, ends = laid['tones'], edges(solid)
    spikes_, _ = spikes((256, 32), 31)
    for y, x in zip(*np.nonzero(ends['under'])):
        rows = np.flatnonzero(~np.isnan(spikes_[3:, x]))
        there = rows[y + 1 + rows < height]
        tones[y + 1 + there, x] = spikes_[3 + there, x]
        solid[y + 1 + there, x] = True
    tones = tones * 0.8 - 0.7
    tones[ends['over']] = 5
    tones[ends['right']] = np.maximum(tones[ends['right']], 2.4)

    return dark(tones, solid)


def near_roots(size=(150, 230), seed=12):
    """Roots close to the eye, hung in from the picture's right edge."""
    width, height = size
    tones = np.full((height, width), np.nan)
    for i, (x, half, turn, long) in enumerate(((140, 8, 0.035, 215), (126, 3.5, 0.0, 120))):
        ways = grown(np.random.default_rng(seed + i * 7), (x, -6), half, -turn, long)
        for step, points in enumerate(sorted(ways, key=lambda one: one[0][2])):
            limb(tones, points, 2.6, seed + step)

    return dark(tones, ~np.isnan(tones))


def pictures():
    out = {}
    for frame, canvas in enumerate(flock((250, 130), 44, 5)):
        out[f'ride/bats-{frame}'] = Image.fromarray(canvas)
    for frame, canvas in enumerate(loose_stones()):
        out[f'ride/stones-{frame}'] = Image.fromarray(canvas)
    for frame in range(4):
        out[f'ride/hoist-fall-{frame}'] = graded(falls.whole(24, 384, frame, 35), (0.84, 0.82, 0.78))
    lip = near_lip()
    out['ride/near-lip'] = Image.fromarray(lip)
    out['ride/near-lip-r'] = Image.fromarray(lip[:, ::-1])
    out['ride/near-roots'] = Image.fromarray(near_roots())

    return out
