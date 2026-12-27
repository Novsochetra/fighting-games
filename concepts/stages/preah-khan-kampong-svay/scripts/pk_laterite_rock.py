"""How the Laterite Road's stone is painted: one red-brown rock on one ramp of inks, lighter to its top and to the sun,
darker and calmer to its foot. A joint is one pixel, a step or two darker than the stones it parts; the dark outline goes
round the whole mass and into its hollows, never round a stone.
"""
import numpy as np

from pk_sheet import colour

# from the deepest hollow to the sun on an edge
RED = '26242b 3a2a2e 512f2f 683630 7e3f32 944936 a8573b ba6943 cc844f e0a565'.split()
BROWN = '26252b 372e2b 4b362d 603d2f 754b34 89593a 9c6841 b07d4b c4955b dab373'.split()
SAND = '2e2829 4a3b36 66513f 80674a 97795a ac8b62 bf9d70 cfb07c dec18c eed6a4'.split()
MOSS = '2a2a24 3a3727 4d472d 615835 756a3f 8a7c4b 9e8f59 b2a36b c4b57f d6c896'.split()
EARTH = '2a2527 3d2f2b 523c31 664b39 7a5b43 8c6c4d 9f7f5a b2936a c6a87c d8bd90'.split()
# laterite that has gone dull in the weather, for a wall fighters stand before: their skin and leather are the red's own tones
COOL = '24282a 302f2d 413934 53463c 665546 796552 8d7861 a28d73 b8a387 cfbb9c'.split()
# the lake's own mud, dried to stone
MUD = '2a2c2c 3e3a35 544b3f 6c604e 84765e 9c8c6e b19f7c c4b18a d6c499 e6d6ab'.split()
RAMPS = {
    name: np.array([colour(code) for code in codes])
    for name, codes in (('red', RED), ('brown', BROWN), ('sand', SAND), ('earth', EARTH), ('moss', MOSS), ('cool', COOL), ('mud', MUD))
}
LAST = len(RED) - 1


def value_noise(shape, cell, seed, at=(0, 0)):
    """Smooth noise from -1 to 1 on the world's own columns and rows: `cell` is how tall and wide one swell of it is."""
    grid = np.random.default_rng(seed).uniform(-1, 1, (64, 512))
    (rows, columns), (tall, wide) = shape, cell
    y, x = (np.arange(rows) + at[1]) / tall, (np.arange(columns) + at[0] + 4096) / wide
    top, left = np.floor(y).astype(int), np.floor(x).astype(int)
    down, across = (y - top)[:, None], (x - left)[None]
    down, across = (part * part * (3 - 2 * part) for part in (down, across))
    corner = lambda i, j: grid[np.ix_((top + i) % 64, (left + j) % 512)]
    upper = corner(0, 0) * (1 - across) + corner(0, 1) * across
    lower = corner(1, 0) * (1 - across) + corner(1, 1) * across

    return upper * (1 - down) + lower * down


def grain(shape, at, seed=7):
    """The rock's own face: soft clusters a few pixels wide, never single specks."""
    return 0.6 * value_noise(shape, (3.2, 5.5), seed, at) + 0.4 * value_noise(shape, (1.8, 2.4), seed + 1, at)


def inked(tones, ramp='red'):
    """Tones on a ramp of inks, each pixel one whole ink."""
    index = np.clip(np.round(tones), 0, LAST).astype(int)
    out = np.full((*tones.shape, 4), 255.0)
    out[..., :3] = RAMPS[ramp][index]

    return out
