"""What hangs in the air of the court: mist that crawls, stars, the moon's round, the warm rounds of the
raiders' lamps, what glows on in them, the night on the water of the gallery."""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_inks import FLAME

TALL = 216
MIST = (127, 190, 184)


def mist(width, foot, bands, seed):
    """Long banks that lie on the air as on a floor: each is level along its foot and goes up and down in a few low swells
    along its top, where its last rows are woven pixel by pixel. `bands`: (first column, how long, how tall, rows its foot is over
    `foot`, how thick). It meets itself at the strip's two ends."""
    y, x = np.mgrid[:TALL, :width].astype(float)
    weave = threshold(TALL, width)
    level = np.zeros((TALL, width))
    for i, (first, long, tall, over, thick) in enumerate(bands):
        along = ((x - first) % width) / long
        ends = np.clip(np.minimum(along, 1 - along) * 5, 0, 1) ** 0.6
        swell = 0.72 + 0.2 * np.sin(along * 9 + seed + i) + 0.1 * np.sin(along * 23 + i * 2)
        top = foot - over - tall * ends * swell
        inside_it = (along < 1) & (y < foot - over) & (y >= top)
        # three rows of weave along its top, and one step paler under them
        cover = np.clip((y - top) / 4, 0, 1)
        level = np.where(inside_it & (weave < cover), np.maximum(level, thick * np.where(y > top + tall * 0.45, 1, 0.66)), level)

    out = np.zeros((TALL, width, 4), np.uint8)
    out[..., :3] = MIST
    out[..., 3] = (level * 255).round()
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


RISES = (148, 34)


def rising(seed):
    """Mist up out of the stones of the court, from its floor and no lower, thin toward both its ends."""
    width, height = RISES
    whole = np.asarray(mist(width, height, ((0, 92, 20, 3, 0.62), (44, 100, 15, 9, 0.42)), seed).crop((0, 0, width, height))).astype(float)
    x = np.arange(width)
    ends = np.clip(np.minimum(x, width - 1 - x) / 34, 0, 1)
    level = whole[..., 3] / 255 * ends
    # as light on black, in the same few steps
    whole[..., :3] *= (np.floor(level * 8) / 8)[..., None]
    whole[..., 3] = np.where(whole[..., :3].any(-1), 255, 0)

    return Image.fromarray(whole.round().astype(np.uint8))


def star(arms):
    out = np.zeros((5, 5, 4), np.uint8)
    out[2, 2] = (236, 250, 226, 255)
    if arms:
        for y, x in ((1, 2), (3, 2), (2, 1), (2, 3)):
            out[y, x] = (96, 150, 146, 255)

    return Image.fromarray(out)


# coals in a bowl whose flame is out: how hot each of them is, frame by frame
COALS = ('1232.', '2342.', '13421', '12331')


def ember(frame):
    out = np.zeros((4, 7, 4), np.uint8)
    for x, heat in enumerate(COALS[frame]):
        if heat != '.':
            out[2, x + 1] = (*FLAME[int(heat)].astype(int), 255)

    out[3, 1:6] = (*FLAME[0].astype(int), 255)
    # a spark goes up from them now and then
    if frame == 2:
        out[0, 3] = (*FLAME[3].astype(int), 255)

    return Image.fromarray(out)


def ember_halo():
    """What the coals give the air over them: two dull rounds, on black."""
    y, x = np.mgrid[:26, :30].astype(float)
    far = np.hypot((x - 14.5) / 15, (y - 13) / 13) + ((x + y) % 2) * 0.05
    out = np.zeros((26, 30, 4), np.uint8)
    out[..., :3] = np.select([far[..., None] < 0.38, far[..., None] < 0.7], [np.array([40, 14, 2]), np.array([16, 5, 0])], 0)
    out[..., 3] = np.where(far < 0.7, 255, 0)

    return Image.fromarray(out)


def gleam(frame):
    """The night on the water of the gallery: short level dashes that come and go."""
    out = np.zeros((9, 30, 4), np.uint8)
    for i, (x, row, long) in enumerate(((3, 0, 5), (17, 0, 9), (9, 3, 6), (21, 4, 5), (14, 7, 8), (4, 6, 4))):
        phase = (frame + i * 2) % 6
        wide = (0, long // 3, long * 2 // 3, long, long * 2 // 3, long // 3)[phase]
        first = x + (long - wide) // 2
        out[row, first:first + wide] = (*((206, 240, 222) if phase == 3 else (104, 170, 164)), 255)

    return Image.fromarray(out)


FX = {
    **{f'fx/heap-gleam-{i}': (lambda i=i: gleam(i)) for i in range(6)},
    'fx/heap-star-0': lambda: star(True),
    'fx/heap-star-1': lambda: star(False),
    **{f'fx/heap-ember-{i}': (lambda i=i: ember(i)) for i in range(len(COALS))},
    'fx/heap-ember-halo': ember_halo,
    'fx/heap-rising-0': lambda: rising(31),
    'fx/heap-rising-1': lambda: rising(47),
}

AIR = {
    'heap-mist-far': lambda: mist(480, 172, ((-30, 250, 20, 0, 0.5), (150, 220, 15, 14, 0.34), (300, 170, 12, 6, 0.42)), 5),
    'heap-mist-near': lambda: mist(512, 182, ((60, 210, 15, 0, 0.46), (220, 170, 10, 15, 0.3), (360, 190, 13, 2, 0.4)), 11),
}
