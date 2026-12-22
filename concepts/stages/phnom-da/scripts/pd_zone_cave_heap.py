"""What came down with him: the yard's broken plank cover on a cone of rubble, sharp in the light he
fell by. Every plank is laid by itself, its ends torn, over stones of the hill and of the Cut."""
import numpy as np

from pd_fx_tools import glow
from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import cells, noise, paint, ramp, shaded
from pd_zone_cave_day import COLD
from pd_zone_cave_rock import STONES, line

SIZE = (112, 40)
WOOD = ramp('#2a211b', '#4a3a2c', '#705a41', '#957b58', '#b89c70', '#d6bd8e')
LATERITE = ramp('#2c1613', '#4d241a', '#743523', '#99492d', '#b8623c', '#cf8156')
CONE = [(0, 41), (4, 38), (14, 34), (26, 27), (38, 20), (47, 16), (58, 17), (68, 23), (82, 30), (96, 35), (108, 38), (111, 41)]
# where a plank's middle lies, how it leans (degrees, clockwise), how long and how thick it is
PLANKS = [((30, 24), -24, 46, 4), ((78, 27), 19, 44, 4), ((58, 12), -52, 30, 4), ((49, 27), 7, 50, 5), ((88, 33), -9, 34, 4),
          ((20, 34), 14, 32, 4), ((68, 17), 63, 27, 4)]


def cone():
    """Stones of both hills, small ones run out to the sides."""
    width, height = SIZE
    top = np.round(line(width, CONE) + noise((width, 8), (4, 8), 211)[0] * 2).astype(int)
    y, x = np.mgrid[0:height, 0:width]
    solid = y >= top[None]
    field = cells(SIZE, (9, 6), 212, sizes=0.6, warp=1.2)
    tones = shaded(field, STONES) + 0.7 - np.clip((x - 58) / 60, -0.3, 1) * 1.4 + 1.2 * (y == top[None])
    pixels = paint(np.where(solid, np.clip(tones, 0, 6), np.nan), ROCK).astype(float)
    red = (np.random.default_rng(213).random(field['count']) < 0.36)[field['stone']] & solid
    pixels[red] = paint(np.where(red, np.clip(tones - 0.4, 0, 5), np.nan), LATERITE)[red]

    return pixels


def plank(pixels, spec, seed):
    """One board seen on its flat: a lit upper edge, grain along it, torn at both ends, and the shade it
    throws on what it lies on."""
    (middle_x, middle_y), lean, long, thick = spec
    random = np.random.default_rng(seed)
    turn = np.radians(lean)
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    along = (x - middle_x) * np.cos(turn) + (y - middle_y) * np.sin(turn)
    over = -(x - middle_x) * np.sin(turn) + (y - middle_y) * np.cos(turn)
    lane = np.clip(np.floor(over + thick / 2), 0, thick - 1).astype(int)
    torn = random.uniform(0, 5, (2, thick))
    on = (np.abs(over) <= thick / 2) & (along > -long / 2 + torn[0][lane]) & (along < long / 2 - torn[1][lane])
    shade = np.roll(on, 2, 0) & ~on & (pixels[..., 3] > 0)
    pixels[shade, :3] *= 0.52
    grain = noise((SIZE[0], 16), (9, 2), seed)[lane, np.clip(along + long / 2, 0, SIZE[0] - 1).astype(int)]
    tones = 3.3 + grain * 0.8 - lane * 0.5 + 1.2 * (lane == 0) - 1.2 * (lane == thick - 1)
    pixels[on] = np.dstack([WOOD[np.clip(tones, 0, 5).round().astype(int)], np.full(on.shape, 255)])[on]
    nail = on & (np.abs(np.abs(along) - long * 0.34) < 0.6) & (lane == 1)
    pixels[nail, :3] = WOOD[0]

    return pixels


def heap():
    pixels = cone()
    for i, spec in enumerate(PLANKS):
        pixels = plank(pixels, spec, 221 + i)

    return picture_of(pixels)


# the shaft that lands on the heap: the heap's middle in the shaft's own columns, by the heap's rows, and half its reach
LANDS = [(0, 50), (40, 60)]
REACH = 38


def lit():
    """The day where it lands: not a haze over the planks but each of them brighter by its own tone, most along
    the edges that look up at the hole, gone at the heap's two ends."""
    pixels = np.asarray(heap()).astype(float)
    height, width = pixels.shape[:2]
    y, x = np.mgrid[0:height, 0:width]
    solid = pixels[..., 3] == 255
    over = np.vstack([np.ones((1, width), bool), ~solid[:-1]])
    away = np.abs(x - np.interp(y, *zip(*LANDS))) / REACH
    share = np.clip(1.25 - away, 0, 1) ** 0.8 * solid
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) / 255
    share *= np.clip(light * 1.35, 0, 1) + 0.3 * (over & solid)
    # wet brick under a cold light goes grey, never pink
    share *= np.where(pixels[..., 0] > pixels[..., 2] * 1.7, 0.45, 1)

    return glow(np.clip(share, 0, 1), COLD, 0.72)
