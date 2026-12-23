"""The buried hall he falls through: its painted wall, the great lotus the evening finds on it, the
colonnade that leads away to the right and what has lain on its floor since nobody came."""
import numpy as np
from PIL import Image

from bm_art import pieces, snapped
from bm_kit_matter import noise, ramp
from bm_scene_fall_light import FLOOR, HALL, LEFT, LEAN, RIDGE, TALL, WIDE, box, grid
from bm_scene_roofs_courses import COLD
from bm_scene_roofs_tones import CHATGPT, lightness, toned
from bm_scene_roofs_under import window

# columns of the painted wall that stand at the hall's left end and right of the lotus
WALLS = ((-290, 34, 204), (34, 106, 100), (106, 350, 75))
FOOT = 172
GILT = ramp('#4a4130', '#735b32', '#a07a38', '#cb9c44', '#eabf57', '#fbdc80', '#fff0b4', '#fffbe2')
PALE = ramp('#17324c', '#1f4160', '#2f5f80', '#4a86a3', '#74aebf', '#a3d0d2', '#cbe8e2', '#eefaf0')
DULL = ramp('#17324c', '#234560', '#365a72', '#517080', '#758a86', '#a09d80', '#c9b983', '#e8d79c')


def wall():
    """How light the painted wall is, 0 to 1, even from end to end."""
    light = lightness(np.asarray(snapped('pass-back', keyed=False).convert('RGB')).astype(float))
    even = np.convolve(np.pad(light.mean(0), 60, mode='edge'), np.ones(121) / 121, 'valid')
    light = np.clip((light * (even.mean() / even)[None] - 28) / 190, 0, 1)
    tall = FLOOR - HALL + 2
    out = np.zeros((tall, WIDE))
    for left, right, first in WALLS:
        out[:, left - LEFT:right - LEFT] = light[FOOT - tall + 2:FOOT + 2, first:first + right - left]

    return out


def tones():
    """The wall in its own dark: lighter where the rays pass, where the floor has gone, and far off to the
    right, where there is another way in."""
    x, y = grid()
    near = np.clip(1 - np.abs(x - (y - RIDGE) * LEAN) / 150, 0, 1)
    below = np.clip(1 - np.hypot((x - 6) / 130, (y - FLOOR) / 70), 0, 1)
    onward = np.clip(1 - np.hypot((x - 250) / 130, (y - 350) / 80), 0, 1)
    out = np.full((TALL, WIDE), 1.0)
    rows = box(LEFT, HALL, LEFT + WIDE, FLOOR + 2)[0]
    share = wall() * 2.7 + 0.35 + (near * 1.5 + below * 1.6 + onward * 1.2)[rows]
    under = np.clip((y[rows] - HALL) / 26, 0, 1)
    out[rows] = share - 1.1 * (1 - under) + noise((WIDE, len(share)), (30, 16), 5) * 0.4

    return out


def lit_window(rgb, spot, size, tones):
    """The window of the hall that has the day behind its turned balusters."""
    left, top = spot
    wide, tall = size
    pane = np.asarray(window(wide, tall, 5).convert('RGB')).astype(float) @ [0.3, 0.59, 0.11]
    steps = np.interp(pane, (30, 60, 100, 170, 215), (1, 1.6, 3.4, 5, 6)).round().astype(int)
    rgb[box(left, top, left + wide, top + tall)] = tones[steps]


def colonnade():
    """The set piece's row of pillars in the hall's own dark, a thread of light down each left side."""
    row = pieces(snapped(CHATGPT / 'cloister.png'))[0][1]
    pixels = np.asarray(row).copy()
    rgb = pixels[..., :3].astype(int)
    roots = (rgb[..., 0] > rgb[..., 2] + 30) & (rgb[..., 1] < 150)
    out = np.asarray(toned(row, COLD[[0, 1, 2, 2, 3, 3, 4, 4]], 20, 215, gamma=1.1)).copy()
    solid = out[..., 3] > 0
    out[roots & solid, :3] = np.asarray(toned(row, ramp('#2f5068', '#547082', '#83979a'), 40, 130))[roots & solid, :3]
    beside = np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    rows = np.arange(row.height)[:, None]
    out[solid & ~beside & (rows > 16), :3] = COLD[5]

    return Image.fromarray(out)


def standing(rgb, picture, middle, foot, light=None, tones=COLD, most=6):
    """A thing of the hall with its last row on `foot`: in the hall's own dark, or where a ray lies on it
    in the ray's gold."""
    top = foot + 1 - picture.height
    left = middle - picture.width // 2
    pixels = np.asarray(toned(picture, tones[:most], 20, 215))
    area = rgb[box(left, top, left + picture.width, foot + 1)]
    there = pixels[:, :area.shape[1], 3] > 0
    area[there] = pixels[:, :area.shape[1], :3][there]
    if light is not None:
        ray = light[box(left, top, left + picture.width, foot + 1)]
        gilt = np.asarray(toned(picture, GILT[:7], 20, 215))[..., :3]
        area[there & (ray > 0)] = gilt[there & (ray > 0)]
