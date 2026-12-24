import subprocess

import numpy as np
import soundfile as sf

# seconds into the take at which each line starts, as a speech recognizer heard it
STARTS = {'nothing': 0.0, 'bang': 6.1, 'dark': 16.4, 'stars': 28.3, 'galaxies': 37.6, 'home': 46.9, 'giant': 54.0, 'dust': 62.0, 'worlds': 73.6}
WARM_AND_CLEAR = (
    'highpass=f=62,equalizer=f=135:t=q:w=0.9:g=2.5,equalizer=f=380:t=q:w=1.1:g=-2,'
    'equalizer=f=3600:t=q:w=0.9:g=2.5,treble=g=2:f=8000,'
    'acompressor=threshold=-24dB:ratio=2.6:attack=12:release=180:makeup=2,deesser=i=0.25,aresample=44100'
)
STEP = 0.01


def middle_of_longest_pause(quiet, around):
    longest, middle, run = 0, int(around / STEP), 0
    for i in range(int((around - 0.75) / STEP), min(int((around + 0.45) / STEP), len(quiet))):
        run = run + 1 if quiet[i] else 0
        if run > longest:
            longest, middle = run, i - run // 2

    return middle


def trimmed(line, loudness, rate):
    heard = np.flatnonzero(loudness > 0.008) * int(STEP * rate)
    line = line[max(0, heard[0] - int(0.06 * rate)) : heard[-1] + int(0.25 * rate)].copy()

    rise, fall = int(0.03 * rate), int(0.12 * rate)
    line[:rise] *= np.linspace(0, 1, rise)
    line[-fall:] *= np.linspace(1, 0, fall)

    return line


subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'take.wav', '-af', WARM_AND_CLEAR, '-ac', '1', 'clean.wav'], check=True)

take, rate = sf.read('clean.wav')
hop = int(STEP * rate)
loudness = np.array([np.sqrt((take[i : i + hop] ** 2).mean()) for i in range(0, len(take) - hop, hop)])
cuts = [0, *(middle_of_longest_pause(loudness < 0.006, at) for at in list(STARTS.values())[1:]), len(loudness)]

for name, start, end in zip(STARTS, cuts, cuts[1:]):
    sf.write(f'line-{name}.wav', trimmed(take[start * hop : end * hop], loudness[start:end], rate), rate)
