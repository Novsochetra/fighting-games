# Strudel's own noise is one two-second loop, and copies of it on top of each other buzz
import json
import sys
import wave

import numpy as np
from scipy import signal

RATE, SECONDS = 44100, 24
SIZE = RATE * SECONDS
random = np.random.default_rng(7)


def coloured(fall):
    bins = np.fft.rfftfreq(SIZE, 1 / RATE)
    shape = np.maximum(bins, 25) ** (-fall / 2)
    shape[bins < 18] = 0

    # each side has noise of its own, so the fire is wide
    sides = [np.fft.irfft(np.fft.rfft(random.standard_normal(SIZE)) * shape, SIZE) for _ in range(2)]

    return np.stack(sides, 1)


def swirl(slowest, fastest, depth):
    # gas tears itself apart at every size at once: big slow gusts and small quick ones
    band = signal.butter(1, [slowest, fastest], 'band', fs=RATE, output='sos')
    gust = signal.sosfilt(band, random.standard_normal(SIZE))

    return np.exp(depth * gust / gust.std())[:, None]


def shock():
    length = int(RATE * random.uniform(0.002, 0.009))
    size = min(random.pareto(2.6) + 0.2, 5)

    # the shocks of a rocket are steep on the way up and soft on the way down
    return size * np.linspace(1, -0.35, length)


def crackle():
    track = np.zeros((SIZE, 2))
    chance = 70 / RATE * np.minimum(swirl(0.5, 4, 0.9)[:, 0], 6)

    for at in np.flatnonzero(random.random(SIZE) < chance):
        side = random.uniform(0.25, 0.75)
        sound = shock()[: SIZE - at]
        track[at : at + len(sound)] += sound[:, None] * [1 - side, side]

    return track


def save(name, sound):
    level = np.clip(sound / np.sqrt((sound**2).mean()) * 0.14, -0.98, 0.98)

    with wave.open(f'{sys.argv[1]}/{name}', 'wb') as file:
        file.setparams((2, 2, RATE, 0, 'NONE', ''))
        file.writeframes((level * 32767).astype(np.int16).tobytes())


fire = [
    coloured(2) * swirl(0.4, 9, 0.22),
    coloured(1.1) * swirl(1.5, 40, 0.34),
    coloured(0.2) * swirl(3, 90, 0.45),
    crackle(),
]
names = [f'fire-{i}.wav' for i in range(len(fire))]

for name, sound in zip(names, fire):
    save(name, sound)

print(json.dumps(names))
