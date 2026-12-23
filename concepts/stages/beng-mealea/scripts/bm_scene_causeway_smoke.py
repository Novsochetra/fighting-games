"""The smoke of the camp's fire (`fx/moat-smoke-0..7`): one plume out of the pot's mouth. It widens as it climbs,
swells out on one side and then on the other, leans off with the wind, and in its last third comes apart in puffs that
thin out grain by grain, so it ends nowhere in a line. Its swellings climb by one place in a turn, so it goes on for ever."""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_kit_matter import ramp

FRAMES = 8
WIDE, TALL = 76, 118
# the pot's mouth on the picture, how far up and with the wind it goes
MOUTH, CLIMB, BLOWN = (17, 113), 108, 40
# its body in the morning's light, and the side that is turned from it
BODY, SHADE = ramp('#f5f3dd', '#bcd5ca')
SOLID = 235
# how many swellings are on their way up each side, and how far behind the left ones the right ones are
SWELLINGS, LATE = 6.5, 0.55
# from here on it comes apart, and by when it is gone
PARTS, GONE = 0.52, 0.98


def swelling(share, turn):
    """How far through the swelling at its height a row lies, 0 at its foot and 1 at its head; they grow as they climb."""
    return (share ** 0.62 * SWELLINGS - turn) % 1


def round_of(part):
    return np.sqrt(np.clip(1 - (2 * part - 1) ** 2, 0, 1))


def middle(share, turn):
    wave = np.sin(2 * np.pi * (share * 1.3 - turn)) * share * 2.6

    return MOUTH[0] + BLOWN * share ** 1.9 + np.sin(share * 5) * 2 + wave


def smoke(frame):
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    turn, grain = frame / FRAMES, threshold(TALL, WIDE)
    x = np.arange(WIDE)
    for up in range(CLIMB):
        share, y = up / CLIMB, MOUTH[1] - up
        left, right = swelling(share, turn), swelling(share, turn + LATE)
        stem = np.interp(share, (0, 0.1, 0.5, 1), (1.3, 1.8, 3.6, 3))
        lobe = np.interp(share, (0, 0.12, 0.55, 0.85, 1), (0.6, 1.4, 5, 5, 3))
        at = middle(share, turn)
        west, east = at - stem - lobe * round_of(left), at + stem + lobe * round_of(right)
        across = (x - west) / max(1, east - west)
        there = np.clip((GONE - share) / (GONE - PARTS), 0, 1)
        # high up the air gets in between two swellings first
        thin = there * (0.45 + 0.75 * np.where(across < 0.5, round_of(left), round_of(right))) if share > PARTS else 1.0
        on = (across >= 0) & (across <= 1) & (grain[y] < thin)
        # the shade runs down the side away from the sun and in under each swelling
        dark = across > 0.74 - 0.2 * (right < 0.32) + 0.12 * (right > 0.7)
        dark |= (left < 0.22) & (across < 0.52 - left * 1.6)
        out[y, on, :3], out[y, on, 3] = np.where(dark[on, None], SHADE, BODY), SOLID

    return Image.fromarray(out)
