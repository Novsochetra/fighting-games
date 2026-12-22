"""The Cave's far wall, `cave-hall` 0.3: small stones in tilted, folded beds of rock, slate blue and
flat, darkest under the roof, pale over the water, let down here and there in old flowstone. A wide
window is broken through it onto the far gallery (`pd_zone_cave_gallery.py`, seen through it behind the
great chamber's lake), and a side passage goes off into the dark behind the sump."""
import numpy as np

from pd_hill_kit import fewer_colours, hazed, picture_of, rgba, stand
from pd_kit_matter import calmed, noise, paint, ramp, shaded
from pd_zone_cave_beds import near_cells
from pd_zone_cave_back import cooled
from pd_zone_cave_rock import line
from pd_zone_cave_stone import pillar as upright, veil
from pd_zone_cave_window import HEIGHT, PASSAGE, WALL, WIDTH, WINDOW, dark_way, rimmed, standing

OLD = ramp('#2c3049', '#40445c', '#575c70', '#70767f', '#8c918f', '#a9aba0')
STONES = dict(base=0, joint=0.42, joint_tone=-1.0, round=0.9, own=0.42, rough=0.2, broad=0.2, edge=0.45, faint=0.1)
# how light the wall is, by column: under the hole he fell by, in the camp, at the crack, over the
# cell, over the squeeze, and round the window behind the lake
LIGHT = [(0, 3.4), (60, 4.0), (110, 3.4), (160, 2.9), (226, 3.2), (262, 3.4), (300, 2.6), (360, 2.7), (400, 3.1),
         (470, 3.3), (540, 2.7), (640, 2.5)]


def folded(width):
    """How far down each column's beds lie: they dip to the right, fold over the camp and rise again."""
    x = np.arange(width)

    return np.round(line(width, [(0, 0), (110, 26), (190, 34), (270, 12), (380, 22), (480, 58), (640, 74)])
                    + np.sin(x / 23) * 1.6).astype(int)


def beds():
    """Tones of the wall: rows of small stones along the beds, a deeper joint with a lit lip under it
    every few courses."""
    tall = 320
    stones = shaded(near_cells((WIDTH, tall), (12, 6), 311, 0.55, 1.4), STONES)
    rows = np.arange(tall)
    for row in np.cumsum(np.random.default_rng(312).integers(17, 34, 14)):
        wave = np.round(noise((WIDTH, 8), (34, 8), 313 + row)[0] * 2.2).astype(int)
        held = noise((WIDTH, 8), (40, 8), 340 + row)[0] > -0.45
        for down, tone in ((-2, 0.5), (-1, 0.9), (0, -1.5), (1, -1.3), (2, -1.0), (3, -0.8), (4, -0.6), (5, -0.4), (6, -0.2)):
            x = np.flatnonzero(held)
            stones[np.clip(row + wave[x] + down, 0, tall - 1), x] += tone
    dip = folded(WIDTH)
    at = (np.arange(HEIGHT)[:, None] - dip[None] + 90) % len(rows)

    return stones[at, np.arange(WIDTH)[None]]


def lit():
    """How light the wall is: by column, dusk under the roof, the lake's mist at its foot."""
    y = np.arange(HEIGHT)[:, None]
    under = -np.clip((92 - y) / 92, 0, 1) ** 1.1 * 1.7
    mist = np.clip((y - 138) / 46, 0, 1) * 0.9

    return line(WIDTH, LIGHT)[None] + under + mist + noise((WIDTH, HEIGHT), (74, 46), 317) * 0.75


def curtain(width, height, seed):
    """Flowstone let down the wall in folds, on the wall's own cold ramp, its root lost in the rock."""
    pixels = rgba(veil(width, height, seed))
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    solid = pixels[..., 3] > 0
    y = np.arange(height)[:, None]
    root = np.round(3 + noise((max(width, 16), 8), (5, 8), seed + 3)[0][:width] * 3)[None]
    tones = (light - 62) / 32 - np.clip(1 - (y - root) / 14, 0, 1) * 1.6
    pixels[solid, :3] = OLD[np.clip(tones, 0, 4).round().astype(int)[solid]]
    pixels[y < root] = 0

    return picture_of(pixels)


def flowed(pixels):
    """What has run down the wall and what stands before it: curtains (left, top, wide, tall), columns
    (left, foot, how wide it is painted, how tall)."""
    scene = picture_of(pixels)
    for i, (left, top, wide, tall) in enumerate(CURTAINS):
        scene.alpha_composite(curtain(wide, tall, 330 + i), (left, top))
    for left, foot, across, tall, flip in COLUMNS:
        stand(scene, hazed(cooled(upright(across, tall, flip), 0.85), (58, 74, 106), 0.5, 0.36, (0, tall)), left, foot)

    return rgba(scene)


CURTAINS = [(2, 24, 36, 96), (30, 8, 28, 62), (98, 32, 32, 76), (262, 40, 36, 68), (300, 20, 28, 50), (466, 30, 38, 90),
            (560, 26, 30, 72), (614, 20, 26, 62)]
# none left of the window: seen from there one would stand in the camp fire's glow, and shine
COLUMNS = [(508, 192, 360, 164, True)]


def hall():
    tones = calmed(beds() + lit())
    pixels = paint(np.clip(tones, 0, 6.4), WALL).astype(float)
    pixels = flowed(pixels)
    way = rimmed(pixels, tones, PASSAGE, 381, 0.3)
    pixels = dark_way(pixels, way)
    window = rimmed(pixels, tones, WINDOW, 391)
    window &= ~standing(pixels, tones, window)
    pixels[window] = 0

    return fewer_colours(picture_of(pixels), 56)
