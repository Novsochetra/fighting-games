import numpy as np
from scipy.signal import butter, sosfilt

RATE = 44100
random = np.random.default_rng(138)

A4 = 440.0
NAMES = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}


def pitch(name):
    step = NAMES[name[0]] + name.count('s', 1) - name.count('b', 1)

    return A4 * 2 ** ((step - 9) / 12 + int(name[-1]) - 4)


def clock(seconds):
    return np.arange(int(seconds * RATE)) / RATE


def swell(time, rise, fall):
    end = time[-1]
    up = np.clip(time / rise, 0, 1)
    down = np.clip((end - time) / fall, 0, 1)

    return np.sin(up * np.pi / 2) ** 2 * np.sin(down * np.pi / 2) ** 2


def passed(sound, kind, cut, order=2):
    return sosfilt(butter(order, cut, kind, fs=RATE, output='sos'), sound, axis=0)


def slow_noise(count, speed):
    knots = random.standard_normal(int(count / RATE * speed) + 4)
    spots = np.linspace(1, len(knots) - 2, count)

    return np.interp(spots, np.arange(len(knots)), knots)


def pan(sound, place):
    angle = (place + 1) * np.pi / 4

    return np.stack([sound * np.cos(angle), sound * np.sin(angle)], 1)


# many bows never agree on the pitch, which is what makes one section of strings out of saws
def strings(notes, seconds, rise=3.0, fall=4.0, bright=1800, players=6):
    time = clock(seconds)

    shape = swell(time, rise, fall)
    total = np.zeros((len(time), 2))
    for name in notes:
        for player in range(players):
            drift = 1 + 0.0022 * random.standard_normal() + 0.0009 * slow_noise(len(time), 3)
            shake = 1 + 0.003 * np.sin(2 * np.pi * random.uniform(4.6, 5.6) * time + player) * np.clip(time / 2, 0, 1)
            phase = 2 * np.pi * np.cumsum(pitch(name) * drift * shake) / RATE + random.uniform(0, 6)

            tone = np.zeros(len(time))
            for part in range(1, 18):
                frequency = part * pitch(name)
                if frequency > 9000:
                    break

                opening = bright * (0.45 + 0.55 * shape)
                tone += np.sin(part * phase) / part / (1 + (frequency / opening) ** 2)

            total += pan(tone, random.uniform(-0.85, 0.85))

    return total * shape[:, None] / (len(notes) * players) ** 0.5


AH = [(730, 90, 1.0), (1090, 110, 0.5), (2440, 160, 0.18), (3400, 220, 0.08)]
OO = [(330, 70, 1.0), (870, 100, 0.28), (2240, 150, 0.05)]


def choir(notes, seconds, rise=3.0, fall=4.0, vowel=AH, singers=6):
    time = clock(seconds)

    total = np.zeros((len(time), 2))
    for name in notes:
        for _ in range(singers):
            shake = 1 + 0.0055 * np.sin(2 * np.pi * random.uniform(4.8, 6.1) * time + random.uniform(0, 6)) * np.clip(time / 1.5, 0, 1)
            drift = 1 + 0.003 * random.standard_normal() + 0.0014 * slow_noise(len(time), 2)
            phase = 2 * np.pi * np.cumsum(pitch(name) * shake * drift) / RATE + random.uniform(0, 6)

            tone = np.zeros(len(time))
            for part in range(1, 26):
                frequency = part * pitch(name)
                if frequency > 5000:
                    break

                mouth = sum(level / (1 + ((frequency - at) / width) ** 2) for at, width, level in vowel)
                tone += np.sin(part * phase) * (mouth + 0.02) / part**0.4

            total += pan(tone, random.uniform(-0.8, 0.8))

    breath = passed(random.standard_normal((len(time), 2)), 'bandpass', [900, 4200]) * 0.05
    shape = swell(time, rise, fall)

    return (total / (len(notes) * singers) ** 0.5 + breath) * shape[:, None]


# the partials above the first keep the low end alive on a phone, which cannot play the first
def deep(name, seconds, rise=3.0, fall=4.0, grit=0.5):
    time = clock(seconds)
    root = pitch(name)
    beat = 0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * time + 1)
    left = sum(np.sin(2 * np.pi * root * part * 1.0006**part * time) * grit ** (part - 1) for part in range(1, 7))
    right = sum(np.sin(2 * np.pi * root * part / 1.0006**part * time) * grit ** (part - 1) for part in range(1, 7))

    return np.stack([left, right], 1) * (swell(time, rise, fall) * beat)[:, None]


def glass(name, ring=5.0, place=0.0):
    time = clock(ring)
    parts = [(1, 1, 1.0), (2.76, 0.32, 0.55), (5.4, 0.12, 0.3), (8.93, 0.05, 0.18)]
    tone = sum(level * np.sin(2 * np.pi * pitch(name) * ratio * time) * np.exp(-time / (ring * 0.28 * lasts)) for ratio, level, lasts in parts if pitch(name) * ratio < 16000)

    return pan(tone * np.clip(time / 0.006, 0, 1), place)


def felt_piano(name, ring=5.5, touch=0.6, place=0.0):
    time = clock(ring)

    root = pitch(name)
    tone = np.zeros(len(time))
    for part in range(1, 14):
        frequency = root * part * np.sqrt(1 + 0.0004 * part**2)
        if frequency > 8000:
            break

        level = touch ** (part - 1) / part**0.5
        for detune in (0.9995, 1.0004):
            tone += level * np.sin(2 * np.pi * frequency * detune * time) * np.exp(-time * (0.55 + 0.32 * part) * (root / 260) ** 0.4)

    knock = passed(random.standard_normal(len(time)), 'lowpass', 500) * np.exp(-time / 0.018) * 0.25

    return pan((tone + knock) * np.clip(time / 0.004, 0, 1), place)


def boom(seconds=9.0, top=95, bottom=27, blast=6500):
    time = clock(seconds)
    phase = bottom * time + (top - bottom) * 0.16 * (1 - np.exp(-time / 0.16))
    body = np.tanh(2.6 * np.sin(2 * np.pi * phase) * np.exp(-time / 1.5))
    second = np.sin(2 * np.pi * (2.02 * phase)) * np.exp(-time / 0.9) * 0.35

    air = np.zeros((len(time), 2))
    noise = random.standard_normal((len(time), 2))
    for cut, lasts, level in [(blast, 0.09, 0.6), (1600, 0.5, 0.9), (420, 1.6, 2.4), (130, 3.0, 5.0)]:
        air += passed(noise, 'lowpass', cut) * np.exp(-time / lasts)[:, None] * level

    return (body + second)[:, None] * 0.9 + air * 0.55


def wind(seconds, low, high, rise, fall, moves=0.35):
    time = clock(seconds)
    noise = random.standard_normal((len(time), 2))

    total = np.zeros_like(noise)
    for centre in np.geomspace(low, high, 6):
        band = passed(noise, 'bandpass', [centre * 0.86, centre * 1.16], 1)
        total += band * np.clip(0.5 + 0.5 * slow_noise(len(time), moves), 0, None)[:, None] * (low / centre) ** 0.35

    return total * swell(time, rise, fall)[:, None]


def drawn_in(seconds, notes):
    ringing = sum(glass(name, seconds, place) for name, place in notes)
    dust = random.standard_normal((len(clock(seconds)), 2))
    dust = passed(dust, 'bandpass', [300, 5200], 1) * np.exp(-clock(seconds) / (seconds * 0.2))[:, None]

    return (ringing * 0.35 + dust * 0.3)[::-1]
