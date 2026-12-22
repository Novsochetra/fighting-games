"""Two things of the Dig that its lamps are there to show.

dress/dig-lintel    the looted lintel on its two drums (`cv-lintel`, sp_dress.py) and the brick the raiders stood it on, as
                    one thing under one light: the torch's on its left, the day's on its top, its right side cool
dress/dig-core      the facing fallen from the old footing: its small core brick, set in under a shaded lip, a root let
                    down out of it

Run after sp_dress.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_store.py
"""
import os

import numpy as np
from PIL import Image

from sp_layers_east import GRAIN
from sp_zone_dig_draw import ART, SHADE, save
from sp_zone_dig_masonry import Bond, Masonry, outlined
from sp_zone_dig_piers import EARTHEN, PALE
from sp_zone_dig_vines import vine

# the drums' last row in the lintel's picture, and how high the brick under them is
DRUMS, STACK, COURSE = 29, 21, 5
# each stack's left end, its width and its seed, a hand wider than its drum
STACKS = [(7, 20, 6), (31, 21, 12)]
# how light it is across its width, and the ochre its stone turns to from rose
LIGHT, OCHRE = [(0, 1), (0.4, 0.9), (1, 0.62)], np.array([1.12, 0.98, 0.72])
# the core's brick, no redder and no cleaner than the facing round it
CORE = ['#141c22', '#1d1e20', '#2a2321', '#3a2b26', '#4b362c', '#5f4433', '#75533c', '#8c6647']


def across(width, height):
    """Its light from left to right, in six steps that break into each other by the grain."""
    shares, lights = zip(*LIGHT)
    grain = np.tile(GRAIN, (height // 4 + 1, width // 4 + 1))[:height, :width]
    level = np.interp(np.arange(width) / width, shares, lights)

    return (np.floor(level * 16 + grain) / 16)[..., None]


def carving():
    values = np.asarray(Image.open(os.path.join(ART, 'dress/cv-lintel.png')).convert('RGBA')).astype(float)[:DRUMS]
    grey = values[..., :3] @ np.array([0.3, 0.59, 0.11])
    values[..., :3] = (values[..., :3] * 0.5 + grey[..., None] * OCHRE * 0.5) * 0.92
    values[1:, :, :3] *= across(values.shape[1], len(values) - 1)

    return values


def stack(width, seed):
    """Brick piled in a hurry, each course a pixel off the one under it."""
    pile = Masonry(Bond(COURSE, (6, 11), EARTHEN, [(0, 0.86), (0.3, 0.7), (0.7, 0.5), (1, 0.24)], 0.75, 0.1, seed), (STACK, width))
    pile.recess(pile.bricks[-4])
    laid = pile.picture()
    out = np.zeros((STACK, width + 2, 4))
    for top in range(STACK - COURSE, -COURSE, -COURSE):
        shift = int(pile.random.integers(0, 3))
        rows = slice(max(0, top), top + COURSE)
        out[rows, shift:shift + width] = laid[rows]
        out[top + COURSE - 1, :, :3] *= 0.7

    # by the torch, not in the open shade its brick was toned for
    out[..., :3] *= np.array([1.06, 1.0, 0.78])
    out[0:2, :, :3] *= 0.42
    out[2, :, :3] *= 0.7

    return outlined(out)


def lintel():
    top = carving()
    out = np.zeros((DRUMS + STACK, top.shape[1], 4))
    for left, width, seed in STACKS:
        pile = stack(width, seed)
        out[DRUMS:, left:left + pile.shape[1]] = pile
        # the stack is wider than its drum: what is clear of it still catches the light
        clear = np.flatnonzero(top[-1, left:left + 3, 3] == 0)
        out[DRUMS, left + clear, :3] = np.where(pile[0, clear, 3:] > 0, 176, 0) * np.array([1, 0.84, 0.6])

    out[:DRUMS] = top
    out[-1][out[-1, :, 3] > 0, :3] = SHADE

    return out


def rows_from(solid, below):
    """How many rows of it lie over each pixel (or under it, `below`), up to three."""
    out = np.zeros(solid.shape, int)
    for far in range(1, 4):
        moved = np.pad(solid, ((0, far), (0, 0)))[far:] if below else np.pad(solid, ((far, 0), (0, 0)))[:-far]
        out += moved & (out == far - 1)

    return out


def broken_off(patch):
    """Its last bricks went one at a time: some gone, some snapped in half, so no edge of it runs straight."""
    solid = patch.solid.copy()
    for _, top, left, right in patch.bricks:
        rows = slice(max(0, top), top + patch.bond.course)
        if not solid[rows, left:right].any():
            continue

        around = solid[max(0, top - 1):top + patch.bond.course + 1, max(0, left - 1):right + 1]
        draw = patch.random.random()
        if not around.all() and draw < 0.24:
            patch.solid[rows, left:right] = False
        elif not around.all() and draw < 0.6:
            snapped(patch, rows, (left, right))


def snapped(patch, rows, ends):
    """Half of it left, its broken end stepped a pixel or two from row to row."""
    left, right = ends
    middle = (left + right) // 2
    for y in range(rows.start, min(rows.stop, patch.height)):
        at = middle + int(patch.random.integers(-1, 2))
        gone = slice(left, at) if left < patch.width / 2 else slice(at, right)
        patch.solid[y, gone] = False


def core():
    """The fire is under it to the right, so it is lightest there and darkest under the lip at its upper left. What is
    left of the facing throws a little shade on it, and each brick that stands out of it on the wall under it."""
    size = (45, 48)
    patch = Masonry(Bond(6, (8, 13), CORE, [(0, 0.34), (0.5, 0.46), (1, 0.58)], 0.7, 0.05, 23), size)
    patch.step += np.linspace(-0.7, 0.7, size[0])[:, None]
    patch.kept((20, 24), (18, 22))
    broken_off(patch)
    for brick in (patch.bricks[9], patch.bricks[17]):
        patch.recess(brick)

    over = rows_from(patch.solid, False)
    patch.step[patch.solid & (over < 2)] -= 2.4
    patch.step[patch.solid & (over == 2)] -= 1
    values = patch.picture()

    shaded = ~patch.solid
    for far, clear in ((1, 255), (2, 120)):
        below = np.pad(patch.solid, ((far, 0), (0, 0)))[:-far] & shaded & (values[..., 3] == 0)
        values[below] = (*SHADE, clear)

    left = patch.solid & ~np.pad(patch.solid, ((0, 0), (1, 0)))[:, :-1]
    values[left, :3] = SHADE
    vine(values, [(17, 3), (20, 14), (15, 26), (18, 37)], PALE[1:], 2, 3)

    return values


if __name__ == '__main__':
    save(lintel(), 'dress/dig-lintel')
    save(core(), 'dress/dig-core')
