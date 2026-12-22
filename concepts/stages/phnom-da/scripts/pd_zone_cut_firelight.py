"""The smith's fire on the bench round it: a small pool that falls off in steps on the stone; the anvil and the
half-sawn block have its light in their own pictures. The game lays it on with `color-dodge`, so it lights what is
drawn there and leaves the dark hollow behind dark. Columns are offsets in the zone, rows rows of the screen."""
import numpy as np

from pd_hill_kit import picture_of

LEFT, TOP, WIDE, TALL = 780, 66, 148, 84
FIRE = (848, 112)
# half the pool's width and height, and its steps from the flame outward
POOL = (44, 26)
STEPS = (0, 0.2, 0.45, 0.8)
GAIN = np.array((0.42, 0.25, 0.03))
# how much wider and taller the pool stands in each frame, a beat behind the flames
BREATH = (0, -1, 1)


def pool(breath):
    """Its steps break from stone to stone, as light on gravel does."""
    rows, columns = np.mgrid[TOP:TOP + TALL, LEFT:LEFT + WIDE]
    away = np.hypot((columns + 0.5 - FIRE[0]) / (POOL[0] + breath * 2), (rows + 0.5 - FIRE[1]) / (POOL[1] + breath))
    stones = np.repeat(np.random.default_rng(31).uniform(-0.07, 0.07, WIDE // 3 + 1), 3)[:WIDE]

    return np.array(STEPS)[np.clip(np.round((1 - away + stones) * 3.6), 0, 3).astype(int)]


def campfire(frame, flicker):
    """`cut-warm-fire`: how much each channel gains there."""
    gain = pool(BREATH[frame])[..., None] * GAIN * flicker

    return picture_of(np.dstack([gain * 255, np.where(gain.max(-1) > 0.01, 255, 0)]))
