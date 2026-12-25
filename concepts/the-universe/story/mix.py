import json
import subprocess
import sys

import numpy as np
import soundfile as sf
from instruments import RATE, passed
from scenes import SCENES, before_stars

# seconds before the narrator speaks: a blast is heard out first
WAITS = {'nothing': 0.7, 'bang': 2.5, 'dark': 0.9, 'stars': 0.7, 'galaxies': 0.9, 'home': 0.6, 'giant': 0.5, 'dust': 2.6, 'worlds': 1.0}
LEVELS = {'nothing': 1.5, 'bang': 0.46, 'dark': 0.75, 'stars': 0.95, 'galaxies': 0.55, 'home': 0.72, 'giant': 0.6, 'dust': 0.46, 'worlds': 0.66}
GAP = 0.3
UNDER_VOICE = 0.32


def spoken(name):
    line, _ = sf.read(f'line-{name}.wav')

    return np.concatenate([np.zeros(int(WAITS[name] * RATE)), line * 1.15])


def made_room(sound, voice):
    loud = np.sqrt(np.clip(passed(np.pad(voice, (0, max(0, len(sound) - len(voice))))[: len(sound)] ** 2, 'lowpass', 1.1, 1), 0, None))
    talk = np.clip(loud / 0.035, 0, 1)
    ahead = np.roll(talk, -int(0.18 * RATE))

    return sound * (1 - (1 - UNDER_VOICE) * ahead)[:, None]


def limited(sound):
    knee = 0.7
    size = np.abs(sound)

    return np.where(size > knee, np.sign(sound) * (knee + (0.96 - knee) * np.tanh((size - knee) / (0.96 - knee))), sound)


def joined(parts, channels):
    spans, sounds, at = {}, [np.zeros((int(GAP * RATE), channels))], GAP
    for name, sound in parts:
        spans[name] = [round(at * 1000), round(len(sound) / RATE * 1000)]
        gap = np.zeros((int(GAP * RATE), channels))
        sounds += [sound.reshape(-1, channels), gap]
        at += len(sound) / RATE + GAP

    return spans, np.concatenate(sounds)


def save(name, sound, *options):
    sf.write(f'{name}.wav', sound.astype(np.float32), RATE, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{name}.wav', *options, f'{sys.argv[1]}/{name}.mp3'], check=True)


voices = {make.__name__: spoken(make.__name__) for make in SCENES}
music = {make.__name__: limited(made_room(make().mixed() * LEVELS[make.__name__], voices[make.__name__])) for make in SCENES}

scene_spans, scenes = joined(music.items(), 2)
voice_spans, narrator = joined([(name, limited(voice)) for name, voice in voices.items()], 1)

save('scenes', scenes, '-b:a', '128k')
save('narrator', narrator, '-b:a', '72k')

bed = before_stars() * 0.45
edge = RATE // 4
save('before-stars', np.concatenate([bed[-edge:], bed, bed[:edge]]), '-b:a', '96k')

json.dump({'scenes': scene_spans, 'narrator': voice_spans}, open('spans.json', 'w'), indent=1)
print(json.dumps(scene_spans), json.dumps(voice_spans), sep='\n')
