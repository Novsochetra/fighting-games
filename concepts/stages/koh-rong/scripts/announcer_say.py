"""Stand-in announcer calls for Koh Rong (mission 19; Bokor's 18 is said again without its last
"All clear!"), spoken by macOS `say` instead of Kokoro, which is not on this machine, then made into the arcade
announcer by the chain of `tools/announcer_voice.py` (its ffmpeg has no rubberband here, so the
pitch goes down by resampling and the tempo is put back).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 announcer_say.py <number> <word> <last|more> [voice=Daniel]

writes mission-<number>-start.mp3 and mission-<number>-complete.mp3 (the last mission's clear call,
`last`, ends "All clear!") to the game's assets/audio/announcer/.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile

OUT = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/audio/announcer'
RATE = 44100
GAP = 0.2
HALL_WET = 0.32
PITCH = 0.88
VOICE_CHAIN = ','.join([
    f'asetrate={round(RATE * PITCH)}',
    f'aresample={RATE}',
    f'atempo={1 / PITCH:.4f}',
    'highpass=f=80',
    'equalizer=f=150:t=q:w=1:g=4',
    'equalizer=f=400:t=q:w=1.4:g=-3',
    'equalizer=f=2800:t=q:w=1.2:g=4',
    'acompressor=threshold=-20dB:ratio=4:attack=3:release=70:makeup=4dB',
    'volume=3dB',
    'asoftclip=type=tanh',
    'aresample=18500',
    'lowpass=f=8000',
    'aresample=44100',
    'apad=pad_dur=1.5',
])


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *map(str, args)], check=True)


def read(path):
    rate, samples = wavfile.read(path)
    samples = samples.astype(np.float32)
    if samples.ndim > 1:
        samples = samples.mean(axis=1)

    return samples / max(1.0, np.abs(samples).max()), rate


def trimmed(samples, threshold=0.008):
    loud = np.flatnonzero(np.abs(samples) > threshold)

    return samples[max(0, loud[0] - 200):loud[-1] + 1] if loud.size else samples


def faded(samples, rate, fade_in=0.006, fade_out=0.04):
    samples = samples.copy()
    rise, fall = int(fade_in * rate), int(fade_out * rate)
    samples[:rise] *= np.linspace(0, 1, rise)
    samples[-fall:] *= np.linspace(1, 0, fall)

    return samples


def spoken(pieces, voice, temp):
    parts = []
    for i, (text, rate_wpm) in enumerate(pieces):
        aiff, wav = temp / f'{i}.aiff', temp / f'{i}.wav'
        subprocess.run(['say', '-v', voice, '-r', str(rate_wpm), '-o', str(aiff), text], check=True)
        ffmpeg('-i', aiff, '-ac', '1', '-ar', RATE, wav)
        samples, _ = read(wav)
        parts += [faded(trimmed(samples), RATE), np.zeros(int(GAP * RATE), dtype=np.float32)]

    return np.concatenate(parts[:-1])


def hall_impulse(seconds=1.4, seed=7):
    random = np.random.default_rng(seed)
    time = np.arange(int(seconds * RATE)) / RATE
    tail = random.standard_normal(time.size) * np.exp(-time * 5.0)
    smooth = np.convolve(tail, np.ones(6) / 6, mode='same')
    impulse = np.concatenate([np.zeros(int(0.025 * RATE)), smooth])

    return (impulse / np.sqrt(np.sum(impulse ** 2))).astype(np.float32)


def finished(samples, peak_db=-1.0):
    loud = np.flatnonzero(np.abs(samples) > np.abs(samples).max() * 0.001)
    samples = faded(samples[: loud[-1] + 1], RATE, fade_in=0.002, fade_out=0.08)

    return samples / np.abs(samples).max() * 10 ** (peak_db / 20)


def announce(pieces, voice, out):
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        wavfile.write(temp / 'raw.wav', RATE, spoken(pieces, voice, temp))
        wavfile.write(temp / 'hall.wav', RATE, hall_impulse())
        ffmpeg('-i', temp / 'raw.wav', '-af', VOICE_CHAIN, temp / 'dry.wav')
        mix = (f'[0]asplit[dry][send];[send][1]afir=dry=1:wet=1:gtype=-1[hall];'
               f'[dry][hall]amix=inputs=2:weights=1 {HALL_WET}:normalize=0')
        ffmpeg('-i', temp / 'dry.wav', '-i', temp / 'hall.wav', '-filter_complex', mix, '-ac', '1',
               '-c:a', 'pcm_f32le', temp / 'wet.wav')
        mixed, _ = read(temp / 'wet.wav')
        wavfile.write(temp / 'done.wav', RATE, finished(mixed).astype(np.float32))
        ffmpeg('-i', temp / 'done.wav', '-ac', '1', '-b:a', '64k', '-map_metadata', '-1', out)


def main(number, word, last, voice='Daniel'):
    mission = (f'Mission {word}!', 150)
    name = f'mission-{int(number):02d}'
    clear = [('All clear!', 150)] if last == 'last' else []
    announce([mission, ('Start!', 150)], voice, OUT / f'{name}-start.mp3')
    announce([mission, ('Complete!', 150), *clear], voice, OUT / f'{name}-complete.mp3')
    print(name)


if __name__ == '__main__':
    main(*sys.argv[1:])
