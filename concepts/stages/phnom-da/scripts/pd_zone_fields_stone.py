"""The old sluice's stone, in its kit's own colours: the squared piers, the lintel the road crosses it
on, and the arch the fields' water leaves by."""
import numpy as np

from pd_kit_masonry import courses, pieces_field
from pd_kit_matter import calmed, noise, paint, shaded
from pd_zone_fields_kit import BRICK, MOSS, STONE
from pd_zone_fields_tools import blank, picture

DAY = ((92, 100, 92), (124, 134, 122), (160, 170, 154), (190, 198, 178))
GREEN = ((92, 108, 70), (120, 134, 84))
WOOD_FAR = ((136, 150, 138), (118, 134, 126))
SILT = ((70, 58, 42), (92, 76, 52), (120, 100, 68), (150, 132, 94), (196, 188, 158))
DEEP = ((34, 28, 28), (46, 38, 36), (60, 50, 46), (76, 66, 58))
CUT = dict(base=3.4, joint=0.5, joint_tone=0.6, round=0.35, own=0.3, rough=0.8, broad=0.4, edge=0.9)


def laid(out, art, left, top):
    height, width = art.shape[:2]
    room = out[top:top + height, left:left + width]
    art = art[:room.shape[0], :room.shape[1]]
    np.copyto(room, art, where=art[..., 3:] > 0)

    return out


def rimmed(tones):
    """Light down its left, dark down its right: a squared stone in the round."""
    tones[:, 0] = 0.4
    tones[:, -1] = 0
    tones[:, 1] += 1.1
    tones[:, 2] += 0.4
    tones[:, -2] -= 1.4
    tones[:, -3] -= 0.7

    return tones


def pier(tall, wide=11, seed=1, capped=True, mossy=12):
    """A squared sandstone pier: long stones on end, a cap and a foot a pixel or two wider."""
    random = np.random.default_rng(seed)
    boxes, top = [], 0
    while top < tall:
        high = int(random.integers(11, 19))
        boxes.append((0, top, wide, high))
        top += high
    tones = rimmed(shaded(pieces_field((wide, tall), boxes, random, 0.3), CUT)[:tall])
    art = paint(calmed(tones), STONE)
    green = noise((max(wide, 16), tall), (5, 7), seed + 3)[:, :wide] + (np.arange(tall)[:, None] - tall + mossy) / mossy
    art[(green > 0.55) & (art[..., 3] > 0)] = (*MOSS[2], 255)
    art[(green > 1.05) & (art[..., 3] > 0)] = (*MOSS[1], 255)
    if not capped:
        return art

    out = blank(wide + 4, tall)
    laid(out, art, 2, 0)
    for top in (0, tall - 6):
        slab = paint(rimmed(shaded(pieces_field((wide + 4, 6), [(0, 0, wide + 4, 6)], random, 0.8), CUT)), STONE)
        slab[-1] = (*STONE[0], 255)
        laid(out, slab, 0, top)

    return out


def lintel(wide=98):
    """The long sandstones that carry the road over the channel, worn, cracked once, moss on them."""
    random = np.random.default_rng(31)
    boxes = [(0, 0, 41, 10), (41, 0, 33, 10), (74, 0, wide - 74, 10)]
    tones = shaded(pieces_field((wide, 10), boxes, random, 0.7), {**CUT, 'base': 3.7})[:10]
    tones[0] = 5
    tones[-2:] -= 1.2
    tones[-1] = 0.3
    tones[:, 0] = tones[:, -1] = 0.2
    for y, x in enumerate((57, 57, 58, 58, 57, 58, 59, 59, 60, 60)):
        tones[y, x] = 0.4
    art = paint(calmed(tones), STONE)
    green = noise((wide, 10), (9, 5), 33) - np.arange(10)[:, None] * 0.07
    art[green > 0.42] = (*MOSS[2], 255)
    art[(green > 0.42) & (np.arange(10)[:, None] == 0)] = (*MOSS[4], 255)

    return picture(art)


def far_field(wide, tall):
    """What is seen out of the tunnel's far end, pale and small: a sky brighter to the left, a wood of
    uneven crowns with a sugar palm over it, water with its light, a bund and the first rice."""
    y, x = np.mgrid[0:tall, 0:wide]
    out = np.zeros((tall, wide, 3))
    out[:] = np.where((x + y * 0.6 < 40)[..., None], DAY[3], DAY[2])
    crowns = 27 - np.round(noise((wide, 16), (5, 3), 21)[0] * 1.4 + noise((wide, 16), (2, 3), 22)[0] * 0.8).astype(int)
    out[y >= crowns[None]] = WOOD_FAR[1]
    out[(y >= crowns[None]) & (y < crowns[None] + 1)] = WOOD_FAR[0]
    out[22:28, 30] = WOOD_FAR[1]
    for row, columns in ((21, (28, 29, 31, 32)), (20, (29, 30, 31)), (22, (28, 32))):
        out[row, list(columns)] = WOOD_FAR[1]
    out[30] = GREEN[1]
    out[31] = GREEN[0]
    out[32:] = DAY[2]
    out[33, ::3] = DAY[3]
    out[34] = np.where((np.arange(wide) % 7 < 4)[:, None], DAY[1], DAY[2])
    out[31, 1::4] = GREEN[1]

    return out


def arch(wide=56, tall=46):
    """The brick culvert in the dike's face, a ring of sandstone round it: behind it the tunnel goes
    on, lit from its far end, so it is never a black hole. Its foot is the sill the water leaves by."""
    y, x = np.mgrid[0:tall, 0:wide] + 0.5
    middle, spring = wide / 2, 25
    across, up = x - middle, spring - y

    inner, outer = 16.5, 24.5
    angle = np.arctan2(np.maximum(up, 0), across)
    stone = np.where(up > 0, np.floor(angle / np.pi * 11), 20 + np.floor(-up / 8) * 2 + (across > 0)).astype(int)
    own = np.random.default_rng(6).normal(0, 0.5, 60)[np.clip(stone, 0, 59)]
    joint = np.where(up > 0, (angle / np.pi * 11) % 1 < 0.13, (-up) % 8 < 1)
    lit = np.where(up > 0, -across / 24 * 0.9 + up / 24 * 0.7, -np.sign(across) * 0.6)
    tones = 3.4 + own + lit + noise((wide, tall), (3, 3), 9)[:tall, :wide] * 0.5
    tones = np.where(joint, 0.8, tones)
    far = np.where(up > 0, np.hypot(across, up), np.abs(across))
    tones = np.where((far > outer - 1.2) | (far < inner + 1), tones - 1.6, tones)
    ring = (far >= inner) & (far < outer)
    out = blank(wide, tall)
    laid(out, np.where(ring[..., None], paint(tones, STONE), 0).astype(np.uint8), 0, 0)

    brick = shaded(courses((64, 48), (4, 4, 4, 4), (7, 11), 77), dict(base=2.2, joint=0.5, joint_tone=0.4, round=0.3, own=0.4, rough=0.4))[:tall, :wide]
    depth = np.clip((inner - far) / 11, 0, 1)
    out[far < inner] = paint(brick - 0.4 - depth * 1.2, BRICK)[far < inner]
    small = np.where(y < 29, np.hypot(across + 2, 29 - y), np.abs(across + 2))
    seen = (small < 7) & (y < 35)
    out[(small < 8.2) & (y < 35)] = (*DEEP[0], 255)
    out[seen, :3] = far_field(wide, tall)[seen]
    floor = (y >= 35) & (far < inner)
    glint = noise((wide, tall), (9, 2), 12)[:tall, :wide] - np.abs(across + 2) / 26
    out[floor, :3] = np.array(SILT)[np.digitize(glint, (-0.7, -0.3, 0.1, 0.45))][floor]
    out[floor, 3] = 255

    green = noise((wide, tall), (6, 4), 14)[:tall, :wide] + (y - 26) / 30
    mossy = ring & (green > 0.55)
    out[mossy] = np.dstack([paint(np.where(green > 0.8, 1.4, 2.6), MOSS)[..., i] for i in range(4)])[mossy]

    return picture(out)
