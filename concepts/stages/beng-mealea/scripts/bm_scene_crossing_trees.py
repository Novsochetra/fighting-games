"""Trees of the far shore: the low hazy line, cut out of the painting it stands in, and the sugar palms,
drawn leaf by leaf."""
import numpy as np
from PIL import Image

from bm_art import snapped, without_specks
from bm_pieces import WEIGHTS
from bm_scene_crossing_crowns import painted
from bm_scene_crossing_fans import fan, stroke
from bm_scene_crossing_parts import RAMPS, clear, lay, parts_of, picture, recast

# where the meadow's own small palms stand in it, and how far from there other crowns are taken
LONE = ((26, 20), (70, 25), (122, 25), (212, -30), (241, -60), (257, -80))


def low_line(wide):
    """The meadow's far trees, whole crowns only, a second and paler line of them behind the first."""
    strip = snapped('sky-moat', keyed=False).crop((0, 91, 317, 110))
    rgb, solid = parts_of(strip)
    row = np.arange(strip.height)[:, None]
    # its own palms stand too far off to be more than a smudge: other crowns go in their places
    columns = np.arange(strip.width)
    for x, away in LONE:
        near = np.abs(np.arange(strip.width) - x) < 10
        columns[near] = np.arange(strip.width)[near] + away

    rgb, solid = rgb[:, columns], solid[:, columns]
    whole = without_specks(picture(rgb, solid & ((rgb @ WEIGHTS < 112) & (row > 2) | (row > 9))), 40)
    line = recast(whole, 40, 170, (1, 6), (1, 5), 'leaf', 2)
    out = clear(wide, 24)
    for x in range(0, wide, 317):
        lay(out, line, x, 23)

    return out


# the leaves of a far head, back to front, as `fan` takes them, for a head of the common size
FAR = ((0.5, 8, 7, 0.5, 1, 1), (-0.02, 8, 7, 0.54, 2, 1), (1.02, 8, 7, 0.54, 2, 2), (-0.28, 6, 6, 0.5, 2, 1), (1.27, 7, 6, 0.5, 2, 1),
       (0.3, 9, 7, 0.5, 1, 2), (0.7, 9, 7, 0.5, 1, 3), (0.16, 4, 6, 0.5, 2, 2), (0.86, 5, 7, 0.54, 2, 3), (0.5, 3, 6, 0.5, 1, 3))


def palm_crown(seed, size=1.0):
    """The head of a sugar palm: leaves clear of each other, sky between their stalks, those that look up and
    left in the sun, a dead one or two under it. One leaf is gone from every head, and never the same."""
    random = np.random.default_rng(seed)
    tones, heart = np.full((34, 40), np.nan), (20, 15)
    for out in (-2, 1, 3):
        stroke(tones, (heart[0] + out, heart[1] + 2), (heart[0] + out * 1.6, heart[1] + int(random.integers(7, 13))), 0, 3 if out < 0 else 1)

    gone = int(random.integers(0, 7))
    for number, (way, stalk, reach, spread, bend, green) in enumerate(FAR):
        if number != gone:
            turned = way + random.uniform(-0.06, 0.06)
            fan(tones, heart, (turned, stalk * size * random.uniform(0.85, 1.15), reach * size, spread, bend, green), 1)

    return tones


def palm(kind, tall, trunk=(5, 4, 3, 2)):
    """A whole sugar palm `tall` rows high, its trunk two or three pixels broad, swollen under the head,
    leaning a little and lit down its left. Kinds of it, each with a head and a lean of its own, and a fifth that hangs far out over the water.
    `trunk` is its steps of light: the left side of it, its face, its right side, a scar."""
    seed, size, lean, broad = ((3, 1.15, 3, 2), (8, 1.0, -2, 2), (14, 1.25, 4, 3), (21, 1.08, -4, 3), (31, 0.76, 7, 2))[kind]
    head = painted(palm_crown(seed, size), 'leaf')
    out = clear(head.width + 8, tall)
    pixels = np.asarray(out).copy()
    stone = RAMPS['stone']
    for row in range(15, tall):
        up = (tall - row) / (tall - 17)
        x = out.width // 2 + round(lean * (up ** 1.6 - 1))
        wide = broad + (0.62 < up < 0.8) + (up < 0.06)
        for step in range(wide):
            pixels[row, x - wide // 2 + step] = (*stone[trunk[0] if step == 0 else trunk[1] if step < wide - 1 else trunk[2]], 255)

        if row % 5 == 0:
            pixels[row, x - wide // 2 + wide - 1] = (*stone[trunk[3]], 255)

    return lay(Image.fromarray(pixels), head, (out.width - head.width) // 2, head.height - 1)


def palm_head(tree):
    """The rows of a palm its head is in."""
    return np.arange(tree.height)[:, None] <= 27
