"""Masonry of the Dry Baray's hollows, stone by stone: old laterite courses, the stepped vaults of their
openings, and what is seen through them (a passage that ends in daylight, a wall, or nothing at all), with jade water on its
floor. All in whole pixels; the light comes from the upper left.
"""
import numpy as np
from PIL import Image

from bc_dress_morning_tools import tamed
from bc_fit import folded

JOINT = (52, 32, 32)
LATERITE = [(74, 38, 32), (104, 50, 36), (134, 64, 40), (164, 84, 50), (196, 112, 66)]
SANDSTONE = [(70, 58, 48), (112, 94, 70), (150, 128, 92), (184, 160, 114), (216, 194, 144)]
JADE = [(26, 66, 66), (44, 104, 98), (82, 150, 136), (150, 204, 180), (226, 242, 212)]
MOSS = [(66, 72, 40), (104, 108, 52), (150, 146, 72)]


def sheet(width, height):
    return np.zeros((height, width, 4), np.uint8)


def painted(pixels, where, colour):
    pixels[where] = (*colour, 255)


def shade_of(ramp, tone):
    return ramp[int(np.clip(tone, 0, len(ramp) - 1))]


def stone(pixels, box, ramp, tone, mask=None):
    """One block: a dark joint to its right and foot, its upper left edge lit, its corners worn off."""
    left, top, right, bottom = box
    height, width = pixels.shape[:2]
    for y in range(max(0, top), min(bottom, height)):
        for x in range(max(0, left), min(right, width)):
            if mask is not None and not mask[y, x]:
                continue

            joint = x == right - 1 or y == bottom - 1
            corner = (x in (left, right - 2)) and (y in (top, bottom - 2))
            lit = (y == top or x == left) and not corner
            low = y == bottom - 2 or x == right - 2
            colour = JOINT if joint or corner else shade_of(ramp, tone + lit - low)
            pixels[y, x] = (*colour, 255)


def pitted(pixels, box, ramp, tone, chance):
    """Laterite is full of small holes, each dark with a lit lower lip."""
    left, top, right, bottom = box
    for _ in range(max(1, (right - left) * (bottom - top) // 34)):
        x, y = int(chance.integers(left + 2, max(left + 3, right - 2))), int(chance.integers(top + 2, max(top + 3, bottom - 3)))
        if 0 <= y < pixels.shape[0] - 1 and 0 <= x < pixels.shape[1] and pixels[y, x, 3]:
            pixels[y, x] = (*shade_of(ramp, tone - 2), 255)
            pixels[y + 1, x] = (*shade_of(ramp, tone + 1), 255)


def courses(size, seed, tones=(1, 3), ramp=LATERITE, tall=(8, 12), wide=(13, 25)):
    """A wall of broken courses: no two blocks of one width side by side, no joint over a joint."""
    width, height = size
    pixels, chance = sheet(width, height), np.random.default_rng(seed)
    pixels[...] = (*JOINT, 255)
    y, shift = height, 0
    while y > 0:
        deep = int(chance.integers(*tall))
        x = -int(chance.integers(0, wide[0])) - shift
        while x < width:
            across = int(chance.integers(*wide))
            tone = int(chance.integers(tones[0], tones[1] + 1))
            box = (x, y - deep, x + across, y)
            stone(pixels, box, ramp, tone)
            pitted(pixels, box, ramp, tone, chance)
            x += across

        y -= deep
        shift = (shift + 5) % 9

    return pixels


def corbel(size, arch, course=6):
    """The opening of a Khmer vault: upright jambs to `spring`, then course over course steps in until one flat
    stone closes it at `crown`. Rows are counted from the foot; True is open."""
    middle, half, spring, crown = arch
    width, height = size
    rows, columns = np.mgrid[:height, :width].astype(float)
    up = height - 1 - rows
    step = np.floor(np.clip(up - spring, 0, None) / course) * course
    share = np.clip((step + (up >= spring) * course * 0.7) / max(1, crown - spring), 0, 1)
    reach = half * (1 - 0.78 * share ** 1.5)

    return (np.abs(columns + 0.5 - middle) <= reach) & (up < crown)


def jambs(pixels, arch, seed, ramp=SANDSTONE, tones=(1, 3), course=6, long=(10, 17)):
    """The dressed stones that make the vault: one a course on either side, and the flat one over the crown."""
    middle, half, spring, crown = arch
    height, width = pixels.shape[:2]
    chance = np.random.default_rng(seed)
    is_open = corbel((width, height), arch, course)
    feet = list(range(spring % course - course, crown, course))
    for foot in feet:
        row = height - 1 - max(foot, 0)
        inside = np.nonzero(is_open[max(0, row - 1)])[0]
        if not len(inside):
            continue

        top = max(0, height - foot - course)
        for left, right, dark in ((inside[0] - int(chance.integers(*long)), inside[0], 0),
                                  (inside[-1] + 1, inside[-1] + 1 + int(chance.integers(*long)), 1)):
            stone(pixels, (left, top, right, height - foot), ramp, int(chance.integers(tones[0], tones[1] + 1)) - dark)

    cap = np.nonzero(is_open[height - crown])[0]
    stone(pixels, (cap[0] - 9, height - crown - 7, cap[-1] + 10, height - crown), ramp, tones[1])

    return is_open


def moss_on(pixels, seed, share=0.4):
    """Moss sits on what looks up, thicker where it is let."""
    chance = np.random.default_rng(seed)
    solid = pixels[..., 3] > 0
    top = solid & ~np.vstack([np.zeros((1, solid.shape[1]), bool), solid[:-1]])
    for y, x in np.argwhere(top):
        if chance.random() < share:
            for i in range(int(chance.integers(1, 4))):
                if y + i < pixels.shape[0] and solid[y + i, x]:
                    pixels[y + i, x] = (*MOSS[max(0, 2 - i)], 255)


def picture(pixels, colours=28):
    """A wall at the back of a hollow is scenery: more colours than a thing that stands about."""
    return tamed(folded(Image.fromarray(pixels, 'RGBA'), colours))


def moving(frames, colours=28):
    """The frames of one thing held to one set of colours, so that only what moves differs between them."""
    tall = frames[0].shape[0]
    whole = picture(np.concatenate(frames), colours)

    return [whole.crop((0, i * tall, whole.width, (i + 1) * tall)) for i in range(len(frames))]
