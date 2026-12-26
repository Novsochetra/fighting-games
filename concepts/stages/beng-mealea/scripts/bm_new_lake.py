"""The open moat behind and before the raft, off `lake-a` and its two far pictures: the shore with the drowned
temple and the great tower, the sky over it, the near water's drifting gold, the swell over the hulls, and the water under the
ferry's stage and before the quay (three frames)."""
import numpy as np
from PIL import Image
from scipy import ndimage

from bm_new_far import WATER_FROM, on_from
from bm_new_sheet import keyed, picture, saved
from bm_new_water import RIPPLE, shine, tone

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
SHORE_ROWS = 128
# the great tower comes up while the last fight is on: less of the jungle before it
NEARER = 84
# nothing stands in the water of the finished screen here
CLEAR = (279, 296)
SURFACE, SWELL = 186, 196
WIDE, LAKE_ROWS = 512, 48
GLINTS = slice(199, 216)
# the water before the stage and the quay: (screen, columns, the row its feet end on)
BEFORE = [('stones', (280, 369), 192), ('landing', (97, 384), 191)]
FEET, FRAMES = 197, 3
# how far the open moat's own water runs in over it, row by row
RAGGED = [22, 9, 15, 3, 18, 6, 26, 12, 0, 20]
CALM_FROM, SCREEN, PLATE = 206, 384, 504


def bled(part):
    # what the key tinted on the crowns takes the nearest leaf's tone
    solid = part[..., 3] > 0
    rim = solid & ~ndimage.binary_erosion(solid, iterations=3, border_value=1)
    red, green, blue = (part[..., i] for i in range(3))
    pink = rim & (red > green + 14) & (blue > green * 0.7)
    pink[SHORE_ROWS:] = False
    nearest = ndimage.distance_transform_edt(~solid | pink, return_indices=True)[1]
    part[pink] = part[tuple(axis[pink] for axis in nearest)]

    return part


def shore():
    far = on_from(bled(keyed('lake-far-1')), bled(keyed('lake-far-2'))[:, NEARER:]).astype(int)
    water = far.copy()
    water[:WATER_FROM] = 0

    return far, water


def sky():
    # the causeway's sky from where its sunbeams end, on in its own mirror image
    calm = np.asarray(Image.open(f'{GAME}/moat-sky.png').convert('RGBA'))[:, CALM_FROM:SCREEN]

    return np.concatenate([calm, calm[:, ::-1], calm], axis=1)[:, :PLATE]


def glints():
    # the painted glints of the open water alone, on their own rows, laid one screen after the other
    sheet = np.zeros((LAKE_ROWS, WIDE, 4), int)
    for screen, left in (('lake', 0), ('stones', 190)):
        rows = picture(f'{screen}-a')[GLINTS]
        lit = shine(rows)
        lit[:, 300:] = False
        lit = ndimage.binary_opening(lit, np.ones((1, 3)))
        ys, xs = np.nonzero(lit)
        spot = ys + GLINTS.start - SURFACE, (xs + left) % WIDE
        sheet[(*spot, slice(3))] = rows[ys, xs]
        sheet[(*spot, 3)] = 255

    return sheet


def swell(old):
    # as thin over the hulls as it was, in this water's own tones
    rows = old.shape[0]
    tones = tone(picture('lake-a')[SWELL : SWELL + rows, slice(*CLEAR)])
    old[..., :3] = tones[:, None]

    return old


def before(index):
    # the two run into each other in streaks, as the open moat does into the first
    (left, right) = (picture(f'{screen}-a')[foot : foot + 216 - FEET + 1] for screen, _, foot in BEFORE)
    ((left_from, left_to), (right_from, right_to)) = (columns for _, columns, _ in BEFORE)
    water = np.stack(
        [
            np.concatenate([left[y, left_from : left_to - over], right[y, right_from - over : right_to]])
            for y, over in enumerate(RAGGED * 2)
        ]
    )
    across = np.arange(water.shape[1])
    for y in range(len(water)):
        water[y] = water[y, np.clip(across - RIPPLE[(y + 2 * index) % 7], 0, len(across) - 1)]

    sheet = np.dstack([water, np.full(water.shape[:2], 255)])
    for y in range(len(sheet)):
        sheet[y, : RAGGED[(y + index) % len(RAGGED)], 3] = 0

    return sheet


def main():
    far, water = shore()
    saved(far, f'{GAME}/crossing-shore.png')
    saved(water, f'{GAME}/crossing-mirror.png')
    saved(sky(), f'{GAME}/crossing-sky.png')
    saved(glints(), f'{GAME}/lake.png')
    front = f'{GAME}/lake-front.png'
    saved(swell(np.asarray(Image.open(front).convert('RGBA')).astype(int)), front)
    for index in range(FRAMES):
        saved(before(index), f'{GAME}/fx/crossing-landing-water-{index}.png')


if __name__ == '__main__':
    main()
