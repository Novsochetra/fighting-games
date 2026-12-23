"""The last camp's crates and the cloth over them, two steps darker than the raiders who come over them and as cool
as those are warm: slate-brown boards in a line of dark blue-brown, a cloth of the same grey, and only along what
looks up a little of the lamp. A picture that has been cooled already is left as it is.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_cool.py
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, save
from bm_kit_matter import ramp

BOARDS = ramp('#1d222b', '#2a2e36', '#393b41', '#4a4849', '#5d5751', '#746a5c')
CLOTH = ramp('#1d2630', '#2b3843', '#3b4b56', '#4e5f68', '#667780', '#84949a')
TIED = ramp('#2f2228', '#4d2f33', '#6f4442', '#8f6a5c')
LINE, EDGE = np.array([29, 32, 41]), np.array([178, 138, 82])
WEIGHTS = np.array((0.3, 0.59, 0.11)) / 255
# how light a painted board is at its darkest and at its palest
FROM, TO = 0.14, 0.78


def toned(light, colours):
    steps = np.interp(light, (FROM, TO), (0, len(colours) - 1)).round().astype(int)

    return colours[steps]


def cooled(image):
    pixels = np.asarray(image.convert('RGBA')).astype(float)
    solid = pixels[..., 3] > 128
    red, green, blue = np.moveaxis(pixels[..., :3], -1, 0)
    light = pixels[..., :3] @ WEIGHTS
    out = toned(light, BOARDS)
    grey = (np.abs(red - blue) < 74) & (light > 0.2)
    out = np.where(grey[..., None], toned(light, CLOTH), out)
    out = np.where(((red > green * 1.75) & (red > 90))[..., None], toned(light + 0.2, TIED), out)
    out = np.where((light < 0.17)[..., None], LINE, out)

    # the first row under every top that lies open
    above = np.vstack([np.zeros((1, solid.shape[1]), bool), solid[:-1]])
    first = np.vstack([np.zeros((1, solid.shape[1]), bool), (solid & ~above)[:-1]]) & solid
    out = np.where(first[..., None], EDGE, out)

    return Image.fromarray(np.dstack([np.where(solid[..., None], out, pixels[..., :3]), pixels[..., 3]]).round().astype(np.uint8))


def is_cool(image):
    pixels = np.asarray(image.convert('RGBA'))

    return (pixels[..., :3] == LINE).all(-1).any()


if __name__ == '__main__':
    path = 'dress/hide-crates'
    picture = Image.open(home_of(BACKDROPS / f'{path}.png'))
    if not is_cool(picture):
        print(save(cooled(picture), f'backdrops/beng-mealea/{path}.png', most=120, soft=True))
