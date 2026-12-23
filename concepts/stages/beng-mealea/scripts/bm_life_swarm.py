"""The swarm that bursts out of the passages' shaft: one stream of bats shaped like a comma, thick at its
head and thin where it still pours out of the dark. All of it banks together, a wave from head to tail."""
import numpy as np

from bm_inks import OUTLINE, RUST_CLOTH
from bm_life_grid import banked, grid, key, placed

INKS = key(k=np.array(OUTLINE['pass']), r=RUST_CLOTH[1], R=RUST_CLOTH[2])
FRAME, FRAMES = (96, 60), 8
# each size on its four beats: wings up, spread, pushed down, folded in on the way back
SIZES = (
    ('k...k|.kkk.', '.....|kkkkk', '..k..|kk.kk', '.k.k.|.kkk.'),
    ('k.......k|kk.....kk|.kkkkkkk.|...krk...', '.........|kkk...kkk|.kkkkkkk.|...krk...', '....k....|..kkkkk..|.kk.r.kk.|k.......k',
     '..k...k..|.kkk.kkk.|..kkkkk..|...krk...'),
    ('kk.........kk|.kkk.....kkk.|..kkkkkkkkk..|...kkkRkkk...|.....krk.....|......k......',
     '.............|kkkk..k..kkkk|.kkkkkkkkkkk.|...kk.R.kk...|.....krk.....|......k......',
     '......k......|....kkkkk....|..kkkkRkkkk..|.kkk.krk.kkk.|kk....k....kk|k...........k',
     '...k.....k...|..kkk...kkk..|.kkkkkkkkkkk.|.k..kkRkk..k.|.....krk.....|......k......'),
)
# how many of each size, the small ones last: they fill what room is left
COUNTS = ((2, 5, 0.0, 0.55), (1, 11, 0.0, 0.8), (0, 13, 0.3, 1.0))


def stream():
    """Where each bat of the comma is, how big and how far back in it: many near its head, few in its tail,
    and room for every one to beat its wings."""
    random, taken = np.random.default_rng(4), []
    for size, count, first, last in COUNTS:
        found = tries = 0
        while found < count and tries < 4000:
            tries += 1
            back = random.uniform(first, last) if size else random.uniform(first, last) ** 0.8
            loose = 15 * (1 - back) ** 1.1 + 2.5
            x = 72 - 64 * back + random.uniform(-1, 1) * loose
            y = 19 + 27 * back ** 1.8 + random.uniform(-1, 1) * loose * 0.85
            wide = 4 + 4.4 * size
            if all(np.hypot((x - px) / (wide + pw), (y - py) / (2.6 + 0.36 * (wide + pw))) > 0.56 for px, py, pw in taken):
                taken.append((x, y, wide))
                found += 1
                yield x, y, size, back


def swarm():
    frames, bats = [], list(stream())
    for i in range(FRAMES):
        parts = []
        for bat, (x, y, size, back) in enumerate(bats):
            wave = 2 * np.pi * (i / FRAMES - back * 0.8)
            drawing = SIZES[size][(i + (bat % 2)) % 4]
            picture = grid(banked(drawing, 1.3 * np.cos(wave)), INKS)
            place = (x + 1.2 * np.cos(wave), y + 2.4 * np.sin(wave))
            parts.append((picture, round(place[0] - picture.width / 2), round(place[1] - picture.height / 2)))

        frames.append(placed(FRAME, parts))

    return frames


def pictures():
    return {'bat-swarm': swarm()}
