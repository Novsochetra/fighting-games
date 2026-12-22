"""The watch hut's roof over its bamboo stage, drawn at the game's own pixel: a ridge of bundled
straw, three courses of thatch laid one over the other, each ending in crisp straw, an eave pole,
and four bamboo posts that stand on the stage's deck. Seen flat from the side."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_kit_matter import paint, ramp
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_warm import skylit

THATCH = ramp('#2e2822', '#4a4034', '#665846', '#847256', '#a08c68', '#bca882', '#d8c6a0')
POLE = [BAMBOO[letter] for letter in 'ihmsi']
BACK_POLE = [BAMBOO['i'], THATCH[2], THATCH[1], BAMBOO['i']]
TIE = (THATCH[1], (150, 122, 80))

WIDTH, HEIGHT = 78, 59
RIDGE, EAVE = (0, 5), 22
# each course: its top row, its last row before the straw ends
COURSES = ((4, 10), (9, 15), (14, 20))


def ends_at(row):
    """The roof's two sloped ends: from the ridge's ends in to the eave's, a pixel out every row."""
    inset = round(14 - (row - RIDGE[0]) * 14 / (COURSES[-1][1] - RIDGE[0]))

    return max(inset, 0), WIDTH - 1 - max(inset, 0)


def bundles(random):
    """Across the roof, where each bundle of straw lies: -1 on its lit left side to 1 on its right."""
    across, x = np.zeros(WIDTH), 0
    while x < WIDTH:
        wide = int(random.integers(4, 7))
        across[x:x + wide] = np.linspace(-1, 1, wide)[:WIDTH - x]
        x += wide

    return across


def course(tones, top, foot, seed):
    """One course: bundles of upright straw, round in the light from the left, dark at the head where
    the course above shades it, the foot cut ragged in straw ends of one to four pixels."""
    random = np.random.default_rng(seed)
    across = bundles(random)
    streak = random.normal(0, 0.25, (HEIGHT, WIDTH))
    reach = foot + random.choice((1, 1, 2, 2, 3, 4), WIDTH) - (np.abs(across) > 0.9)
    wet = 0.25 * (top - COURSES[1][0])
    for row in range(top, foot + 5):
        left, right = ends_at(min(row, foot))
        for x in range(left, right + 1):
            if row > reach[x]:
                continue

            lit = 0.6 - 1.2 * x / WIDTH - 0.7 * across[x]
            head = max(0, 5 - (row - top)) * 0.75
            tone = 4.1 + lit - head - wet + streak[row, x] * (row - top > 2)
            if row > foot:
                tone = 5.3 - 0.4 * (x % 2) if row == reach[x] else 4.3 + lit - wet
            tones[row, x] = tone
        if row <= foot:
            tones[row, left], tones[row, right] = 1.6, 0.6

    return tones


def thatch():
    tones = np.full((HEIGHT, WIDTH), np.nan)
    for seed, (top, foot) in reversed(list(enumerate(COURSES))):
        tones = course(tones, top, foot, 40 + seed)
    for row in range(RIDGE[0], RIDGE[1] + 1):
        left, right = ends_at(row)
        round_off = 1 if row in RIDGE else 0
        for x in range(left + 1 + round_off, right - round_off):
            tones[row, x] = (5.4, 5.6, 4.8, 4.0, 3.0, 1.8)[row - RIDGE[0]] - 0.5 * x / WIDTH
    left, right = ends_at(RIDGE[0])
    for x in range(left + 7, right - 5, 11):
        tones[RIDGE[0] + 1:RIDGE[1], x] = 1.2

    return paint(tones, THATCH)


def post(out, left, colours, top=EAVE):
    """A bamboo post from under the eave to the deck, a node every eleven pixels, lashed at its head."""
    for row in range(top, HEIGHT):
        out[row, left:left + len(colours)] = [(*colour, 255) for colour in colours]
        if (row - top) % 11 == 7 and len(colours) > 4:
            out[row, left + 1:left + 4] = (*BAMBOO['d'], 255)
            out[row - 1, left + 1:left + 4] = (*BAMBOO['h'], 255)
    out[top + 1:top + 3, left:left + len(colours)] = (*TIE[0], 255)
    out[top + 2, left + 1:left + len(colours) - 1] = (*TIE[1], 255)

    return out


def eave_pole(out):
    for x in range(4, WIDTH - 4):
        out[EAVE - 1, x] = (*BAMBOO['h' if x < 40 else 'm'], 255)
        out[EAVE, x] = (*BAMBOO['s'], 255)
        out[EAVE + 1, x] = (*BAMBOO['i'], 255)

    return out


def watch_roof():
    """78 across, laid on the stage's middle: its front posts stand 28 to each side of it."""
    out = blank(WIDTH, HEIGHT)
    for left in (17, WIDTH - 21):
        post(out, left, BACK_POLE)
    out = eave_pole(out)
    for left in (9, WIDTH - 14):
        post(out, left, POLE, EAVE - 1)
    roof = thatch()
    np.copyto(out, roof, where=roof[..., 3:] > 0)

    return skylit(picture(out), 0.4)
