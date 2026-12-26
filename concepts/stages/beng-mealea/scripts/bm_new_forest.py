"""The forest behind the Rubble Field, out of ChatGPT's strips: the misty trunks far off, the nearer ones in the
same mist, and the roof of leaves over it all. Each strip is as wide as its own drift needs."""
import numpy as np

from bm_new_front import unblushed
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
# where the far strip begins on its first picture, so that the light of its last one stands behind the way out
FAR_FROM, PLATE = 108, 480
MIDDLE, ROOF = 1376, 1624
# how much of the far mist lies on the nearer trunks, at the top of the screen and at its foot
MIST = (0.42, 0.66)


def closed(values):
    return np.dstack([values, np.full(values.shape[:2], 255)])


def in_mist(part, air):
    # row by row in the far forest's own middle tone
    tone = np.median(air, axis=1)[:, None]
    share = np.linspace(*MIST, len(part))[:, None, None]
    part = part.copy()
    part[..., :3] = part[..., :3] * (1 - share) + tone * share

    return part


def strip(names, width):
    sheets = [unblushed(keyed(name)) for name in names]
    whole = np.concatenate(sheets * (1 + width // sum(sheet.shape[1] for sheet in sheets)), axis=1)

    return whole[:, :width]


def main():
    far = np.concatenate([picture(f'wood-far-{i}') for i in (1, 2, 3)], axis=1)
    saved(closed(far[:, FAR_FROM:]), f'{GAME}/field-far.png')
    saved(closed(far[:, FAR_FROM : FAR_FROM + PLATE]), f'{GAME}/field-air.png')
    saved(in_mist(strip(['wood-mid-1', 'wood-mid-2', 'wood-mid-3'], MIDDLE), far), f'{GAME}/field-giants.png')
    saved(strip(['wood-roof-1', 'wood-roof-2'], ROOF), f'{GAME}/field-roof.png')


if __name__ == '__main__':
    main()
