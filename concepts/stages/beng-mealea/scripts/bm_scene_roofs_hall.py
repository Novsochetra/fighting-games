"""The gallery under the raiders' camp, which he can walk through from the rain water to where its roof has
fallen in: a length of wall with the sun in its window, what is left of another, pillars between, and the
forest wherever nothing stands. World columns 41 to 57; x is counted from column 41 and a half."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_roofs_courses import COLD, COURSE, SUNLIT, broken_courses
from bm_scene_roofs_lamplight import by_lamp
from bm_scene_roofs_under import UNDER, inner_wall, pillar, stump, window

WIDE, TOP = 248, 138
DEEP = UNDER + 6 - TOP
# a wall from its left to its right end, the stretch of the painting it shows, and the line it broke off on
WHOLE, BROKEN = (80, 150, 96), (180, 238, 294)
LINE = ((180, 0), (200, 0), (200, 16), (212, 16), (212, 28), (224, 28), (224, 40), (238, 40))
# how far back each of its courses ends where the opening beside it begins, from the top down
TEETH = (3, 8, 5, 10, 2, 7, 0, 4)
# the raiders' lamp by what they have roped, and how far it lights the wall
LAMP = (128, 44, 26)
# [middle, whole?]: how each pillar stands
PILLARS = ((12, True), (76, True), (152, True), (178, False))


def wall(out, left, right, start, line):
    rgb = inner_wall(right - left, TOP, start, 0.03)
    # the day comes in on the left of each stretch and the roof's own shade lies along its head
    y, x = np.mgrid[0:DEEP, 0:right - left]
    shade = (y < 9) | (y < 14) & (x > (right - left) * 0.5)
    step = np.abs(rgb[..., None, :].astype(int) - COLD[None, None]).sum(-1).argmin(-1)
    rgb = COLD[np.clip(step - shade + (x < 5), 0, 7)].astype(np.uint8)
    solid = np.ones(rgb.shape[:2], bool)
    if line is not None:
        solid = y >= line[None]
        broken_courses(rgb, solid, line, ((0, right - left, 56),))
        toothed(rgb, solid)

    out[:, left:right, :3][solid] = rgb[solid]
    out[:, left:right, 3][solid] = 255


def toothed(rgb, solid):
    """The wall's left end as it broke: whole stones and half ones, the evening on the end and the ledge of each."""
    before = TEETH[0]
    for course, inset in enumerate(TEETH):
        rows = slice(course * COURSE, (course + 1) * COURSE)
        solid[rows, :inset] = False
        rgb[rows, inset] = SUNLIT[2 if course % 3 else 1]
        rgb[rows, inset + 1] = COLD[4]
        rgb[rows.stop - 1:rows.stop, inset:inset + 2] = COLD[0]
        rgb[rows.start:rows.start + 1, inset:max(before, inset)] = SUNLIT[3]
        before = inset


def hall():
    out = np.zeros((DEEP, WIDE, 4), np.uint8)
    wall(out, *WHOLE, None)
    left, right, _ = BROKEN
    points = np.array(LINE)
    line = np.array([points[points[:, 0] <= x][-1][1] for x in range(left, right)], float)
    wall(out, *BROKEN, line)
    by_lamp(out, LAMP)
    picture = Image.fromarray(out)
    picture.alpha_composite(window(52, 34, 8), (90, 10))
    for middle, whole in PILLARS:
        post = pillar(UNDER - TOP + 6, middle) if whole else stump()
        picture.alpha_composite(post, (middle - post.width // 2, UNDER - TOP + 1 - post.height))

    return picture


def rubble(wide, seed, high=9):
    """Fallen stones and dust in the roof's shade, over the edge of a floor he cannot reach: no gold on it,
    so only the ways he can go have a lit lip."""
    tall = high + 17
    pixels = np.zeros((tall, wide, 4), np.uint8)
    y, x = np.mgrid[0:tall, 0:wide]

    base = tall - 16 + np.round(noise((wide, 1), (9, 1), seed)[0] * 1.6)
    kerb = y >= base[None]
    face = noise((wide, tall), (9, 4), seed + 1)
    tone = 2.4 + (face > 0.3) * 0.8 - (face < -0.3) * 0.8 - np.clip((y - base[None] - 3) / 6, 0, 1.5)
    joints = (x + (y // 6) * 7) % 23 == 0
    tone[joints] = 0.6
    tone[(y == base[None])] = 4
    pixels[kerb, :3] = COLD[np.clip(tone.round(), 0, 5).astype(int)][kerb]
    pixels[kerb, 3] = 255

    random = np.random.default_rng(seed)
    spot = int(random.integers(0, 9))
    while spot < wide - 6:
        across, up = int(random.integers(6, 17)), int(random.integers(4, high))
        if random.random() < 0.72:
            fallen(pixels, spot, int(base[min(spot + across // 2, wide - 1)]) + 2, across, up, int(random.integers(1 << 16)))

        spot += across + int(random.integers(-3, 9))

    return Image.fromarray(pixels)


def fallen(pixels, left, foot, wide, high, seed):
    """One stone where it came down, tipped a little, pale on its upper left."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    lean = (seed % 5 - 2) * 0.12
    top = foot - high + (x - left) * lean
    there = (x >= left) & (x < left + wide) & (y >= top) & (y <= foot) & ~((x == left) & (y < top + 1)) & ~((x == left + wide - 1) & (y < top + 2))
    tone = 3 - (x - left) / wide * 1.2 - (y - top) / max(high, 1) * 0.9 + noise(x.shape[::-1], (4, 3), seed) * 0.5
    tone = np.where(y < top + 1, 5, tone)
    tone = np.where((x == left + wide - 1) | (y == foot), 0.4, tone)
    pixels[there, :3] = COLD[np.clip(tone.round(), 0, 5).astype(int)][there]
    pixels[there, 3] = 255
