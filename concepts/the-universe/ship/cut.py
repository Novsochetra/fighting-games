import json
import subprocess
import sys
import wave

import numpy as np
from scipy import signal

RATE = 44100
BAR = 4 * RATE
PAD = int(0.3 * RATE)
GAP = int(0.25 * RATE)
FADE = int(0.4 * RATE)

# loudness is taken over 100 Hz, as the speaker of a phone plays nothing under it
LOOPS = {'idle': (8, -24), 'burn': (8, -21), 'rush': (8, -22), 'hover': (4, -22)}
CUES = {
    'wake': (2.9, -20),
    'surge': (2.1, -17),
    'leap': (5, -15),
    'liftOff': (5, -16),
    'touchDown': (2.9, -17),
    'warp': (7.4, -15),
}


def read(name):
    with wave.open(f'out/{name}.wav') as file:
        frames = file.readframes(file.getnframes())

    return np.frombuffer(frames, np.int16).reshape(-1, 2) / 32768


def heard(sound):
    passed = signal.butter(2, 100, 'high', fs=RATE, output='sos')

    return signal.sosfilt(passed, sound, axis=0)


def level(sound):
    return 20 * np.log10(np.sqrt((sound**2).mean()) + 1e-9)


def loudest(sound):
    step = RATE // 5

    return max(level(sound[i : i + step]) for i in range(0, len(sound) - step, step))


def louder(sound, by):
    raised = sound * 10 ** (by / 20)

    # a soft knee at the top, so a kick never clips
    over = np.abs(raised) > 0.6
    raised[over] = np.sign(raised[over]) * (0.6 + 0.3 * np.tanh((np.abs(raised[over]) - 0.6) / 0.3))

    return raised


def loop(name, seconds, wanted):
    whole = read(name)
    start, end = 2 * BAR, 2 * BAR + seconds * RATE
    ring = whole[start:end].copy()

    blend = np.linspace(0, 1, FADE)[:, None]
    before = whole[start - FADE : start]
    ring[-FADE:] = ring[-FADE:] * np.sqrt(1 - blend) + before * np.sqrt(blend)

    ring = louder(ring, wanted - level(heard(ring)))

    return np.concatenate([ring[-PAD:], ring, ring[:PAD]])


def cue(name, seconds, wanted):
    sound = read(name)[: int(seconds * RATE)].copy()

    tail = min(len(sound) // 4, int(1.2 * RATE))
    sound[-tail:] *= np.linspace(1, 0, tail)[:, None] ** 2

    return louder(sound, wanted - loudest(heard(sound)))


def milliseconds(samples):
    return round(samples / RATE * 1000)


def write(tape, path):
    sound = np.concatenate(tape).astype(np.float32).tobytes()
    raw = ['-f', 'f32le', '-ar', str(RATE), '-ac', '2', '-i', '-']
    mp3 = ['-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', '96k']

    subprocess.run(['ffmpeg', '-v', 'error', '-y', *raw, *mp3, path], input=sound, check=True)


tape = []
spans = {'loops': {}, 'cues': {}}
at = 0

for name, (seconds, wanted) in LOOPS.items():
    sound = loop(name, seconds, wanted)
    spans['loops'][name] = [milliseconds(at + PAD), seconds * 1000, True]
    tape += [sound, np.zeros((GAP, 2))]
    at += len(sound) + GAP

for name, (seconds, wanted) in CUES.items():
    sound = cue(name, seconds, wanted)
    spans['cues'][name] = [milliseconds(at), round(seconds * 1000)]
    tape += [sound, np.zeros((GAP, 2))]
    at += len(sound) + GAP

write(tape, sys.argv[1])
print(json.dumps(spans))
