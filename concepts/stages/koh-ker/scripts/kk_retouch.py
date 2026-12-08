"""Retouches on Koh Ker's exported pictures, run after export_game.py: the Lower Tiers' bands told
apart (its back wall's courses toward the teal shade, the far tiers toward the sky), and the near
wall layer broken by two gaps the canopy and sky show through.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'
TEAL = (42, 76, 88)
SKY = (150, 190, 214)
# (from, to) of each gap in tiers-wall.png's own columns, and the course its edges bite by
GAPS = [(300, 372), (880, 952)]
COURSE = 8


def toward(values, colour, share, rows=None):
    out = values.astype(float)
    band = slice(*rows) if rows else slice(None)
    out[band, :, :3] = out[band, :, :3] * (1 - share) + np.array(colour) * share

    return out


def tinted(path, colour, share, rows=None):
    image = Image.open(path).convert('RGBA')
    values = toward(np.asarray(image), colour, share, rows)
    Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA').save(path)


# a gap's edges bite in by the course, so they break off as masonry does
def gapped(path):
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    random = np.random.default_rng(23)
    for start, end in GAPS:
        for top in range(0, values.shape[0], COURSE):
            left = start - int(random.integers(0, 14))
            right = end + int(random.integers(0, 14))
            values[top:top + COURSE, left:right, 3] = 0

    Image.fromarray(values, 'RGBA').save(path)


# the Upper Tiers' mast stands on the raised parapet now: 32 rows of its plain pole come out so its
# tip sits under the HUD's clock, not behind it
def shortened(path, rows=(55, 87)):
    values = np.asarray(Image.open(path).convert('RGBA'))
    Image.fromarray(np.concatenate([values[:rows[0]], values[rows[1]:]]), 'RGBA').save(path)


# a piece animated in frames of different sizes (the moat's ripple rings, the spout's foam) has every
# frame padded to the largest, centred over the same foot, as the game draws frames of one size
def padded(paths):
    images = [Image.open(path).convert('RGBA') for path in paths]
    width = max(image.width for image in images)
    height = max(image.height for image in images)
    for path, image in zip(paths, images):
        out = Image.new('RGBA', (width, height))
        out.alpha_composite(image, ((width - image.width) // 2, height - image.height))
        out.save(path)


def main():
    tinted(GAME / 'kit-kk-tier.png', TEAL, 0.12, rows=(112, 128))
    tinted(GAME / 'tiers-far.png', SKY, 0.2)
    gapped(GAME / 'tiers-wall.png')
    shortened(GAME / 'dress/mast.png')
    padded([GAME / f'dress/mt-ripple-{i}.png' for i in range(3)])
    padded([GAME / f'dress/mt-foam-{i}.png' for i in range(2)])


if __name__ == '__main__':
    sys.exit(main())
