# the windows' and landings' glow (glow-halo.png) from the designer's round, soft lamp halo
# (fx/halo-amber.png, round 3 M4) in place of the dithered disc: its old warm colour, at about
# the light it gave before
from pathlib import Path

import numpy as np
from PIL import Image

FOLDER = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
WARM = (255, 168, 84)
STRENGTH = 0.7


def main():
    values = np.asarray(Image.open(FOLDER / 'fx/halo-amber.png').convert('RGBA')).astype(float)
    values[..., :3] = WARM
    values[..., 3] *= STRENGTH

    Image.fromarray(values.round().astype(np.uint8), 'RGBA').save(FOLDER / 'glow-halo.png', optimize=True)
    print('glow-halo from halo-amber')


if __name__ == '__main__':
    main()
