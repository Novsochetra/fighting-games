"""The morning sky of the finished screen: its clouds lifted off it, as they go with the wind, and the sky itself
drawn on behind them and behind the trees from what is seen of it on both sides of each."""
import numpy as np
from scipy import ndimage

from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
PLATE, SCREEN = 504, 384
CLOUDS_TO = 56
# lower than this the sky is seen only left of the naga, down to the jungle
SEEN_TO, GLOW_TO, GLOW_ROWS = 80, 16, 92
BEAMS_FROM = 40
STEP = 5
CLOUD_WARM = 30


def cloud_mask(sky, trees):
    # a cloud is much redder than it is blue; so are leaves, and the beams low on the left
    top = sky[:CLOUDS_TO]
    warm = top[..., 0] - top[..., 2]
    lump = ndimage.binary_opening((warm > CLOUD_WARM) & ~trees, np.ones((2, 5)))
    lump[BEAMS_FROM:, :GLOW_TO + 12] = False
    marks, count = ndimage.label(lump)
    sizes = ndimage.sum(lump, marks, range(1, count + 1))

    return np.isin(marks, 1 + np.flatnonzero(sizes > 30))


def filled(sky, seen):
    # each row's gaps run evenly from the sky on one side to the sky on the other
    full = np.zeros((216, SCREEN, 3))
    columns = np.arange(SCREEN)
    for y in range(216):
        at = np.flatnonzero(seen[y])
        if len(at) < 6:
            full[y] = full[y - 1]
            continue

        for i in range(3):
            smooth = ndimage.median_filter(sky[y, at, i].astype(float), 5)
            full[y, :, i] = np.interp(columns, at, smooth)

    return full


def banded(sky, seen):
    # what is made up lies in flat bands, as the painted sky does
    soft = ndimage.gaussian_filter(sky, (3, 14, 0))
    flat = np.round(soft / STEP) * STEP

    return np.where(seen[..., None], sky, flat)


def main():
    sky = picture('causeway-c')
    trees = ndimage.binary_dilation(keyed('far-1')[..., 3] > 0, iterations=2)
    seen = np.zeros((216, SCREEN), bool)
    seen[:GLOW_ROWS, :GLOW_TO] = True
    seen[:SEEN_TO] |= ~trees[:SEEN_TO]
    clouds = np.zeros((216, SCREEN), bool)
    clouds[:CLOUDS_TO] = cloud_mask(sky, trees[:CLOUDS_TO])
    seen &= ~ndimage.binary_dilation(clouds, np.ones((3, 5)), iterations=3)

    plate = banded(filled(sky, seen), seen)
    plate = np.concatenate([plate, plate[:, ::-1][:, : PLATE - SCREEN]], axis=1)
    saved(np.dstack([plate, np.full(plate.shape[:2], 255)]), f'{GAME}/moat-sky.png')
    # the last cloud runs off the picture: it goes on in its own mirror image, and so does the first one
    drifting = np.where(clouds[..., None], np.dstack([sky, np.full(sky.shape[:2], 255)]), 0)
    saved(np.concatenate([drifting, drifting[:, ::-1]], axis=1), f'{GAME}/moat-clouds.png')


main()
