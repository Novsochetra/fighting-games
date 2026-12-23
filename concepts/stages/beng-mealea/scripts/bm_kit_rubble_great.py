"""The great fallen blocks: squared temple stones as wide as a man is tall and wider, thrown over the
small ones at every lean. Each lies in front of what it fell on and throws its shade there."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_rubble_blocks import faces, frame, outside, window

UP, LEFT_SIDE = np.array([0.0, -1.0]), np.array([-1.0, 0.0])


def bitten(block, x, y, chip, rough):
    """A block's outline with a corner off it and its edges worn a pixel here and there."""
    return outside(block, x, y, 1.0, chip) + rough


def chips(count, random):
    """One corner off most of them, a great piece off one in three."""
    out = []
    for _ in range(count):
        corner = random.choice((-1, 1), 2)
        size = random.choice((0, 3.5, 5.5, 9), p=(0.25, 0.3, 0.25, 0.2))
        out.append((*corner, size) if size else None)

    return out


def laid_over(field, blocks, seed, wrap=True):
    """`field` with the great blocks in front of it: from the back one to the front one, each its own
    stone, and how far every other pixel is from the nearest of them."""
    height, width = field['stone'].shape
    random = np.random.default_rng(seed)
    worn = noise((max(width, 16), max(height, 16)), (5, 4), seed)[:height, :width] * 0.9
    out = {**field, 'blocks': [*field['blocks'], *blocks], 'first': len(field['blocks'])}
    out['stone'], out['near'] = field['stone'].copy(), field['near'].copy()
    out['facing'], out['place'] = field['facing'].copy(), field['place'].copy()
    for i, (block, chip) in enumerate(zip(blocks, chips(len(blocks), random)), out['first']):
        x, y, into = window(block, (width, height), wrap=wrap)
        far = bitten(block, x + 0.5, y + 0.5, chip, worn[into])
        inside = far < 0
        out['stone'][into] = np.where(inside, i, out['stone'][into])
        out['near'][into] = np.where(inside, -far, np.minimum(out['near'][into], far))
        out['facing'][into] = np.where(inside[..., None], faces(block, x + 0.5, y + 0.5), out['facing'][into])
        across, down = frame(block, x + 0.5, y + 0.5)
        out['place'][into] = np.where(inside[..., None], np.dstack([across, down]), out['place'][into])

    return out


def stepped(field, lattice, much, seed):
    """A border that runs straight for a few pixels and then steps, along each block's own width and height:
    how a plane ends that a chisel made and time chipped."""
    random = np.random.default_rng(seed)
    table = random.uniform(-0.5, 1, (2, 97)) * much
    along = field['place'] // lattice + field['stone'][..., None] * 13

    return table[0][(along[..., 0] % 97).astype(int)], table[1][(along[..., 1] % 97).astype(int)]


def halves(field):
    """Half the width and half the height of the block each pixel is of."""
    sizes = np.array([block[2:4] for block in field['blocks']] + [(1.0, 1.0)])

    return np.moveaxis(sizes[field['stone']], -1, 0)


def planes(field, seed):
    """Which plane of its block each pixel lies in, by the block's own tilt: 3 the worn bevel that looks up
    or left, 2 the half of the face near it, 1 the rest of the face, 0 the third turned from the light."""
    across, down = np.moveaxis(field['place'], -1, 0)
    wide, tall = halves(field)
    by_row, by_column = stepped(field, 4, 1, seed)[1], stepped(field, 5, 1, seed + 1)[0]
    top, left = down + tall, across + wide
    foot, right = tall - down, wide - across
    big = np.clip(tall / 12, 0.6, 1.25)
    lit = (top < 2.9 * big + by_column * 1.7) | (left < 2.1 * big + by_row * 1.6)
    shade = (foot < tall * 0.52 + by_column * 2.2) | (right < wide * 0.3 + by_row * 2.6)
    # the two meet on a slant at the block's upper right and lower left corners
    lit &= (right > top) & (foot > left * 0.7)
    near = left / wide * 0.55 + top / tall < 1.02 + by_column * 0.12

    return np.select([lit, shade, near], [3, 0, 2], 1)


def edge_tones(field, tones, spec, wear):
    """The outline of a face: a pale line on the side that looks up, broken where it is worn, another down the
    left, and the darkest step along the foot and the right."""
    near, facing = field['near'], field['facing']
    up, left = facing @ UP, facing @ LEFT_SIDE
    first, second = near < 1.0, (near >= 1.0) & (near < 2.0)
    out = tones.copy()
    out[first & (up > 0.75)] = np.where(wear > -0.3, spec['rim'], spec['rim'] - 1)[first & (up > 0.75)]
    out[first & (left > 0.75)] = np.maximum(out, spec['rim'] - 1)[first & (left > 0.75)]
    turned = (up < -0.6) | (left < -0.6)
    out[first & turned], out[second & turned] = 0.7, np.minimum(out, 1.4)[second & turned]

    return out


# the tone of each plane of `planes`, over the face's own
STEPS = np.array((-1.8, -0.5, 0.45, 1.55))


def great_tones(field, spec, seed):
    """Squared stones in clear planes, each a step or two apart, the face between them hardly mottled; clear
    where no great block lies."""
    height, width = field['stone'].shape
    size, one = (max(width, 16), max(height, 16)), field['stone']
    noises = lambda lattice, own_seed: noise(size, lattice, own_seed)[:height, :width]
    random = np.random.default_rng(seed)
    count = len(field['blocks'])
    own = np.zeros(count + 1)
    own[field['first']:count] = random.permutation(np.linspace(*spec['own'], count - field['first']))
    # the ones that lie further back stand deeper in the shade of the leaves
    own[field['first']:field['first'] + spec['behind']] -= spec['back']

    worn = noises((5, 2.2), seed + 2) * 0.35
    tones = spec['base'] + own[one] + STEPS[planes(field, seed + 5)] + worn
    # a step of shade deepens again close to the foot
    across, down = np.moveaxis(field['place'], -1, 0)
    wide, tall = halves(field)
    tones -= np.where((tall - down < 3) | (wide - across < 2.4), 0.7, 0)
    tones = edge_tones(field, tones, spec, noises((6, 5), seed + 3))

    return np.where(one >= field['first'], tones, np.nan)


def thrown(field, deep=3):
    """How much darker the small stones are where a great one keeps the light off them: close to its foot
    and its right side, less with every pixel."""
    front = field['stone'] >= field['first']
    out = np.zeros(front.shape)
    for step in range(deep, 0, -1):
        cast = np.roll(front, (step, max(1, step - 1)), (0, 1)) | np.roll(front, (step, 0), (0, 1))
        out[cast & ~front] = 2.6 - step * 0.6

    return out
