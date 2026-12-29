"""Slate: rock that lay down in thin beds and was later broken and tipped. The wall is great pieces, each
with its beds at a slant of its own; every bed is cut into lengths by cracks, and each length stands a
little out or in, lit cold along its upper edge.
"""
import numpy as np

from pb_kit_cave_matter import noise


def pieces(size, many, seed, stretch=1.35, warp=5):
    """Which great piece each pixel is of, how far it is from that piece's edge, and where it lies from
    the piece's middle. Wraps both ways."""
    width, height = size
    random = np.random.default_rng(seed)
    spots = spread(size, many, random)
    y, x = np.mgrid[0:height, 0:width].astype(float)
    bent = x + warp * noise(size, (26, 22), seed + 1), y + warp * noise(size, (26, 22), seed + 2)
    across = (bent[0][..., None] - spots[:, 0] + width / 2) % width - width / 2
    down = (bent[1][..., None] - spots[:, 1] + height / 2) % height - height / 2
    # a slanted measure of distance, so the pieces themselves lean the way their beds do
    far = np.maximum(np.abs(across + down * 0.5) / stretch, np.abs(down - across * 0.12)) + 0.35 * np.hypot(across, down)
    order = np.argsort(far, axis=-1)[..., :2]
    near = np.take_along_axis(far, order, -1)
    mine = order[..., 0]
    pick = lambda field: np.take_along_axis(field, mine[..., None], -1)[..., 0]

    return dict(piece=mine, gap=(near[..., 1] - near[..., 0]) / 2, x=pick(across), y=pick(down), random=random)


def spread(size, many, random):
    """Middles well apart from each other, but in no rows."""
    spots = []
    for _ in range(many):
        tries = random.uniform(0, 1, (24, 2)) * size
        far = [min([np.hypot(*np.minimum(np.abs(one - other), size - np.abs(one - other))) for other in spots] or [0]) for one in tries]
        spots.append(tries[int(np.argmax(far))])

    return np.array(spots)


def bed_edges(random, thick, half=220):
    """Where the beds of one piece begin, thin ones and thick ones in no order."""
    steps = random.choice(thick, 2 * half // min(thick)) * random.uniform(0.85, 1.2, 2 * half // min(thick))

    return np.cumsum(steps) - half


def bedded(one, spec):
    """Each pixel's bed and the length of that bed it is of, with its place in both."""
    random = one['random']
    out = {name: np.zeros(one['x'].shape) for name in ('into', 'left', 'along', 'rest', 'stone', 'slant')}
    for number in np.unique(one['piece']):
        mine = one['piece'] == number
        slant = np.radians(random.normal(spec['slant'], spec['spread']))
        across, down = one['x'][mine], one['y'][mine]
        sunk, along = down * np.cos(slant) + across * np.sin(slant), across * np.cos(slant) - down * np.sin(slant)
        edges = bed_edges(random, spec['thick'])
        bed = np.searchsorted(edges, sunk) - 1
        cracks = np.cumsum(random.uniform(*spec['lengths'], (len(edges), 60)), axis=1) - 220 - random.uniform(0, 40, (len(edges), 1))
        length = (cracks[bed] <= along[:, None]).sum(1) - 1
        out['into'][mine], out['left'][mine] = sunk - edges[bed], edges[bed + 1] - sunk
        out['along'][mine], out['rest'][mine] = along - cracks[bed, length], cracks[bed, length + 1] - along
        out['stone'][mine] = bed * 64 + length + number * 4096
        out['slant'][mine] = slant

    return out


def shaded(one, beds, spec, seed):
    """The tones: each length of bed with a tone and a stand of its own, lit on its upper edge and its
    left end, dark along its foot; each great piece lit and shaded as one body over that."""
    size = one['x'].shape[::-1]
    kinds, stone = np.unique(beds['stone'].astype(int), return_inverse=True)
    stone = stone.reshape(beds['stone'].shape)
    random = np.random.default_rng(seed)
    own, stand = random.normal(0, spec['own'], len(kinds))[stone], random.uniform(0, 1, len(kinds))[stone]
    grain = noise(size, (7, 2.2), seed + 3) * 0.45 + noise(size, (46, 40), seed + 4) * 0.7

    tones = spec['base'] + own + grain
    tones += np.where(beds['into'] < 1.1, 0.7 + stand * 1.5, np.where(beds['into'] < 2.4, stand * 0.6, 0))
    tones -= np.where(beds['left'] < 1.2, 0.6 + stand * 1.3, np.where(beds['left'] < 2.6, stand * 0.6, 0))
    tones += np.where((beds['along'] < 1.1) & (stand > 0.4), 0.7, 0) - np.where(beds['rest'] < 1.1, 1.3 * (stand > 0.25), 0)

    body = (one['x'] * -0.55 + one['y'] * -0.835) / 34
    tones += np.clip(body, -1.3, 1.3) * spec['body']
    # a break between two pieces is a dark crack in some stretches and nothing but a turn of the beds in others
    near, open_ = one['gap'], np.clip(noise(size, (34, 30), seed + 5) * 1.6 + 0.45, 0, 1)
    tones += (np.where((near < 3.2) & (body > 0.2), 0.9, 0) - np.where((near < 4.5) & (body < -0.2), 0.9, 0)) * open_
    crack = (near < 0.4 + 0.6 * open_) | ((near < 1.7) & (body < 0) & (open_ > 0.7))
    tones = np.where(crack, tones * (1 - open_ * 0.75) + 1.1 * open_ * 0.75, tones)

    return tones, beds['stone'].astype(int) // 64
