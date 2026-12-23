"""Fallen temple blocks: squared stones of every size at every lean. A block is (middle x, middle y,
half its width, half its height, lean in radians)."""
import numpy as np

from bm_kit_matter import LIGHT, noise

FAR = 99.0


def frame(block, x, y):
    """Where the pixels lie along the block's own width and height."""
    middle, row, _, _, lean = block

    x, y = x - middle, y - row

    return x * np.cos(lean) + y * np.sin(lean), y * np.cos(lean) - x * np.sin(lean)


def outside(block, x, y, worn=1.6, chip=None):
    """How far each pixel is outside the block (less than 0 inside it), its corners worn round and one
    of them broken off (`chip` is which, and how much)."""
    across, down = frame(block, x, y)
    over = np.abs(across) - block[2] + worn, np.abs(down) - block[3] + worn
    far = np.hypot(np.maximum(over[0], 0), np.maximum(over[1], 0)) + np.minimum(np.maximum(*over), 0) - worn
    if chip:
        corner = (across * chip[0] + down * chip[1]) * 0.7071
        far = np.maximum(far, corner - (block[2] + block[3]) * 0.7071 + chip[2])

    return far


def window(block, size, more=5, wrap=True):
    """The pixels round a block: where they are, and where they land in a field that wraps or ends."""
    reach = int(np.ceil(np.hypot(block[2], block[3]))) + more
    x, y = (np.arange(int(middle) - reach, int(middle) + reach + 1) for middle in block[:2])
    if not wrap:
        x, y = x[(x >= 0) & (x < size[0])], y[(y >= 0) & (y < size[1])]

    return *np.meshgrid(x, y), np.ix_(y % size[1], x % size[0])


def chips(count, share, random):
    """A broken corner for some of the blocks."""
    broken = random.random(count) < share

    return [(*random.choice((-1, 1), 2), random.uniform(2.2, 4.8)) if one else None for one in broken]


def field_of(size, blocks, seed, grow=1.7, share=0.35, worn=1.2, wrap=True):
    """Which block every pixel is of (-1: a hole between them), how far in from its own edge, and
    which way that edge faces. Blocks grow a pixel or two until they touch, so they sit in a heap."""
    width, height = size
    random = np.random.default_rng(seed)
    first, second = np.full((height, width), FAR), np.full((height, width), FAR)
    stone, facing, place = np.full((height, width), -1), np.zeros((height, width, 2)), np.zeros((height, width, 2))
    for i, (block, chip) in enumerate(zip(blocks, chips(len(blocks), share, random))):
        x, y, into = window(block, size, wrap=wrap)
        far = outside(block, x + 0.5, y + 0.5, worn, chip)
        nearest = far < first[into]
        second[into] = np.where(nearest, first[into], np.minimum(second[into], far))
        first[into] = np.where(nearest, far, first[into])
        stone[into] = np.where(nearest, i, stone[into])
        facing[into] = np.where(nearest[..., None], faces(block, x + 0.5, y + 0.5), facing[into])
        across, down = frame(block, x + 0.5, y + 0.5)
        place[into] = np.where(nearest[..., None], np.dstack([across, down]), place[into])

    near = np.minimum((second - first) / 2, grow - first)

    held = np.where(first < grow, stone, -1)

    return dict(stone=held, near=near, facing=facing, place=place, blocks=blocks)


def faces(block, x, y):
    """The way out of the block by its nearest side."""
    across, down = frame(block, x, y)
    turn, tilt = np.cos(block[4]), np.sin(block[4])
    level = np.abs(across) - block[2] > np.abs(down) - block[3]
    sides, ends = np.sign(across)[..., None] * (turn, tilt), np.sign(down)[..., None] * (-tilt, turn)

    return np.where(level[..., None], sides, ends)


def block_tones(field, spec, seed):
    """The blocks lit: a bright line along the edges that face the light, the far edges in shade, a flat
    worn face between, and the dark where they meet."""
    height, width = field['stone'].shape
    count = len(field['blocks'])
    random = np.random.default_rng(seed)
    own = random.normal(0, spec['own'], count + 1)[field['stone']]
    lit = field['facing'] @ LIGHT
    long = np.array([max(block[2], block[3]) for block in field['blocks']] + [1.0])[field['stone']]
    slope = (field['place'] @ LIGHT) / long * spec['round']
    size = (max(width, 16), max(height, 16))
    grain = noise(size, (3, 2), seed + 1) + noise(size, (6, 4), seed + 2)
    rough = (grain * spec['rough'])[:height, :width]
    broad = noise(size, (70, 40), seed + 3)[:height, :width] * spec['broad']
    tones = spec['base'] + own + slope + rough + broad

    rim, line = field['near'] < 1.7, field['near'] < 2.7
    second = line & ~rim
    tones += spec['edge'] * np.select([rim & (lit > 0.25), second & (lit > 0.6)], [1, 0.35], 0)
    tones -= spec['edge'] * np.select([rim & (lit < -0.25), second & (lit < -0.5)], [0.9, 0.4], 0)
    joint = field['near'] < spec['joint']

    return np.where(field['stone'] < 0, np.nan, np.where(joint, spec['joint_tone'] + rough * 0.4, tones))
