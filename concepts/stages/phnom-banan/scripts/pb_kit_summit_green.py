"""What grows on the summit: tufts of dry grass and small ferns in the joints of the paving, moss over the
courses, and the roots that hang from under them. Olive and straw, as grass is in the evening."""
import numpy as np

from pb_kit_cave_matter import noise, ramp

MOSS = ramp('#1f3330', '#30422f', '#465434', '#606b3b', '#818646', '#a5a05a', '#c8bd76', '#e6d997')
ROOT = ramp('#20302f', '#37403a', '#544d40', '#756450', '#977f62', '#b89d7a', '#d8bf98', '#f0dcb4')


def tuft(tones, x, floor, blades, tall, random):
    """Blades of grass out of one joint, the outer ones bent over; lit on the left, `floor` their foot."""
    width = tones.shape[1]
    for blade in range(blades):
        lean = (blade - (blades - 1) / 2) / max(blades / 2, 1) + random.uniform(-0.25, 0.25)
        long = max(2, round(tall * (1 - abs(lean) * 0.35) * random.uniform(0.6, 1.05)))
        tone = 4.4 - lean * 1.5 + random.uniform(-0.6, 0.8)
        for up in range(long):
            share = up / long
            column = round(x + blade * 0.8 - blades * 0.4 + lean * share ** 1.7 * long * 0.8)
            tones[max(0, floor - up), column % width] = tone + share * 1.9 - (up == 0) * 1.6


def fern(tones, x, floor, fronds, long, random):
    """A small fern: fronds that arch out of a joint, each with leaflets down both its sides."""
    width = tones.shape[1]
    for way in fronds:
        reach = long * random.uniform(0.75, 1.1)
        for step in range(int(reach)):
            share = step / reach
            column, row = round(x + way * step), round(floor - np.sin(share * 2.3) * reach * 0.5)
            tones[max(0, row), column % width] = 4.8 + share - (way > 0) * 0.9
            if step % 2 and share < 0.85:
                for side in (-1, 1):
                    tones[np.clip(row + side, 0, len(tones) - 1), (column - int(np.sign(way))) % width] = 3.6 + (side < 0) * 1.3 - (way > 0) * 0.8


def moss(size, joint, down_from, seed, share=0.42):
    """Moss that starts in the joints and hangs a few pixels over the stone below, in patches."""
    patch = noise(size, (60, 44), seed) + 0.5 * noise(size, (15, 9), seed + 1)
    reach = 1 + np.clip((patch - share) * 9, 0, 6) + noise(size, (2.5, 9), seed + 2) * 2
    here = (patch > share) & (down_from < reach)
    tones = 3.2 + noise(size, (3, 3), seed + 3) * 1.2 - down_from * 0.25 - joint * 1.2

    return np.where(here, tones, np.nan)


def root(tones, x, long, half, random, start=0):
    """One root: it winds down, thick then thin, knotted, and throws thinner ones off to its sides."""
    width, turn, bend = tones.shape[1], random.uniform(0, 6.28), random.uniform(5, 9)
    swing, drift = random.uniform(1.0, 2.2) * min(1, long / 24), random.uniform(-0.18, 0.18)
    branches = {start + int(long * share) for share in ((0.3, 0.55) if half > 1.4 else (0.45,) if half > 0.9 else ())}
    for y in range(start, min(len(tones), start + long)):
        down = y - start
        share = down / long
        column = x + swing * (np.sin(down / bend + turn) - np.sin(turn)) + drift * down
        wide = half * (1 - share) ** 0.65 + 0.2 * (down % 9 < 2)
        for spot in range(round(column - wide), round(column + wide) + 1):
            across = (spot - column) / max(wide, 0.7)
            tones[y, spot % width] = 4.3 - across * 1.9 - share * 0.9 - 0.8 * ((down + spot) % 6 == 3) * (wide > 0.8)
        if y in branches:
            root(tones, column + random.choice((-1, 1)) * wide, int((long - down) * random.uniform(0.5, 0.9)), half * 0.45, random, y)


def rooted(width, height, spots, seed):
    """A set of roots `(middle, length, half its width)` on one sheet."""
    tones, random = np.full((height, width), np.nan), np.random.default_rng(seed)
    for x, long, half in spots:
        root(tones, x, long, half, random)

    return tones
