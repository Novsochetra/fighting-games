"""What floats in the Cave: the lit canoe on the lake."""
import numpy as np

from pd_hill_kit import canvas, dithered, picture_of, rgba, stand
from pd_hill_pieces import piece
from pd_kit_matter import ramp

FLAME = ('#8a3a1c', '#e07a2c', '#ffc45c', '#fff2c0')
FLICKERS = [('..1..', '.121.', '.232.', '12332', '.233.'), ('...1.', '.12..', '.231.', '12331', '.333.'),
            ('.1...', '..21.', '.232.', '23321', '.332.'), ('..1..', '..21.', '.123.', '13332', '.333.')]


def boat(frame):
    """A dugout with a clay lamp on a bent pole at its bow, its side warm in the light."""
    hull = piece('canoe', 300)
    hull = hull.crop((0, 9, hull.width, 23))
    scene = canvas(hull.width + 6, 44)
    stand(scene, hull, 0, 44)
    pixels = rgba(scene)
    post = 13
    pole = ramp('#3a2a20', '#6b4e34', '#94703f')
    for y in range(12, 33):
        pixels[y, post, :] = (*pole[1], 255)
        pixels[y, post + 1, :] = (*pole[0], 255)
    for x in range(post, post + 10):
        pixels[12 - (x - post > 3), x, :] = (*pole[2 if x < post + 6 else 1], 255)
    lamp = post + 8
    pixels[12:15, lamp, :] = (*pole[0], 255)
    for y, half in ((15, 1), (16, 2), (21, 2), (22, 1)):
        pixels[y, lamp - half:lamp + half + 1, :] = (*pole[1], 255)
    for y, row in enumerate(FLICKERS[frame]):
        for x, mark in enumerate(row):
            if mark != '.':
                pixels[16 + y, lamp - 2 + x, :] = (*ramp(*FLAME)[int(mark)], 255)

    # the lamp's pool on the gunwale and down the hull's side nearest it
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    near = np.clip(1 - np.hypot(x - lamp, (y - 19) * 1.3) / 34, 0, 1) * (pixels[..., 3] > 0) * (y > 23)
    warm = np.floor(near * 6 + dithered(near.shape, 0.5) * 0.5) / 6
    pixels[..., :3] += (np.array([255, 172, 86]) - pixels[..., :3]) * np.clip(warm * 0.85, 0, 0.8)[..., None]

    return picture_of(pixels)
