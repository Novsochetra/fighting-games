"""Banks of cloud for the roped stage's ride, as tones without a colour: round heads that the low sun catches, one bank before another."""
import numpy as np

from pd_kit_matter import calmed, noise

# the sun is low on the left: what faces it is lit, and a little of what faces up
SUN = np.array([-0.62, -0.78])


def warped(size, seed):
    """Every pixel's place, pushed about a little, so no head is round and no edge smooth."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width].astype(float)
    x += noise(size, (19, 11), seed) * 4.2 + noise(size, (7, 5), seed + 1) * 1.9
    y += noise(size, (15, 9), seed + 2) * 3.4 + noise(size, (6, 4), seed + 3) * 1.5

    return x, y


def heads(size, line, reach, rng):
    """The round heads of one bank along `line`: a few great ones, and on their shoulders smaller and smaller ones."""
    width = size[0]
    found, x = [], -reach
    while x < width + reach:
        half = reach * rng.choice((0.5, 0.75, 1.0, 1.35))
        top = line(x) + reach * rng.uniform(-0.2, 0.35) - half * 0.2
        found.append((x, top + half * 0.8, half))
        for share, count in ((0.5, 4), (0.27, 8)):
            for turn in rng.uniform(-3.0, -0.25, count):
                out = 1.02 - share * 0.5
                spot = (x + np.cos(turn) * half * 1.3 * out, top + half * 0.8 + np.sin(turn) * half * 0.8 * out)
                found.append((*spot, half * share * rng.uniform(0.7, 1.2)))
        x += half * rng.uniform(1.1, 2.1)

    return sorted(found, key=lambda head: -head[2])


def lay_bank(tones, place, bank):
    """One bank before those laid earlier: each head has a bright rim toward the sun, a soft light side under it, and on
    the other goes over into what it swells from, with no edge."""
    x, y = place
    line, reach, body, rng = bank
    for middle, row, half in heads(tones.shape[::-1], line, reach, rng):
        across, down = (x - middle) / (half * 1.3), (y - row) / (half * 0.8)
        far = np.maximum(np.hypot(across, down), 1e-3)
        inside = far < 1
        light = (across * SUN[0] + down * SUN[1]) / far
        edge = (1 - far) * half
        tone = body + 0.35 + np.clip(light, -0.3, 1) * far**1.6 * 2.1 + (edge < 1.5) * (light > 0.35) * 0.9
        holds = np.clip((light * far + 0.3) / 0.5, 0, 1) * np.clip((0.75 - down) / 0.6, 0, 1)
        behind = np.where(np.isnan(tones), body, tones)
        tones[inside] = (tone * holds + behind * (1 - holds))[inside]

    return tones


def bodies(tones, place, bank, seed):
    """Under its heads a bank is one soft mass, darker the lower it lies, drawn out level by the wind."""
    line, reach, body, _ = bank
    x, y = place
    width, height = tones.shape[::-1]
    deep = np.clip((y - np.vectorize(line)(x) - reach * 0.4) / (reach * 2.2), 0, 1)
    drawn = noise((width, height), (46, 6), seed) * 0.55 + noise((width, height), (18, 4), seed + 1) * 0.3
    under = deep > 0
    tones[under] = (body - deep * 1.5 + drawn)[under]

    return tones


def banks(size, rows, seed):
    """The tones of banks one before another, down from the first of `rows`: (row, how big its heads are, its body's tone)."""
    rng = np.random.default_rng(seed)
    tones = np.full(size[::-1], np.nan)
    for i, (row, reach, body) in enumerate(rows):
        swell = rng.uniform(0, 6.28)
        long = rng.uniform(150, 260)
        line = lambda x, row=row, reach=reach: row + np.sin(x / long * 6.28 + swell) * reach * 0.42
        bank, place = (line, reach, body, rng), warped(size, seed + 10 * i)
        bodies(tones, place, bank, seed + 5 * i)
        lay_bank(tones, place, bank)

    return calmed(tones, 2)
