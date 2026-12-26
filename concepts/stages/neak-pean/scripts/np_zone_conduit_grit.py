"""A trickle of grit out of the cracked vault over the Conduit's squeeze, `fx/conduit-grit-0..7`."""
import numpy as np
from PIL import Image


def grit(frame):
    """A trickle of it from the foot of the crack: a clot that comes apart on its way to the floor."""
    values = np.zeros((56, 20, 4), np.uint8)
    rng = np.random.default_rng(19)
    for _ in range(26):
        late, side, fast = rng.uniform(0, 3), rng.normal(0, 1), rng.uniform(5.2, 7.6)
        fallen = frame - late
        if fallen < 0:
            continue

        x, y = int(10 + side * (1 + fallen * 0.7)), int(fallen * fast + 0.5 * fallen**2)
        if y < 55:
            values[y, x] = (150, 176, 140, 255) if fast > 6.4 else (92, 128, 108, 255)
        elif fallen < 8:
            values[54, np.clip(x + int(side * 3), 0, 19)] = (92, 128, 108, 255)

    return Image.fromarray(values)


def build():
    return {f'conduit-grit-{frame}': grit(frame) for frame in range(8)}
