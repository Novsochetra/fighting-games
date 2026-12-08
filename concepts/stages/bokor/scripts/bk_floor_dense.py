# the cable ride's cloud floor (ride-fog-floor.png, bk_r2_fog.py) is 0.9 opaque all the way
# down, so the station's base and the cliff's foot still ghost through it as straight-sided
# shapes; below its shoulder it thickens to 0.97 between rows 40 and 60, so what sinks into it
# is gone (round 3; run once, on the picture as the designer cut it)
from pathlib import Path

import numpy as np
from PIL import Image

PATH = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/bokor/ride-fog-floor.png'
FROM, TO = 40, 60
DENSE = 0.97 * 255


def main():
    values = np.asarray(Image.open(PATH).convert('RGBA')).astype(float)
    rows = np.arange(values.shape[0])
    share = np.clip((rows - FROM) / (TO - FROM), 0, 1)[:, None]
    alpha = values[..., 3]
    values[..., 3] = np.where(rows[:, None] >= FROM, alpha + (DENSE - alpha).clip(0) * share, alpha)

    Image.fromarray(values.round().astype(np.uint8), 'RGBA').save(PATH, optimize=True)
    print('ride-fog-floor thickened below row', FROM)


if __name__ == '__main__':
    main()
