"""The cold heart of the Gallery Roofs: the gallery under the fallen bays, its back wall broken open to
the evening, door behind door into the dark, and the drowned crypt where its floor has gone. World columns
12 to 42 of the zone, so a pixel's x is counted from column 12."""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_kit_matter import noise
from bm_scene_roofs_courses import COLD, EVENINGS, broken_courses
from bm_scene_roofs_lamplight import by_lamp
from bm_scene_roofs_crypt import LEFT as CRYPT_LEFT, TOP as CRYPT_TOP, crypt
from bm_scene_roofs_rooms import shrine, way_on
from bm_scene_roofs_tones import lightness

WIDE, TALL = 480, 216
FLOOR = 184

# where the painting's wall starts, so its door stands under the second roof and its roots under the fig
FROM = 6
FOOT = 172

# where the flame of the lamp on its shelf stands, and how far it lights the wall
LAMP = (395, 163, 46)
SHELF_WALL, BRICKS = (352, 138, 418, 176), (slice(159, 178), slice(286, 352))
# [left, top, right, foot] of the doorway under the second roof and of the shrine beside the fig
DOORWAY, SHRINE = (102, 116, 162, 176), (267, 135, 313, 177)

# the broken top of the wall, [x, row]: what the roofs and the fallen trunk hide goes up behind them
TOP = [
    (0, 152), (8, 152), (8, 144), (42, 144), (42, 122), (318, 122), (318, 138), (418, 138),
    (418, 151), (434, 151), (434, 160), (450, 160), (450, 168), (466, 168), (466, 176), (480, 176),
]


def wall_top():
    x = np.arange(WIDE)
    tops = np.zeros(WIDE)
    for (left, row), (right, _) in zip(TOP, TOP[1:]):
        tops[left:right] = row

    return tops


def painted_wall():
    """The painting's light alone, even from end to end, its foot on the gallery's floor."""
    pixels = np.asarray(snapped('pass-back', keyed=False).convert('RGB')).astype(float)
    light = lightness(pixels)
    even = np.convolve(np.pad(light.mean(0), 60, mode='edge'), np.ones(121) / 121, 'valid')
    light = light * (even.mean() / even)[None]
    long = np.concatenate([light, light[:, :160]], axis=1)[:, FROM:FROM + WIDE]
    out = np.zeros((TALL, WIDE))
    out[FLOOR - FOOT:FLOOR - FOOT + 186] = long[:186]

    return out


def shade(x, y):
    """How the day comes in: whole through the fallen bays, and in the shade under each roof."""
    into = lambda left, right, soft: np.clip(np.minimum(x - left, right - x) / soft, 0, 1)
    bays = np.maximum(into(-60, 112, 46), into(404, 540, 40))
    under = np.clip((y - 134) / 40, 0, 1)

    return 0.17 * bays + 0.1 * under


# the evening over the wall where its head has fallen in, under the trunk: blades that leave the gap on the row
# GAP, [where each is there, how wide], and how far each goes over a row
BLADES, GAP, LEAN = ((4, 9), (25, 6), (41, 3)), 144, 0.55


def rays(x, y):
    """How much of the evening lies on the wall, 0 to 3: the bright edge of each blade, its body and the
    fainter side of it, with nothing between them."""
    found = np.zeros(x.shape, int)
    for start, wide in BLADES:
        across = np.floor(x - start - (y - GAP) * LEAN)
        found = np.where((across >= 0) & (across < wide), np.where(across < wide * 0.6, 3, 2), found)
        found = np.where((across >= wide) & (across < wide + 1 + (wide > 5)), 1, found)

    return found * (y >= GAP) * (y < FLOOR)


def back_wall():
    light = painted_wall()
    y, x = np.mgrid[0:TALL, 0:WIDE]
    share = np.clip((light - 30) / 190, 0, 1) * 0.5 + shade(x, y) + 0.02
    level = share * (len(COLD) - 1) + noise((WIDE, TALL), (26, 14), 5) * 0.3
    rgb = COLD[np.clip(level.round(), 0, len(COLD) - 1).astype(int)]

    tops = wall_top()[None]
    solid = (y >= tops) & (y < 214)
    broken_courses(rgb, solid, wall_top(), ((0, 63, 160), (63, 96, 128), (418, 480, 168)))
    # where a blade lies the wall is two tones, its stones and their joints
    ray, joint = rays(x, y), (y % 8 == 7) | ((x + y // 8 * 13) % 21 == 0)
    rgb = np.where((ray > 0)[..., None], EVENINGS[ray, np.where(joint, 4, 5)], rgb)

    out = np.zeros((TALL, WIDE, 4), np.uint8)
    out[solid, :3] = rgb[solid]
    out[solid, 3] = 255

    # the painting's window here is half behind the roof: the wall's own bricks go on in its place
    left, top, right, bottom = SHELF_WALL
    out[top:bottom, left:right] = np.tile(out[BRICKS], (2, 1, 1))[: bottom - top, : right - left]
    # the stones past that end have the evening on them
    by_lamp(out[:, :418], LAMP)

    # its other hole is black: it shows the room behind it. Where the painting has nothing a shrine stands
    way_on(out, DOORWAY)
    shrine(out, SHRINE)

    picture = Image.fromarray(out)
    picture.alpha_composite(crypt(), (CRYPT_LEFT - 192, CRYPT_TOP))

    return picture
