"""Against the low sun, dark with a gold rim: the raiders' shear legs at the causeway's broken end: two poles lashed in an A leaning out over the
water, its right foot on the tower's lintel the raiders threw down, a pulley block the stage hangs
from, a basket of stones on the hauling rope, and a lookout of planks lashed across the legs.
Column 0 is the court's offset -4, row 0 the screen's row 48, under the score's hearts."""
import numpy as np
from PIL import Image

from pd_zone_court_ink import (BACKLIT, HEMP, TIMBER, boards, dot, flutter, hexed, lashing, level_pole, rope,
                               upright_pole)

WIDTH, HEIGHT = 132, 152
FRAMES = 4
APEX = (40, 9)
LEFT_FOOT, RIGHT_FOOT = (12, 151), (104, 88)
# the lookout's walk row (screen row 96) and the planks' ends (offsets 60 and 108): from clear of the
# stage that comes up on the left to over the causeway's pier
DECK, PLANKS = 48, (64, 112)
# where the counterweight's sling is knotted, clear under the crossbar's end
KNOT = 56


def leg_x(foot, y):
    (x0, y0), (x1, y1) = foot, APEX

    return round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))


def pulley(pixels):
    """A wooden block under the lashing, its sheave and pin, the stage's rope leaving its foot."""
    x, top = APEX[0] - 3, APEX[1] + 3
    for row in range(8):
        for i in range(7):
            edge = i in (0, 6) or row in (0, 7)
            tone = 6 if i == 0 else 0 if edge else 2
            dot(pixels, x + i, top + row, TIMBER[tone])
    for row, i in ((2, 3), (3, 2), (3, 4), (4, 3), (3, 3)):
        dot(pixels, x + i, top + row, HEMP[4] if (row, i) == (3, 3) else TIMBER[1])


def basket(pixels, frame):
    """The counterweight: a woven basket of laterite stones on the hauling rope, swinging a little."""
    swing = (0, 1, 1, 0)[frame]
    rope(pixels, (APEX[0] - 3, APEX[1] + 10), (23 + swing, KNOT), dim=1)
    rope(pixels, (23 + swing, KNOT), (18 + swing, KNOT + 5), dim=1)
    rope(pixels, (23 + swing, KNOT), (28 + swing, KNOT + 5), dim=1)
    left, top = 16 + swing, KNOT + 6
    stones = ((2, -2, 3, '#7a4434'), (5, -3, 3, '#96583e'), (8, -2, 2, '#5e2e28'), (10, -1, 2, '#84503a'))
    for x, y, wide, colour in stones:
        for dx in range(wide):
            for dy in (0, 1):
                tone = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))
                dot(pixels, left + x + dx, top + y + dy, tone if dy or dx else (236, 170, 110))
    for row in range(10):
        inset = 0 if row < 7 else row - 6
        for i in range(inset, 14 - inset):
            weave = (i + row * 2) % 4
            tone = 4 if i == inset else 2 if weave == 0 else 1 if weave < 3 else 0
            dot(pixels, left + i, top + row, HEMP[tone])


def lookout(pixels):
    """The crossbar lashed over both legs and out past the right one, held up at its end by a stay from
    the apex and a strut off the leg; the planks on it."""
    left_leg, right_leg = leg_x(LEFT_FOOT, DECK + 3), leg_x(RIGHT_FOOT, DECK + 3)
    end = PLANKS[1] - 4
    rope(pixels, (APEX[0] + 4, APEX[1] - 1), (end, DECK + 1), dim=1)
    strut(pixels, (leg_x(RIGHT_FOOT, DECK + 24) + 1, DECK + 24), (end - 10, DECK + 7))
    level_pole(pixels, left_leg - 4, end, DECK + 4, thick=4, tones=(5, 2, 1, 0))
    boards(pixels, *PLANKS, DECK, seed=5)
    lashing(pixels, end - 2, DECK + 3, 5, 5, dim=1)
    gear(pixels)
    for x in (left_leg, right_leg):
        lashing(pixels, x, DECK + 5, 6, 6, dim=1)


def strut(pixels, foot, top):
    """A thin pole propping the crossbar from under, the light behind it."""
    (x0, y0), (x1, y1) = foot, top
    steps = (y0 - y1) * 2
    for step in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * step / steps), round(y0 + (y1 - y0) * step / steps)
        for i, tone in enumerate((5, 2, 1)):
            dot(pixels, x + i, y, TIMBER[tone])


def gear(pixels):
    """What the raiders left up there: a rolled reed mat and a water jar."""
    mat = hexed('#5a4a2c', '#8a7440', '#b89a58', '#e0c27a')
    for i in range(11):
        for row in range(4):
            tone = 3 if row == 0 else 2 if row == 1 and i % 3 else 1 if row < 3 else 0
            dot(pixels, 67 + i, DECK - 4 + row, mat[tone])
    for row, (left, wide) in enumerate(((1, 3), (0, 5), (0, 5), (0, 5), (1, 3))):
        for i in range(wide):
            tone = 4 if i == 0 else 3 if i < 3 else 1
            dot(pixels, 86 + left + i, DECK - 5 + row, hexed('#3a2018', '#6a3424', '#94503a', '#b86a48', '#e09a68')[tone])


def coil(pixels, x, y):
    """A coil of spare rope hung on a peg of the right leg."""
    for size in (3.2, 4.2):
        for angle in np.linspace(0, 2 * np.pi, 30, endpoint=False):
            cx, cy = round(x + size * 0.8 * np.cos(angle)), round(y + 5 + size * np.sin(angle))
            dot(pixels, cx, cy, HEMP[4 if np.cos(angle) < -0.3 else 3 if size > 4 else 1])
    for row in range(2):
        dot(pixels, x, y + row, TIMBER[2])


def footing(pixels):
    """A flat stone under the left leg in the water, wedges under the right leg on the lintel."""
    for row in range(3):
        for i in range(-5, 7):
            dot(pixels, LEFT_FOOT[0] + i, LEFT_FOOT[1] - 2 + row, TIMBER[3 if row == 0 else 1])
    for i, height in enumerate((1, 2, 2, 1)):
        for row in range(height):
            dot(pixels, RIGHT_FOOT[0] - 2 + i, RIGHT_FOOT[1] - row, TIMBER[4 if row else 2])


def frame_of(frame):
    pixels = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    basket(pixels, frame)
    upright_pole(pixels, LEFT_FOOT, (APEX[0] + 2, 0), wide=5, seed=5, body=BACKLIT)
    upright_pole(pixels, RIGHT_FOOT, (APEX[0] - 5, 1), wide=5, seed=9, body=BACKLIT)
    lashing(pixels, APEX[0], APEX[1], 7, 6, dim=1)
    pulley(pixels)
    lookout(pixels)
    coil(pixels, leg_x(RIGHT_FOOT, 36) + 3, 36)
    footing(pixels)
    flutter(pixels, (APEX[0] + 3, APEX[1] - 2), frame)

    return Image.fromarray(pixels)


def shears():
    return {f'court-shears-{frame}': frame_of(frame) for frame in range(FRAMES)}
