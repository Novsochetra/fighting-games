"""The old drain in the thick of the buried hall's floor, seen from its side: a low channel of squared stones, its
water a bright line, and two clay lamps the raiders have set down on what lies in it."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_fall_light import LEFT, TOP, box
from bm_scene_fall_stones import DEEP, SLATE, block
from bm_scene_roofs_lamplight import WARMING

# from its mouth to where it is lost in the dark, the row of its lintel and that of its water
MOUTH, LOST, HEAD, STREAM = 57, 300, 406, 423
STONE_WIDE, STONE_TALL = 21, 6
# the lamps: the middle of each, how far its light reaches, and the row of the flame in the drain
LAMPS = ((139, 34), (238, 29))
FLAME = 5
CLAY = dict(zip('kdcwyo', ramp('#1a1c28', '#7a3f22', '#bd6a30', '#fff3c4', '#ffce5c', '#f28a2c')))
LAMP = (
    '.....y.....', '.....w.....', '....ywy....', '....owo....', 'kkk..o..kkk', 'kyckkokkcdk', '.kccccccdk.', '..kccdddk..', '...kkkkk...',
)


def drain(rgb, own):
    spot = box(MOUTH, HEAD, LOST, STREAM + 7)
    area = rgb[spot]
    tall, wide = area.shape[:2]
    y, x = np.mgrid[0:tall, 0:wide]
    roof = 2 + (noise((wide, 1), (13, 1), 4)[0] > 0.1) * 2 + (x[0] > wide - 40) * 3
    into = np.clip(x / 26, 0, 1)
    tone = 3.4 - into * 1.2 + noise((wide, tall), (10, 5), 6) * 0.5
    joint = (y % STONE_TALL == STONE_TALL - 1) | ((x + (y // STONE_TALL) * 9) % STONE_WIDE == 0)
    tone = np.where(joint, tone - 1, tone) - (y < roof + 3) * 0.9

    down = y - (STREAM - HEAD)
    glint = (x + down * 7) % 23 < 15 - down * 3
    tone = np.where(down >= 0, np.where(down < 3, 6.6 - down * 1.1 - ~glint * 2.4, np.where(down == 3, 1, 4.4 - (down > 4) * 1.6)), tone)

    colours = SLATE[np.clip(tone.round(), 0, 7).astype(int)]
    for middle, reach in LAMPS:
        lamplit(colours, middle - MOUTH, reach, tone, down)

    there = (y >= roof) & (x < wide - 6 + (y // 6) * 2)
    area[there] = colours[there]
    own[spot] |= there
    lip = there & (y < roof + 1)
    area[lip] = SLATE[0]
    for number, (left, across) in enumerate(((88, 13), (132, 15), (176, 15), (206, 11), (232, 13), (268, 14))):
        block(rgb, (left, STREAM - 6 + number % 2, left + across, STREAM + 3), DEEP, 3.6, 300 + number)
        by_flame(rgb, (left, STREAM - 6 + number % 2, left + across))

    for middle, reach in LAMPS:
        warmed(rgb, own, middle, reach)
        set_down(rgb, middle)


def lamplit(colours, middle, reach, tone, down):
    """Its light on the wall, round and in steps: pale at the flame, amber, brown and the last of it in a loose rim,
    over the stones and their joints alike; and a broken streak of it in the water."""
    y, x = np.mgrid[0:tone.shape[0], 0:tone.shape[1]]
    loose = ((x + y) % 2 - 0.5) * 0.055 + noise((tone.shape[1], 24), (9, 6), 12)[:tone.shape[0]] * 0.05
    near = 1 - np.hypot((x - middle) / reach, (y - FLAME) / (reach * 0.8)) + loose
    wall = down < 0
    for start, ring, more in ((0.02, 1, 0.3), (0.14, 2, 0.6), (0.3, 3, 0.9), (0.54, 4, 1.0), (0.72, 4, 2.4)):
        found = wall & (near > start)
        colours[found] = WARMING[ring, np.clip(tone + more, 0, 7).round().astype(int)][found]

    streak = (down >= 0) & (down < 4) & (np.abs(x - middle) < 13 - down * 3) & ((x + down * 5) % 7 < 5)
    colours[streak] = WARMING[4, np.clip(tone + 0.6, 3, 7).round().astype(int)][streak]


def warmed(rgb, there, middle, reach):
    """What stands before it or lies under it, stones, root and all, has the light along the edge it turns to it."""
    spot = box(middle - reach, HEAD - 2, middle + reach + 1, STREAM + 16)
    area, solid = rgb[spot], there[spot]
    y, x = np.mgrid[0:area.shape[0], 0:area.shape[1]]
    across, down = x - reach, y - (STREAM - HEAD) - 2
    near = 1 - np.hypot(across / reach, down / 18)
    bright = area @ np.array([0.3, 0.59, 0.11])
    lip = solid & (down >= 4) & (near > 0.36) & (bright > np.roll(bright, 1, 0) + 9)
    area[lip] = WARMING[3, np.clip(3.4 + near * 4, 0, 6).round().astype(int)][lip]


def by_flame(rgb, stone):
    """A stone in the stream by a lamp: its head gold, and the end that looks at the flame."""
    left, top, right = stone
    for middle, reach in LAMPS:
        aside = (left + right) / 2 - middle
        if abs(aside) > reach:
            continue

        rgb[top + 1 - TOP, left + 1 - LEFT:right - 1 - LEFT] = WARMING[4, 5 - int(abs(aside) > reach / 2)]
        rgb[top + 2 - TOP, left + 2 - LEFT:right - 2 - LEFT] = WARMING[3, 5 - int(abs(aside) > reach / 2)]
        if abs(aside) > 6:
            near = (right - 2 if aside < 0 else left + 1) - LEFT
            rgb[top + 1 - TOP:top + 6 - TOP, near] = WARMING[3, 5]


def set_down(rgb, middle):
    for row, line in enumerate(LAMP):
        for column, letter in enumerate(line):
            if letter != '.':
                rgb[STREAM - 6 - len(LAMP) + row + 1 - TOP, middle - len(line) // 2 + column - LEFT] = CLAY[letter]
