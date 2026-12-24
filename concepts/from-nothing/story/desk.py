import numpy as np
from instruments import RATE, clock, passed, random
from scipy.signal import fftconvolve


def hall(seconds, bright=5200):
    time = clock(seconds)
    noise = random.standard_normal((len(time), 2))
    tail = np.zeros_like(noise)
    for cut, lasts in [(280, 1.0), (1100, 0.8), (3000, 0.5), (bright, 0.28)]:
        tail += passed(noise, 'lowpass', cut, 1) * np.exp(-6.9 * time / (seconds * lasts))[:, None]

    tail *= np.clip(time / 0.03, 0, 1)[:, None]
    tail = passed(tail, 'highpass', 90, 1)

    return tail / np.sqrt((tail**2).sum(0)).mean()


HALL = hall(6.5)


class Scene:
    def __init__(self, seconds, tail=7.0):
        self.seconds = seconds
        self.dry = np.zeros((int((seconds + tail) * RATE), 2))
        self.wet = np.zeros_like(self.dry)

    def add(self, sound, at=0.0, level=1.0, far=0.4):
        start = int(at * RATE)
        end = min(start + len(sound), len(self.dry))
        part = sound[: end - start] * level
        self.dry[start:end] += part * (1 - far * 0.6)
        self.wet[start:end] += part * far

        return self

    def mixed(self):
        rung = np.stack([fftconvolve(self.wet[:, side], HALL[:, side])[: len(self.dry)] for side in (0, 1)], 1)
        whole = passed(self.dry + rung * 0.9, 'highpass', 24)
        ending = np.clip((len(whole) - np.arange(len(whole))) / (3 * RATE), 0, 1)

        return whole * (ending**1.5)[:, None]
