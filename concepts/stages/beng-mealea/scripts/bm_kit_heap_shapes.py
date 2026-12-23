"""The stones a heap is made of: cut blocks lying at any angle, their corners knocked off, and round
worn lumps. A shape knows how deep each pixel lies in it and how squarely its nearest side faces
the light."""
from dataclasses import dataclass

import numpy as np

# from the upper left as everywhere, but low: it is the last of the day, along the left of things
LIGHT = np.array([-0.76, -0.65])


@dataclass(frozen=True)
class Shape:
    """`deep` is above 0 inside the stone; `lit` runs from -1 to 1; `along` and `into` are a pixel's
    place on the stone's own face, along its bed and up from it, in pixels."""
    deep: np.ndarray
    lit: np.ndarray
    along: np.ndarray
    into: np.ndarray
    level: bool = True

    @property
    def mask(self):
        return self.deep > 0


def canvas(wide, tall):
    """Pixel middles round a stone's own middle, with room for it at any angle."""
    half = int(np.ceil(np.hypot(wide, tall) / 2)) + 2
    y, x = np.mgrid[-half:half + 1, -half:half + 1].astype(float)

    return x, y


def corners(wide, tall, random, worn):
    """A block's outline, clockwise: every corner cut back by its own amount, no side quite true."""
    x, y = wide / 2, tall / 2
    spots = []
    for across, down, first in ((-x, -y, 'up'), (x, -y, 'along'), (x, y, 'up'), (-x, y, 'along')):
        cut_x, cut_y = random.uniform(0.6, worn, 2)
        in_x, in_y = -np.sign(across) * cut_x, -np.sign(down) * cut_y
        pair = [(across, down + in_y), (across + in_x, down)]
        spots += pair if first == 'up' else pair[::-1]

    return np.array(spots) + random.uniform(-0.5, 0.5, (8, 2))


def block(wide, tall, angle, random, worn=2.6):
    x, y = canvas(wide, tall)
    # a small stone keeps its corners, or it is a ball
    worn = max(0.7, min(worn, 0.24 * min(wide, tall)))
    turn = np.radians(angle)
    along, down = x * np.cos(turn) + y * np.sin(turn), -x * np.sin(turn) + y * np.cos(turn)
    spots = corners(wide, tall, random, worn)
    ends = np.roll(spots, -1, 0)
    sides = ends - spots
    out = np.column_stack([sides[:, 1], -sides[:, 0]]) / np.hypot(*sides.T)[:, None]
    far = np.stack([(along - at[0]) * way[0] + (down - at[1]) * way[1] for at, way in zip(spots, out)])
    world = np.column_stack([out[:, 0] * np.cos(turn) - out[:, 1] * np.sin(turn), out[:, 0] * np.sin(turn) + out[:, 1] * np.cos(turn)])
    lit = (world @ LIGHT)[far.argmax(0)]

    return Shape(-far.max(0), lit, along + wide / 2, tall / 2 - down, abs(angle) < 14)


def lump(wide, tall, angle, random, square=2.6, wobble=0.1):
    x, y = canvas(wide, tall)
    turn = np.radians(angle)
    along, down = x * np.cos(turn) + y * np.sin(turn), -x * np.sin(turn) + y * np.cos(turn)
    around = np.arctan2(down, along)
    starts = random.uniform(0, 2 * np.pi, 3)
    uneven = 1 + wobble * sum(np.sin(waves * around + start) / waves * 1.6 for waves, start in zip((2, 3, 5), starts))
    far = (np.abs(along / wide * 2) ** square + np.abs(down / tall * 2) ** square) ** (1 / square) / uneven
    away = np.hypot(x / wide, y / tall) + 1e-6
    lit = (x / wide * LIGHT[0] + y / tall * LIGHT[1]) / away

    return Shape((1 - far) * min(wide, tall) / 2, lit, along + wide / 2, tall / 2 - down)
