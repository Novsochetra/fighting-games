"""The far view of the Fallen Sanctuary (`heap-view.png`), ChatGPT's `court-b-view`: the sky with its moon, the broken
tower and the mist. It drifts a little as the hoist comes up, so its two ends go on, turned round."""
import numpy as np
from scipy import ndimage

from bm_new_court import GAME
from bm_new_sheet import picture, saved

BESIDE = 24
# the rows with nothing but sky in them, and how much darker than it a speck beside a star is
SKY, SPECK, TOWER = 60, 12, (slice(33, None), slice(165, 225))


def without_specks(view):
    sky = view[:SKY]
    calm = np.stack([ndimage.median_filter(sky[..., i], 7) for i in range(3)], axis=2)
    dark = calm.sum(axis=2) - sky.sum(axis=2) > SPECK
    dark[TOWER] = False
    sky[dark] = calm[dark]

    return view


def main():
    view = without_specks(picture('court-b-view'))
    whole = np.concatenate([view[:, :BESIDE][:, ::-1], view, view[:, -BESIDE:][:, ::-1]], axis=1)
    saved(np.dstack([whole, np.full(whole.shape[:2], 255)]), f'{GAME}/heap-view.png')


if __name__ == '__main__':
    main()
