"""How the raiders' lamps light the walls under the Gallery Roofs, stone by stone: amber round the wick, then
rust-brown stones, then some that have the light along the edge they turn to it and no more, then the wall's
own blue. No light is laid half clear over the blue: that only makes mud of both."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_fall_light import LEFT, TOP
from bm_scene_fall_stones import block
from bm_scene_roofs_courses import COLD

# the cold wall step for step, the nearer the lamp the later in the row
WARMING = np.stack([
    COLD,
    ramp('#1c3448', '#2a4759', '#3c5a69', '#506f79', '#6a878a', '#88a09b', '#abb9ac', '#d2dac6'),
    ramp('#273642', '#3b4a50', '#555f5a', '#716f5e', '#8f8468', '#ad9d76', '#cbb98c', '#e6d8b0'),
    ramp('#3c2f28', '#5a412c', '#7d5631', '#a17038', '#c08b45', '#d8a658', '#ebc277', '#f8dda2'),
    ramp('#5a3a1f', '#855423', '#b0762b', '#d39737', '#eab64d', '#f7d06c', '#ffe594', '#fff5c8'),
])
RUST, AMBER = 3, 4
# how near a stone's middle is to the wick for each, 1 at it and 0 where the light ends: past that it has the
# light along one edge, and a little further the wall is as it was
LAST, EDGE, BROWN, GOLD = -0.3, 0.0, 0.24, 0.6


def by_lamp(out, lamp, seed=5, course=8, mean=18):
    """The wall `out` round a lamp, each of its stones laid anew in the light it has. `lamp`: the middle of its
    flame and how far it lights the wall."""
    tall, wide = out.shape[:2]
    random = np.random.default_rng(seed)
    for row in range(-int(random.integers(0, course)), tall, course):
        x = -int(random.integers(0, mean))
        while x < wide:
            across = int(random.integers(mean - 6, mean + 7))
            aside, down = x + across / 2 - lamp[0], row + course / 2 - lamp[1] - 2
            near = 1 - np.hypot(aside, down * 1.25) / lamp[2] + random.uniform(-0.07, 0.07)
            if near > LAST:
                face = lit_stone((course, across), near, (aside, down), random)
                set_in(out, face, x, row)

            x += across


def lit_stone(size, near, away, random):
    """One stone: rust or amber if it is near, or else blue with the light along the edge that looks at the
    lamp, which lies `away` from it."""
    tall, wide = size
    y, x = np.mgrid[0:tall, 0:wide]
    grain = noise((max(wide, 24), 24), (7, 3), int(random.integers(1 << 20)))[:tall, :wide]
    tone = 3.1 + random.uniform(-0.5, 0.5) + (grain > 0.34) - (grain < -0.42)
    facing = (y == 0) if away[1] > 0 else (y == tall - 2)
    beside = (x == wide - 2) if away[0] < 0 else (x == 0)
    tone = tone + (facing | beside) * 1.2 - ((y == 0) if away[1] <= 0 else (y == tall - 2)) * 0.8
    tone = np.where((y == tall - 1) | (x == wide - 1), 0.6, tone)
    tone[0, 0] = tone[0, -2] = tone[-2, 0] = 1.4

    ramp_of = WARMING[AMBER if near > GOLD else RUST if near > BROWN else 0]
    face = ramp_of[np.clip(tone.round(), 0, 7).astype(int)]
    if EDGE < near <= BROWN:
        lit = (facing | beside & (np.abs(y - tall / 2) < 2)) & (tone > 2)
        face[lit] = WARMING[RUST][4]

    return face


def set_in(out, face, x, row):
    """The stone in its place, as far as there is a wall."""
    tall, wide = face.shape[:2]
    rows, columns = np.mgrid[row:row + tall, x:x + wide]
    here = (rows >= 0) & (rows < out.shape[0]) & (columns >= 0) & (columns < out.shape[1])
    here[here] = out[rows[here], columns[here], 3] > 0
    out[rows[here], columns[here], :3] = face[here]


def glow(out, wick, reach, seed=5):
    """What a candle lights in a small dark room: amber round it, rust-brown past that, and the dark."""
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    near = 1 - np.hypot(x - wick[0], (y - wick[1]) * 1.15) / reach + noise(x.shape[::-1], (7, 5), seed) * 0.12
    step = np.abs(out[..., None, :3].astype(int) - COLD[None, None]).sum(-1).argmin(-1)
    for start, light in ((0.0, RUST), (0.5, AMBER)):
        lit = (near > start) & (out[..., 3] > 0)
        out[lit, :3] = WARMING[light, np.clip(step - (near < start + 0.14), 0, 7)][lit]


# the corbels of the eave over the lamp: [left, right, foot] of each
CORBELS = ((0, 15, 9), (14, 26, 12), (25, 43, 10), (42, 57, 12))


# and the light on each: the one far to the left has it along its lower edge alone
EAVE_LIGHT = (0, RUST, AMBER, RUST)


def lit_eave(wide=57, tall=13):
    """The stones of the roof's underside over the lamp, lit from below: a flame that is so near lights
    whatever is over it as well."""
    rgb, there = np.zeros((tall, wide, 3)), np.zeros((tall, wide), bool)
    for number, (left, right, foot) in enumerate(CORBELS):
        tones = WARMING[EAVE_LIGHT[number]]
        found = block(rgb, (LEFT + left, TOP, LEFT + right, TOP + foot), tones, 2.8, 61 + number)
        there[:foot, left:right] |= found
        rgb[foot - 2, left + 2:right - 2] = tones[5] if number else WARMING[RUST][4]

    return Image.fromarray(np.dstack([rgb.round(), there * 255]).astype(np.uint8))
