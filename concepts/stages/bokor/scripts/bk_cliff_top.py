# the cable ride's cliff (shaft-cliff-tall.png) leaves the screen's foot inside the white-out with
# its top showing as a flat dark strip: its top rows fade in from nothing in soft alpha, so it goes
# into the cloud with no edge (round 3; run once, after bk_cliff_undither.py)
from pathlib import Path

import numpy as np
from PIL import Image

PATH = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/bokor/shaft-cliff-tall.png'
ROWS = 40


def main():
    values = np.asarray(Image.open(PATH).convert('RGBA')).astype(float)
    ramp = np.clip(np.arange(values.shape[0]) / ROWS, 0, 1) ** 1.5
    values[..., 3] *= ramp[:, None]

    Image.fromarray(values.round().astype(np.uint8), 'RGBA').save(PATH, optimize=True)
    print('shaft-cliff-tall top faded over', ROWS, 'rows')


if __name__ == '__main__':
    main()
