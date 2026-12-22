"""What lies on the court's still water: the whole sky turned over and torn into strokes, lotus, and
the raiders' things the Yeak threw off the causeway."""
import random

import numpy as np
from PIL import Image

from pd_art import BACKDROPS, GAME
from pd_hill_kit import canvas, picture_of, rgba
from pd_zone_court_arch_view import shine
from pd_zone_court_mirror import far_glints, near_strokes, pewter, still_water
from pd_zone_court_shade import bowl_pool, candle_glow, lamp_pool

FRAMES = 4
WIDTH = 400
# columns the pictures reach past the screen's left edge
PAST = 8
SILT = np.array((96, 74, 46))
# how many rows of the sky more each row of the nearest water shows, so the cloud over the gold lies there
STEEPER = 3
# the screen's row and the court's offset the tower's picture begins on
TOWER_TOP, TOWER_LEFT = 22, 268


def deepened(layer, share):
    """What stands dark against the light lies darker still in the water, so its column is seen."""
    pixels = rgba(layer)
    pixels[..., :3] *= share

    return picture_of(pixels)


def over_the_line(rows):
    """What stands over the water, as the game lays it: the sky, the far shore, the near one, the
    pedestals and the tower."""
    out = canvas(WIDTH, rows)
    sky = Image.open(BACKDROPS / 'court-sky.png').convert('RGBA')
    out.alpha_composite(sky, (0, 0), (12 - PAST, 0, 12 - PAST + WIDTH, rows))
    for name, first, deep in (('court-far', 20, 1), ('court-cloud-tops', 40, 1), ('court-rim', 160, 1), ('court-near', 160, 0.9),
                              ('court-near-trees', 160, 0.9), ('court-guards', 160, 0.62)):
        layer = deepened(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'), deep)
        out.alpha_composite(layer, (0, 0), (first - PAST, 0, first - PAST + WIDTH, rows))

    # the shear legs and the landing, where the court's dress lays them
    for name, left, top in (('court-shears-0', -4, 48), ('court-landing', 52, 144)):
        piece = deepened(Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA'), 0.7)
        out.alpha_composite(piece, (PAST + left, top), (0, 0, piece.width, max(0, min(piece.height, rows - top))))

    tower = Image.open(GAME / 'sprites/props/doors/phnom-da.png').convert('RGBA')
    tower = tower.resize((tower.width // 2, tower.height // 2), Image.NEAREST)
    out.alpha_composite(tower, (PAST + TOWER_LEFT, TOWER_TOP), (0, 0, tower.width, rows - TOWER_TOP))

    return rgba(out)[..., :3]


def torn(source, shape, rng, frame, spec):
    """`source` turned over and squashed, in lying strokes: each row its own runs, fewer of them the
    fainter `share(row)` says, that slip a pixel or two from frame to frame."""
    height, width = shape
    out = np.zeros((height, width, 4))
    for row in range(height):
        beyond = max(0, row - spec.get('steep', height)) * STEEPER
        from_row = max(0, round(source.shape[0] - 1 - spec['skip'] - row * spec['squash'] - beyond))
        x = -rng.randint(0, 10)
        slip = round(1.4 * np.sin((frame / FRAMES + row * 0.13) * 2 * np.pi))
        while x < width:
            run = rng.randint(4, 9 + row // 3)
            left, right = max(x, 0), min(x + run, width)
            shown = rng.random() < spec['share'](row, x)
            if shown and right > left:
                columns = np.clip(np.arange(left, right) + slip, 0, width - 1)
                tone = pewter(np.median(source[from_row, columns], axis=0))
                out[row, left:right, :3] = tone * (1 - spec['silt']) + SILT * spec['silt']
                out[row, left:right, 3] = 255 * spec['alpha']
            x += run

    return picture_of(out)


# the cloud's shade on the far water behind the fight floor, where the raiders' straw would else be lost
# in the gold: its columns, how wide its ends fade, its colour and how much of it there is
SHADED, FADES, OCHRE, SHADE = (PAST + 140, PAST + 268), 24, np.array((140, 124, 96)), 0.42


def in_cloud_shade(far):
    """Strongest at the floor's edge, which is the first row here as the picture is turned over."""
    rows, width = far.shape[:2]
    columns = np.arange(width)
    across = np.clip(np.minimum(columns - SHADED[0], SHADED[1] - columns) / FADES + 1, 0, 1)
    share = SHADE * across[None] * np.linspace(1, 0.3, rows)[:, None]

    return far + (OCHRE - far) * share[..., None]


def mirrors():
    """`high` for the water over the causeway, which shows everything that stands there; `low` for the
    water at the causeway's foot, which shows the sky from under the causeway's own reflection."""
    source = over_the_line(149)
    # the far water, gold right up to where the flood's own line begins
    far = in_cloud_shade(source[138:149])
    found = {}
    for frame in range(FRAMES):
        low = dict(skip=40, squash=1.4, steep=6, silt=0.16, alpha=0.75,
                   share=lambda row, x: (0.75 if x < 60 else np.clip((row - 9) / 12, 0, 0.78)))
        rim = dict(skip=0, squash=1, silt=0.04, alpha=1, share=lambda row, x: 0.94 - row * 0.02)
        found[f'court-mirror-far-{frame}'] = torn(far, (11, WIDTH), random.Random(33), frame, rim)
        found[f'court-mirror-high-{frame}'] = still_water(source, 66, frame, 31)
        found[f'court-mirror-near-{frame}'] = near_strokes(WIDTH, 28, frame)
        found[f'court-mirror-low-{frame}'] = torn(source, (34, WIDTH), random.Random(32), frame, low)

    shines = {f'court-arch-shine-{frame}': Image.fromarray(row) for frame, row in enumerate(shine())}

    return {**found, **far_glints(), **shines, 'court-niche-pool': lamp_pool(),
            'court-bowl-pool': bowl_pool(), 'court-candle-glow': candle_glow()}
