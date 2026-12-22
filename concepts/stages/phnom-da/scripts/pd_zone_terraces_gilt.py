"""The gold that lies on the flood under what the sun has found: broken level strokes, close under the water's
line and further apart the nearer they come, each frame another set of them. Light on black, to be added."""
import numpy as np
from PIL import Image

from pd_fx_tools import long_runs, wavy

FRAMES = 4
# how wide and deep each lies, its brightest colour, and how much of its first rows it covers
GILT = {
    # the haze behind the gate and the scaffold
    'gate': dict(size=(132, 40), colour=(124, 92, 34), cover=1.75, seed=61),
    # the blind door in its shaft
    'door': dict(size=(66, 26), colour=(120, 82, 34), cover=1.6, seed=67),
    # the lantern in the first great vault
    'lantern': dict(size=(26, 16), colour=(168, 104, 34), cover=1.85, seed=71),
}


def gilt(name, frame):
    spec = GILT[name]
    wide, tall = spec['size']
    rows, columns = np.mgrid[0:tall, 0:wide].astype(float)
    down, across = rows / tall, np.abs(columns + 0.5 - wide / 2) / (wide / 2)
    lie = wavy((tall, 512), 34, 0.7, spec['seed'] + frame * 7)[:, :wide] + 0.5 * wavy((tall, 512), 90, 2.4, spec['seed'])[:, :wide]
    bar = 1.05 - spec['cover'] + down * 1.5 + np.clip(across - 0.35, 0, 1) * 2.1
    steps = sum(long_runs(lie > bar + 0.5 * step, 4).astype(int) for step in range(3))
    glow = steps / 3 * (1 - 0.45 * down)
    out = np.zeros((tall, wide, 4), np.uint8)
    out[..., :3] = (glow[..., None] * spec['colour']).round()
    out[steps > 0, 3] = 255

    return Image.fromarray(out)


def gilded_water():
    return {f'gilt-{name}-{frame}': gilt(name, frame) for name in GILT for frame in range(FRAMES)}
