"""The crypt under the cold gallery, seen where the floor over it hangs in the air or has fallen in: squat
pillars that stand in the flood, a raiders' lamp left on a fallen block, and at its other end the day of
the second bay in a low arch. The rain in it lies dark and still, and has all of that upside down."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_kit_matter import noise, ramp
from bm_scene_roofs_courses import COLD
from bm_scene_roofs_ground import CRYPT, DOWN, FLOOD
from bm_scene_roofs_lamplight import AMBER, RUST, WARMING

DARK = ramp('#0f2135', '#142c45', '#1a3954', '#234a68', '#2f5f7e', '#457c98', '#79a6b8', '#bcd8da')
WATER = ramp('#0f2b3f', '#143a50', '#1b4c65', '#26647f', '#3b7f97', '#74adb9', '#b9dcd9', '#f3fbf0')
LEFT, TOP = CRYPT[0], 176
WIDE, TALL = CRYPT[1] - LEFT, DOWN - TOP
# [middle, half as wide, how light] of each pillar, the farther ones first
PILLARS = ((308, 2, 2.2), (344, 2, 2.0), (452, 2, 2.6), (484, 2, 2.8), (296, 4, 3.0), (331, 4, 3.4), (440, 4, 3.6), (473, 4, 3.8))
# the arch with the day in it: [left, right, the row of its crown]
ARCH = (453, 468, 189)
# the wick of the raiders' lamp, how far it reaches, and the block it stands on: [left, top, right]
LAMP, BLOCK = (317, 198, 30), (310, 201, 325)


def places():
    y, x = np.mgrid[TOP:DOWN, LEFT:CRYPT[1]]

    return x, y


def room(x, y):
    """The back wall in the dark, course over course, and the vault that comes down to each pillar."""
    course = (y - TOP) // 5
    joint = ((y - TOP) % 5 == 4) | ((x + course * 9) % 17 == 0)
    tone = 1.9 + noise((WIDE, TALL), (12, 6), 4) * 0.7 - joint * 0.8 - np.clip((190 - y) / 9, 0, 1) * 0.7

    return tone + np.clip(1 - np.abs(x - 461) / 34, 0, 1) * 1.7


def pillars(tone, x, y):
    for middle, half, light in PILLARS:
        wider = (y < 190) | (y > FLOOD - 3)
        across = np.abs(x - middle)
        there = (across <= half + wider * (half > 2) * 2) & (y >= 184)
        face = light + (x - middle < -half * 0.4) * 1.0 - (x - middle > half * 0.4) * 0.9 - ((y - 184) % 8 == 7) * 0.7
        tone[there] = face[there]
        tone[there & (y == 189)] = 0.6
        tone[(across == half + 1) & (x > middle) & (y >= 190) & (y < FLOOD - 2)] = 0.5


# what one sees through the arch, two tones under the day outside: a pillar that stands in the next room's
# flood, and past it a door with the evening in it, which lies on the water as well. 0 to 6 are DARK's
# steps, g and G the gold
BEYOND = (
    '111222222222111', '112222333222211', '122233333333221', '124444444333321', '122222221333321', '133433213333331',
    '133433213322221', '13343321332gg21', '13343321332Gg21', '13343321332Gg21', '13343321332Gg21', '13343321332Gg21',
    '13343321332Gg21', '12444444432gg21', '222222222222222', '121121112GGGg12', '1111211112gG111',
)
EVENING = dict(g=(190, 160, 104), G=(236, 200, 122))


def day(rgb, x, y):
    """The arch is a hole in the far wall, its edge a course of stones."""
    left, right, crown = ARCH
    middle = (left + right - 1) / 2
    head = crown + np.round((np.abs(x - middle) / (right - left) * 2) ** 2 * 4)
    inside = (x >= left) & (x < right) & (y >= head) & (y < FLOOD)
    rim = (x >= left - 2) & (x < right + 2) & (y >= head - 2) & (y < FLOOD) & ~inside
    rgb[rim] = COLD[2]
    rgb[rim & ((y < head) & (x < middle))] = COLD[4]
    for row, line in enumerate(BEYOND):
        for column, step in enumerate(line):
            place = crown + row - TOP, left + column - LEFT
            if inside[place]:
                rgb[place] = EVENING[step] if step in EVENING else DARK[int(step)]


def lamplit(rgb, tone, x, y):
    """Amber round the wick and rust-brown past it, each as far along a stone as it likes."""
    far = np.hypot(x - LAMP[0], (y - LAMP[1]) * 1.35) / LAMP[2]
    course = np.random.default_rng(4).uniform(-0.07, 0.07, 40)[(y - TOP) // 5]
    near = 1 - far + noise((WIDE, TALL), (7, 4), 9) * 0.08 + course
    for start, light in ((0.34, RUST), (0.68, AMBER)):
        lit = near > start
        rgb[lit] = WARMING[light, np.clip(tone.round() + 1, 0, 7).astype(int)][lit]


def fallen_block(rgb, x, y):
    left, top, right = BLOCK
    there = (x >= left) & (x < right) & (y >= top + (x > right - 4)) & (y < FLOOD + 3)
    tone = 4.6 - (x - left) / (right - left) * 2.2 - (y - top) * 0.3 + (y == top + (x > right - 4)) * 2
    rgb[there] = WARMING[3][np.clip(tone.round(), 0, 7).astype(int)][there]
    # the lamp itself: a clay bowl, its lip to the left
    for row, first, last, step in ((0, -3, 3, 5), (1, -2, 3, 4), (2, -1, 2, 2)):
        rgb[top - 3 + row - TOP, LAMP[0] + first - LEFT:LAMP[0] + last - LEFT] = WARMING[4][step]


def flooded(rgb, y):
    """What is over the water again in it, darker and greener, parted by its ripples."""
    row = FLOOD - TOP
    over = rgb[:row][::-1]
    random = np.random.default_rng(6)
    for down in range(TALL - row):
        source = over[min(int(down * 1.5), row - 1)]
        aside = int(round(np.sin(down * 1.9) * (1 + down * 0.25)))
        seen = np.roll(source, aside, 0)
        body = WATER[1 if down < 4 else 0]
        rgb[row + down] = seen * 0.62 + body * 0.38
        if down % 3 == 2:
            for _ in range(7):
                start, long = int(random.integers(0, WIDE - 12)), int(random.integers(5, 15))
                rgb[row + down, start:start + long] = rgb[row + down, start:start + long] * 0.55 + WATER[3] * 0.45

    rgb[row] = np.where(noise((WIDE, 24), (9, 24), 3)[0][:, None] > -0.3, WATER[5], WATER[3])


def broken_edge(rgb, x, y):
    """Over the landing one sees the floor's far side, broken as well: its paving end on, dark under it."""
    line = 180 + np.round(noise((WIDE, 1), (7, 1), 14)[0] * 1.8)[None]
    inside = (x >= 346) & (x < 440)
    for start, foot, tone in ((-1, 0, 4), (0, 2, 3), (2, 4, 1)):
        band = inside & (y >= line + start) & (y < line + foot)
        rgb[band] = COLD[tone]

    rgb[inside & (y < line - 1)] = COLD[2]


def crypt():
    x, y = places()
    tone = room(x, y)
    pillars(tone, x, y)
    rgb = DARK[np.clip(tone.round(), 0, 7).astype(int)].copy()
    day(rgb, x, y)
    lamplit(rgb, tone, x, y)
    fallen_block(rgb, x, y)
    flooded(rgb, y)
    broken_edge(rgb, x, y)

    whole = Image.fromarray(np.dstack([rgb.round(), np.full((TALL, WIDE), 255)]).astype(np.uint8))

    return onto(whole, palette_of([whole], 44))
