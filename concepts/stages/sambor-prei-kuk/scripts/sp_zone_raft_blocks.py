"""One laid block of laterite or worn stone at a time, for the ferry's far bank (sp_zone_raft_bank.py): sun on its
upper left, blue-teal shade at its lower right, its corners weathered, its stains and pits in clusters.
"""
import numpy as np

MOSS = [(142, 148, 84), (102, 118, 70), (70, 94, 72)]


def worn(wide, tall, rng):
    """the outline of a block that has stood in the weather: its corners gone, each by its own much, its edges uneven"""
    ys, xs = np.mgrid[0:tall, 0:wide]
    dents = np.repeat(rng.integers(0, 2, wide // 4 + 2), 4)[:wide]
    sides = np.repeat(rng.integers(0, 2, tall // 3 + 2), 3)[:tall, None]
    inside = (ys >= dents[None]) & (xs >= sides) & (xs < wide - np.roll(sides, 2, axis=0)) & (ys < tall - np.roll(dents, 5)[None])
    ends = ((xs, ys), (wide - 1 - xs, ys), (xs, tall - 1 - ys), (wide - 1 - xs, tall - 1 - ys))
    for gone, (x, y) in zip(rng.integers(1, 5, 4), ends):
        inside &= x * rng.uniform(0.6, 1.3) + y >= gone

    return inside


def block(wide, tall, ramp, rng, dim=0.0):
    """one block, its upper left in the sun and its lower right in the shade, stained and pitted in clusters"""
    ys, xs = np.mgrid[0:tall, 0:wide].astype(float)
    solid = worn(wide, tall, rng)
    rough = np.kron(rng.normal(0, 0.6, (tall // 2 + 1, wide // 3 + 1)), np.ones((2, 3)))[:tall, :wide]
    tone = 1.8 + (xs / wide - 0.4) * 1.2 + (ys / tall - 0.4) * 1.8 + rough + dim
    open_air = np.pad(solid, 1)
    tone[solid & ~open_air[:-2, 1:-1] & (xs < wide * 0.75)] = dim
    tone[solid & ~open_air[1:-1, :-2] & (ys < tall * 0.6)] = 0.8 + dim
    tone[solid & (~open_air[2:, 1:-1] | ~open_air[1:-1, 2:])] = 5
    if wide > 17:
        # a crack that runs down it, its right lip in the light
        x = int(rng.integers(6, wide - 7))
        for y in range(1, int(rng.integers(4, tall - 1))):
            x += int(rng.integers(-1, 2))
            tone[y, x], tone[y, x + 1] = 4.4, 0.8

    out = np.zeros((tall, wide, 4))
    out[..., :3] = np.array(ramp, float)[np.clip(np.rint(tone), 0, 5).astype(int)]
    out[..., 3] = solid * 255

    return mossed(out, solid, rng) if rng.random() < 0.4 else out


def mossed(out, solid, rng):
    # it sits on the block's upper edge out of the joint over it, and runs down where the wet does
    tall, wide = solid.shape
    start, long = int(rng.integers(0, wide // 2)), int(rng.integers(6, 14))
    for x in range(start, min(wide, start + long)):
        top = int(np.argmax(solid[:, x]))
        for j in range(int(rng.integers(1, 4)) + (x % 5 == 2) * int(rng.integers(0, 4))):
            if top + j < tall and solid[top + j, x]:
                out[top + j, x, :3] = MOSS[min(2, j)]

    return out
