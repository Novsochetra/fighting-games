"""The two road props of the Naga Stair: the raiders' palisade on the old bridge, whole, struck and
down, and the laterite block that rolls down the last landing."""
import numpy as np

from pb_art import GAME
from pb_fit import onto, palette_of
from pb_zone_stair_tools import LATERITE, blank, cells, cut, lay, picture_of, pixels_of

SHEETS = GAME / 'sprites/lake'
LOG = 9.5
FENCE = (72, 52)
# the rows of a log's body that are left out, so the palisade stands to a raider's brow
SHORTER = (36, 58)
ROUND = 45


def logs():
    pixels = pixels_of(cut('camp-things', (237, 33, 306, 107)))
    kept = [y for y in range(pixels.shape[0]) if not SHORTER[0] <= y < SHORTER[1]]

    return pixels[kept]


def standing(pixels, drops):
    """Each log let down by its own drop, whatever then lies under the ground cut away."""
    height, width = pixels.shape[:2]
    frame = np.zeros((FENCE[1], FENCE[0], 4), np.uint8)
    for i, drop in enumerate(drops):
        left, right = round(i * LOG), min(width, round((i + 1) * LOG))
        top = FENCE[1] - height + drop
        frame[top:, 3 + left:3 + right] = pixels[:FENCE[1] - top, left:right]

    return frame


def broken_off(frame, tops, seed=4):
    """The logs snapped at their own heights, the split wood lit."""
    chance = np.random.default_rng(seed)
    for i, top in enumerate(tops):
        if top is None:
            continue

        left, right = 3 + round(i * LOG), 3 + round((i + 1) * LOG)
        for x in range(left, min(right, frame.shape[1])):
            row = FENCE[1] - top + chance.integers(0, 4)
            solid = frame[row:row + 2, x, 3] > 0
            frame[:row, x] = 0
            frame[row:row + 2, x][solid] = (236, 200, 140, 255)

    return frame


def fallen_log(pixels):
    """One log lying down: its columns become rows, its point to the left."""
    log = pixels[:, 10:19]

    return picture_of(np.rot90(log, 1)[::-1])


def barricade():
    pixels = logs()
    whole = picture_of(standing(pixels, (3, 1, 0, 2, 0, 1, 3)))
    struck = broken_off(standing(pixels, (3, 1, 0, 2, 0, 1, 3)), (None, 30, None, None, 24, None, None))
    stumps = picture_of(broken_off(standing(pixels, (3, 1, 0, 2, 0, 1, 3)), (9, 15, 7, 12, 6, 14, 8), 9))
    log = fallen_log(pixels)
    lay(stumps, log, 2, FENCE[1] - 9)
    lay(stumps, log, 20, FENCE[1] - 17)

    return [whole, picture_of(struck), stumps]


def rolled(turn, seed=12):
    """Pitted laterite: its pits come round with it four times over, its light stays where it is."""
    axis = np.arange(ROUND) - (ROUND - 1) / 2
    across, down = np.meshgrid(axis, axis)
    radius = (ROUND - 1) / 2
    angle = (np.arctan2(down, across) - turn) % (np.pi / 2)
    far = np.hypot(across, down)
    own_x, own_y = far * np.cos(angle), far * np.sin(angle)
    grain = cells((40, 40), 3, seed)[own_y.astype(int), own_x.astype(int)]
    swell = cells((40, 40), 8, seed + 1)[own_y.astype(int), own_x.astype(int)]
    edge = radius - (cells((1, 40), 6, seed + 2)[0][(angle * 24).astype(int)] > 0.62) * 1.6
    light = 0.62 - (across * 0.55 + down * 0.8) / radius * 0.46 - (far / radius) ** 4 * 0.2
    tone = light + (swell - 0.5) * 0.3 + np.where(grain < 0.26, -0.34, 0) + np.where(grain > 0.8, 0.1, 0)
    steps = np.array(LATERITE, np.uint8)[np.clip((tone * 7).astype(int), 0, 6)]
    rim = far > edge - 1.3
    steps[rim] = (steps[rim] * 0.5).astype(np.uint8)
    solid = np.where(far <= edge, 255, 0).astype(np.uint8)

    return picture_of(np.dstack([steps, solid]))


def sheet(name, frames, colours):
    palette = palette_of(frames, colours)
    width, height = frames[0].size
    strip = blank(width * len(frames), height)
    for i, frame in enumerate(frames):
        lay(strip, onto(frame, palette), i * width, 0)

    strip.save(SHEETS / f'{name}.png', optimize=True)
    print(name, strip.size)


if __name__ == '__main__':
    sheet('pb-barricade', barricade(), 14)
    sheet('pb-boulder', [rolled(i * np.pi / 8) for i in range(4)], 10)
