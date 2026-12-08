# the cable ride's cliff (shaft-cliff-tall.png) carries a faint veil of fog over the open air to
# the left of its rock, cut off at the picture's left side: thin it to nothing over the first
# 60 columns, leaving the rock itself whole, so no straight edge stands in the air (safe to re-run)
from pathlib import Path

import numpy as np
from PIL import Image

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
REACH = 60
ROCK = 200


def main():
    path = GAME / 'shaft-cliff-tall.png'
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    alpha = values[..., 3].astype(float)
    ramp = np.minimum(1, np.arange(values.shape[1]) / REACH) * 255
    veil = alpha < ROCK
    values[..., 3] = np.where(veil, np.minimum(alpha, ramp[None, :]), alpha).astype(np.uint8)

    Image.fromarray(values, 'RGBA').save(path)
    print('shaft-cliff-tall veil feathered')


if __name__ == '__main__':
    main()
