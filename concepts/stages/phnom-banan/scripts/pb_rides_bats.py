"""The bats that rise with the hoist and start up round the fall: the stream's own (`pb_stream_bats`),
turned to climb; the hundreds behind them as one column; and the dark with a lantern's round in it."""
import numpy as np
from PIL import Image

from pb_rides_depth import stepped
from pb_stream_bats import beat, great_beat, plain, speck_beat

CELL, GREAT_CELL = 44, 92
SLOPES = (28, 52, 78)
FAR = (136, 216, 6)
DARK = (12, 27, 35)


def climbing(picture, slope, cell):
    """A bat painted flying left, nose turned up by `slope` degrees, in the middle of its cell. It is
    turned eight times its size and read back from the middles, so its pixels stay whole."""
    big = Image.new('RGBA', (cell * 8, cell * 8))
    bat = picture.resize((picture.width * 8, picture.height * 8), Image.NEAREST)
    big.alpha_composite(bat, ((big.width - bat.width) // 2, (big.height - bat.height) // 2))

    return big.rotate(-slope, Image.NEAREST).resize((cell, cell), Image.NEAREST, (0, 0, cell * 8, cell * 8))


def bats():
    """Six beats across; the large at three slopes, then the small."""
    out = Image.new('RGBA', (CELL * 6, CELL * 6))
    for row, (kind, slope) in enumerate([('mid', slope) for slope in SLOPES] + [('back', slope) for slope in SLOPES]):
        ranks = beat(kind) if kind == 'mid' else plain(beat(kind))
        for column, (picture, _) in enumerate(ranks):
            out.alpha_composite(climbing(picture, slope, CELL), (column * CELL, row * CELL))

    return out


def great():
    poses = great_beat()
    out = Image.new('RGBA', (GREAT_CELL * len(poses), GREAT_CELL))
    for column, (picture, _) in enumerate(poses):
        out.alpha_composite(climbing(picture, 34, GREAT_CELL), (column * GREAT_CELL, 0))

    return out


def far():
    """A column of small ones, closer together in its middle, wrapping from its top to its foot."""
    wide, tall, frames = FAR
    random = np.random.default_rng(23)
    out = np.zeros((tall, wide * frames, 4), np.uint8)
    specks = [np.rot90(np.asarray(picture), -1) for picture, _ in speck_beat()]
    for number in range(150):
        x = int(np.clip(random.normal(wide / 2, wide / 5.2), 4, wide - 12))
        y, first, turned = int(random.integers(0, tall)), int(random.integers(0, frames)), random.random() < 0.5
        for frame in range(frames):
            speck = specks[(first + frame) % len(specks)]
            speck = speck[:, ::-1] if turned else speck
            rows = (y + np.arange(speck.shape[0])) % tall
            spot = out[rows[:, None], frame * wide + x + np.arange(speck.shape[1])[None]]
            spot[speck[..., 3] > 0] = speck[speck[..., 3] > 0]
            out[rows[:, None], frame * wide + x + np.arange(speck.shape[1])[None]] = spot
    # a shade lighter than the stream's own, as here they pass before dark rock
    solid = out[..., 3] > 0
    out[solid, :3] = np.clip(out[solid, :3].astype(int) + (10, 13, 14), 0, 255)

    return out


def dark(size=(768, 440), clear=50, full=150):
    """The dark, with a round of lamplight in its middle that ends in a few uneven steps."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    far_ = np.hypot(x - size[0] / 2, (y - size[1] / 2) * 1.12)

    return stepped(np.clip((far_ - clear) / (full - clear), 0, 1), size, DARK)
