"""What lies behind the causeway, out of ChatGPT's pictures: the drowned temple with its two giant trees and the
jungle that goes on from it, and the moat's water at their foot. The first length lies on the very pixels of
the finished screen, so wherever nothing stands before it there it takes that screen's own colours."""
import numpy as np
from scipy import ndimage

from bm_new_join import seam
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
WATER_FROM = 152
# the part of the finished screen that nothing stands before: right of the naga, over the lookout
CLEAR_FROM, CLEAR_TO = 84, 122
# open water on the finished screen, between the lonely column and the next stones
OPEN = (355, 363)
SOFT = 12
LAP, BLEND = 40, 90
# over this row the last crown of the temple's trees is whole, and under it the mist parts anywhere
CROWNS = 104


def toned(part, sample, wanted):
    # what makes the sample's tones the wanted ones, for the whole part
    part = part.astype(float)
    for i in range(3):
        slope, rise = np.polyfit(sample[:, i], wanted[:, i], 1)
        part[..., i] = np.clip(part[..., i] * slope + rise, 0, 255)

    return part


def first():
    near, screen = keyed('far-1'), picture('causeway-c')
    solid = near[..., 3] > 0
    clear = np.zeros(solid.shape, bool)
    clear[:CLEAR_TO, CLEAR_FROM:] = True
    inside = ndimage.binary_erosion(solid, iterations=2) & clear
    tones = toned(near, near[inside][:, :3], screen[inside])

    share = np.clip(ndimage.distance_transform_edt(np.pad(clear, ((1, 0), (0, 1)), mode='edge'))[1:, :-1] / SOFT, 0, 1)
    tones[..., :3] = tones[..., :3] * (1 - share[..., None]) + screen * share[..., None]

    return tones, lambda part: toned(part, near[inside][:, :3], screen[inside])


def leafed(part):
    # the key bled deep into the second length's crowns: what is redder and bluer than a leaf takes the nearest
    # leaf's own tone
    solid = part[..., 3] > 0
    red, green, blue = (part[..., i] for i in range(3))
    pink = solid & (np.minimum(red, blue) > green - 4) & (red > green)
    pink[CROWNS + 26 :] = False
    nearest = ndimage.distance_transform_edt(~solid | pink, return_indices=True)[1]
    clean = part.copy()
    clean[pink] = part[tuple(axis[pink] for axis in nearest)]

    return clean


def rows_of(part):
    # the middle tone of each row, over what is painted there
    masked = np.ma.masked_array(part[..., :3], np.repeat(part[..., 3:] == 0, 3, axis=2))

    return np.ma.median(masked, axis=1).filled(0)


def on_from(left, right):
    # the second length begins in the first one's tones, row by row, and is parted from it along the line where
    # they agree best
    step = ndimage.uniform_filter1d(rows_of(left[:, -LAP:]) - rows_of(right[:, :LAP]), 7, axis=0)
    share = np.clip(1 - np.arange(right.shape[1]) / BLEND, 0, 1)[None, :, None]
    right = right.copy()
    right[..., :3] = np.clip(right[..., :3] + step[:, None] * share, 0, 255)

    line = [LAP] * CROWNS + seam(np.abs(left[CROWNS:, -LAP:] - right[CROWNS:, :LAP]).sum(axis=2))
    start = left.shape[1] - LAP
    far = np.zeros((216, start + right.shape[1], 4))
    for y, cut in enumerate(line):
        far[y, : start + cut] = left[y, : start + cut]
        far[y, start + cut :] = right[y, cut:]

    return far


def in_open_water(far):
    # its water gets the tones the finished screen has there, row by row
    wanted = ndimage.uniform_filter1d(np.median(picture('causeway-c')[:, slice(*OPEN)], axis=1), 9, axis=0)
    share = np.clip((np.arange(216) - WATER_FROM) / 16, 0, 1)[:, None]
    far[..., :3] = np.clip(far[..., :3] + ((wanted - rows_of(far)) * share)[:, None], 0, 255)

    return far.astype(int)


def main():
    near, tones = first()
    far = in_open_water(on_from(near, tones(leafed(keyed('far-2')))))
    water = far.copy()
    water[:WATER_FROM] = 0
    saved(far, f'{GAME}/moat-shore.png')
    saved(water, f'{GAME}/moat-mirror.png')


if __name__ == '__main__':
    main()
