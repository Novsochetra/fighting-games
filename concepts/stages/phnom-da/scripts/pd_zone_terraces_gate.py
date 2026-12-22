"""The raiders' gate on the upper terrace: two trunks under one log that lies across both, so it is a gate
from whichever end it comes into the picture; a rolled awning tied up under its left end, its last arm's length let down and blowing; two
leaves of split bamboo standing ajar, seen nearly edge on, with the way between them clear for the tower;
and the stump of the terrace's own wall on its left."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise, ramp
from pd_rides_hoist import HEMP
from pd_zone_terraces_openings import broken
from pd_zone_terraces_wall import GOLD, GROUND, Wall, shifted
from pd_zone_terraces_weather import moss

WOOD = ramp('#241e1a', '#46402f', '#6d6146', '#92794f', '#b8965e', '#dcb878', '#f7e2ae')
STAKE = ramp('#2c2418', '#5a482c', '#87693a', '#ae8c50', '#d2b26c', '#f0d898')
CLOTH = ramp('#4a1f1c', '#6e2d25', '#93402f', '#b25a3e', '#cc7c56')

# the picture: its middle stands on this offset in the zone, on ground this high
MIDDLE, RISE = 960, 64
WIDE, TALL, SHADE_ROWS = 100, 110, 2
FOOT = TALL - SHADE_ROWS
POSTS = dict(left=(17, 27), right=(73, 83))
LOG = dict(left=13, right=88, top=6, tall=10)
SHADE = (32, 21, 21)
# [row, column, how wide] on each trunk
KNOTS = dict(left=((21, 5, 3), (47, 2, 2), (71, 4, 3)), right=((12, 2, 2), (39, 4, 3), (58, 2, 2)))


def post(side):
    """A trunk with its bark off: its grain runs up it, a few knots, the light on its left."""
    seed = dict(left=3, right=12)[side]
    long, wide = FOOT - LOG['top'] - 4, POSTS[side][1] - POSTS[side][0]
    across = np.array((5.4, 5.2, 4.6, 4.2, 3.6, 3.0, 2.6, 1.9, 1.2, 0.2))[None, :wide]
    tones = across + noise((16, 128), (2, 19), seed)[:long, :wide] * 1.0 + noise((16, 128), (9, 26), seed + 1)[:long, :wide] * 0.5
    tones -= 0.45
    for row, x, size in KNOTS[side]:
        tones[row, x:x + size], tones[row + 1, x:x + size - 1], tones[row - 1, x:x + size] = 0.9, 1.6, 5.0
    # the earth has gone up its foot
    tones -= np.clip((np.arange(long) - long + 16) / 16, 0, 1)[:, None] * 1.2
    out = np.full((long, wide, 4), 255, np.uint8)
    out[..., :3] = WOOD[np.clip(np.round(tones), 0, 6).astype(int)]

    return out


def log(pixels):
    """One trunk across both posts, its grain running along it, its two ends cut and pale."""
    wide, tall = LOG['right'] - LOG['left'], LOG['tall']
    across = np.array((4.6, 5.6, 5.0, 4.4, 4.0, 3.4, 2.8, 2.0, 1.2, 0.2))[:tall, None]
    grain = noise((max(wide, 32), 16), (15, 2), 5)[:tall, :wide] * 1.1
    tones = across + grain
    for knot, row in ((31, 4), (54, 6)):
        tones[row, knot:knot + 3], tones[row - 1, knot:knot + 2] = 1.2, 5.4
    tones[1:-1, 0], tones[1:-1, 1], tones[1:-1, -1] = 5.6, 4.6, 1.4
    bend = np.round(1.1 * np.sin(np.linspace(0.2, 2.9, wide))).astype(int)
    for x in range(wide):
        rows = slice(LOG['top'] - bend[x] + (x in (0, wide - 1)), LOG['top'] - bend[x] + tall - (x in (0, wide - 1)))
        own = tones[: rows.stop - rows.start, x]
        pixels[rows, LOG['left'] + x, :3] = WOOD[np.clip(np.round(own), 0, 6).astype(int)]
        pixels[rows, LOG['left'] + x, 3] = 255


def lashed(pixels, side):
    """Hemp round the log and the post's head: two turns up and down, one crossing them."""
    left, right = POSTS[side]
    for x in (left + 1, left + 4, right - 3):
        for row in range(LOG['top'] - 2, LOG['top'] + LOG['tall'] + 1):
            pixels[row, x, :3], pixels[row, x + 1, :3] = HEMP[4 if row < 11 else 2], HEMP[1]
            pixels[row, x:x + 2, 3] = 255
    for step in range(right - left):
        row = LOG['top'] + LOG['tall'] + 1 + step // 5
        pixels[row, left + step, :3], pixels[row + 1, left + step, :3] = HEMP[3], HEMP[0]


def leaf(pixels, left, heights, seed):
    """A leaf of the gate swung away from us: its stakes close together, tied to two rails."""
    random = np.random.default_rng(seed)
    for i, tall in enumerate(heights):
        x, node = left + i * 3, int(random.integers(8, 15))
        for up in range(tall):
            tones = [4.4, 2.6, 0.6] if i % 2 == 0 else [3.6, 2.0, 0.4]
            if up == tall - 1:
                tones = [None, 4.6, None]
            elif up == node:
                tones, node = [2.4, 1.4, 0.2], node + int(random.integers(11, 19))
            for step, tone in enumerate(tones):
                if tone is not None:
                    pixels[FOOT - 1 - up, x + step] = (*STAKE[int(round(tone))].astype(int), 255)
    wide = len(heights) * 3
    for up in (14, 46):
        for x in range(left - 1, left + wide):
            row = FOOT - up
            pixels[row, x], pixels[row + 1, x] = (*STAKE[4].astype(int), 255), (*STAKE[2].astype(int), 255)
            pixels[row + 2, x] = (*STAKE[0].astype(int), 255)
        for x in range(left, left + wide, 3):
            pixels[row, x, :3], pixels[row + 1, x, :3] = HEMP[4], HEMP[1]


def stump():
    """What stands of the terrace's wall beside the left post: whole bricks, gone in steps."""
    left = MIDDLE - WIDE // 2
    wall = Wall(left, left + 26, [(-99, RISE + 62)], foot=RISE, seed=44)
    line = RISE + np.interp(wall.x - left, (0, 4, 9, 14, 20, 26), (12, 22, 36, 45, 47, 47))
    broken(wall, GROUND - wall.row > line, 0.5)
    wall.solid &= wall.row >= GROUND - RISE - 58
    edge = wall.solid & ~shifted(wall.solid, (0, 1))
    wall.lay(edge, np.full(edge.shape, 2.0), GOLD, 0.45)
    moss(wall, [(left + x, RISE + int(wall.solid[:, x].sum()), 3, long) for x, long in ((5, 4), (12, 5))])
    picture = wall.picture()

    return picture.crop((0, picture.height - FOOT if picture.height > FOOT else 0, picture.width, picture.height))


# where the awning is tied up to the log, how it bags between the ties, and the end of it that hangs: all of it left of
# the far tower's crown, which the gate is there to frame
TIES = (28, 34, 40)
LOOSE = dict(left=28, right=36, long=15)


def beat(frame, late=0.0):
    return np.sin(2 * np.pi * (frame / 4 + late))


def awning(pixels, frame):
    """The raiders' red awning rolled up close under the log, its end by the post come down and blowing."""
    top = LOG['top'] + LOG['tall'] - 2
    for left, right in zip(TIES, TIES[1:]):
        for x in range(left, right):
            part = (x - left + 0.5) / (right - left)
            sag = 3 + 1.6 * np.sin(np.pi * part) + 0.4 * beat(frame, x / 50)
            for row in range(int(round(sag))):
                tone = 3.6 - row * 0.6 + 0.6 * np.sin(part * 9 + row)
                pixels[top + row, x] = (*CLOTH[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    for x in TIES[1:]:
        pixels[top - 7:top + 5, x, :3], pixels[top - 7:top + 5, x, 3] = HEMP[3], 255
    loose_end(pixels, top + 3, frame)


def loose_end(pixels, top, frame):
    """It hangs nearly square, its hem torn, and only its lower half gives to the wind."""
    hem = (0, 1, 2, 1, 0, 3, 4, 2)
    for row in range(LOOSE['long']):
        down = row / LOOSE['long']
        blown = down ** 1.5 * (1.6 + 1.4 * beat(frame, 0.1)) + down * 0.7 * beat(frame, down * 0.7)
        for x in range(LOOSE['left'], LOOSE['right']):
            if row >= LOOSE['long'] - hem[x - LOOSE['left']]:
                continue
            fold = np.sin((x - LOOSE['left']) * 1.05 - frame * np.pi / 4 + row * 0.1)
            tone = 2.4 + 1.1 * fold - down * 0.6 + (x == LOOSE['left']) * 0.9
            spot = x + int(round(blown))
            pixels[top + row, spot] = (*CLOTH[int(np.clip(round(tone), 0, 4))].astype(int), 255)


def gate(frame):
    pixels = np.zeros((TALL, WIDE, 4), np.uint8)
    brick = np.asarray(stump())
    pixels[FOOT - brick.shape[0]:FOOT, :brick.shape[1]] = brick
    leaf(pixels, POSTS['left'][1] + 1, (52, 57, 54), 3)
    leaf(pixels, POSTS['right'][0] - 10, (54, 56, 51), 8)
    for side, (left, right) in POSTS.items():
        trunk = post(side)
        pixels[FOOT - trunk.shape[0]:FOOT, left:right] = trunk
    awning(pixels, frame)
    log(pixels)
    for side in POSTS:
        lashed(pixels, side)
    under = pixels[FOOT - 1, :, 3] > 0
    pixels[FOOT, under], pixels[FOOT + 1, under] = (*SHADE, 150), (*SHADE, 80)

    return Image.fromarray(pixels)
