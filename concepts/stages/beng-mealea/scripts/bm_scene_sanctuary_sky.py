"""The blue hour over the court out of the painted sky: the sky a good deal later than it was painted,
its moon where the trees leave it to be seen, and its clouds on a strip of their own that drifts."""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_glow import threshold
from bm_kit_matter import noise, ramp

WIDE, TALL = 504, 216
# the sky's colours from its top to the last of the day along the ground, and the rows they are reached on
HOURS = ramp('#10334f', '#143f5c', '#1a5070', '#266684', '#417f90', '#6b958f', '#a0a388', '#cfa680', '#e6a673', '#efb27c')
AT = np.array([0, 30, 56, 78, 94, 104, 112, 119, 127, 142])
# what lies before a thing far off is the hollow's own cool air, and none of that glow
AIR = ramp('#10334f', '#143f5c', '#1a5070', '#266684', '#398089', '#529489', '#70a78f')
AIR_AT = np.array([0, 30, 56, 78, 96, 111, 124])
MIST = np.array([92, 158, 158.])
# far trees, the farther ones first
WOODS = {(161, 200, 175): (112, 150, 146), (136, 179, 182): (66, 126, 140)}
# their backs, their bellies, and the day still under them
CLOUDS = ramp('#2c6480', '#4b8593', '#d3a582')
MOON_WAS, MOON_AT = (108, 30, 145, 68), (224, 30)
MOONLIGHT = {(164, 203, 185): (176, 214, 186), (215, 222, 189): (240, 244, 208)}


def painted():
    return np.asarray(snapped('sky-heap', width=WIDE, keyed=False).convert('RGB'))[:TALL].astype(float)


def nearest(pixels, colours):
    """Each pixel in the colour its own nearest one of `colours` stands for."""
    was, becomes = np.array(list(colours), float), np.array(list(colours.values()), float)

    return becomes[((pixels[..., None, :] - was) ** 2).sum(-1).argmin(-1)]


def evening():
    """The air of the hollow on every row, with no weave: what a thing far off goes to."""
    rows = np.arange(TALL)

    return np.stack([np.interp(rows, AIR_AT, AIR[:, i]) for i in range(3)], -1)


# how many steps there are from one of the sky's colours to the next, so no edge of one is seen
BETWEEN = 3


def hours():
    """The bare sky: each colour lies flat, and only on the rows where two of them meet are they woven."""
    places = np.linspace(0, len(HOURS) - 1, (len(HOURS) - 1) * BETWEEN + 1)
    colours = np.stack([np.interp(places, np.arange(len(HOURS)), HOURS[:, i]) for i in range(3)], -1)
    # no two of them meet along a ruled line, but in long flat lengths a row or two apart
    rows = np.arange(TALL)[:, None] + np.round(noise((WIDE, TALL), (46, 7), 21) * 2.4)
    step = lambda down: np.floor(np.interp(rows + down, AT, np.arange(len(AT))) * BETWEEN).astype(int)
    here, under = step(0), step(1)
    x, y = np.meshgrid(np.arange(WIDE), np.arange(TALL))
    # a row of one pixel in two where they meet, and one in four over that
    woven = (under > here) & ((x + y) % 2 == 0) | (step(2) > here) & ((x + 2 * (y % 2)) % 4 == 0)

    return colours[np.minimum(here + woven, len(colours) - 1)]


def apart(pixels, rows, least):
    """What is painted on the sky in those rows: whatever is unlike the row's own colour."""
    own = np.median(pixels, axis=1, keepdims=True)
    out = np.abs(pixels - own).sum(-1) > least
    out[:rows[0]], out[rows[1]:] = False, False

    return out


def woods_mask(pixels):
    """Nearer in colour to one of the two rows of trees than to the bare sky of its own row."""
    rows = np.arange(TALL)[:, None]
    # the brightest of a row is its sky, down to where no sky is left
    bare = np.sort(pixels, axis=1)[:, -30:].mean(1, keepdims=True)
    away = lambda colour: np.abs(pixels - np.asarray(colour, float)).sum(-1)
    out = (np.minimum.reduce([away(colour) for colour in WOODS]) < away(bare)) & (rows > 134)
    out[166:] = True

    return out


def moon(pixels):
    left, top, right, bottom = MOON_WAS
    part = pixels[top:bottom, left:right]
    lit = part.sum(-1) > 430
    out = np.zeros((*lit.shape, 4), np.uint8)
    out[lit, :3] = nearest(part[lit], MOONLIGHT)
    out[lit, 3] = 255

    return Image.fromarray(out)


def sky(moon_at=MOON_AT):
    pixels = painted()
    out = hours()
    woods = woods_mask(pixels)
    out[woods] = nearest(pixels[woods], WOODS)
    # their foot stands in the mist of the hollow
    rows = np.arange(TALL)[:, None]
    deep = np.clip((rows - 158) / 14, 0, 1)
    misty = (threshold(TALL, WIDE) < deep) & woods
    out[misty] = MIST
    image = Image.fromarray(out.round().astype(np.uint8)).convert('RGBA')
    image.alpha_composite(moon(pixels), moon_at)

    return image


def bar(out, middle, row, long, seed):
    """One cloud: a long low lens, stepped at both ends, dark along its back; what light is left finds two or three
    short lengths of its lower edge and never a whole line."""
    random = np.random.default_rng(seed)
    lean = random.uniform(-0.2, 0.2) * long
    rows = 9 if long > 80 else 7
    for i in range(rows):
        share = (i + 0.5) / rows
        half = long / 2 * np.sqrt(1 - (2 * share - 1) ** 2 * 0.98) * (0.62 + 0.38 * share)
        centre = middle + lean * (1 - share)
        left, right = (round(centre + way * half + random.integers(-3, 4)) for way in (-1, 1))
        tone = 0 if share < 0.45 else 1
        out[row + i, np.arange(left, right) % WIDE] = tone
        # where the back is thin the lower tone shows through, and the other way about
        for at in random.integers(left, max(left + 1, right - 8), 3):
            out[row + i, np.arange(at, at + random.integers(4, 11)) % WIDE] = 1 - tone if 0.3 < share < 0.6 else tone

        # a loose dash off either end
        for way, end in ((-1, left), (1, right)):
            if i % 3 == 1:
                gap, dash = random.integers(2, 5), random.integers(3, 8)
                out[row + i, (end + way * (gap + np.arange(dash))) % WIDE] = tone

    for at in random.uniform(-0.36, 0.26, 3):
        first = round(middle + at * long)
        out[row + rows - 1 - random.integers(0, 2), np.arange(first, first + random.integers(5, 12)) % WIDE] = 2


# (middle, row, length) round the strip, which comes back to its own beginning
BARS = ((40, 98, 96), (118, 108, 62), (182, 90, 54), (262, 104, 110), (330, 94, 60), (398, 110, 84), (462, 88, 70))


def clouds():
    """Their colours are the evening's own a little farther on, so no line of one is brighter than the moon."""
    tones = np.full((TALL, WIDE), -1)
    for i, (middle, row, long) in enumerate(BARS):
        bar(tones, middle, row, long, i + 3)

    out = np.zeros((TALL, WIDE, 4), np.uint8)
    shown = tones >= 0
    out[shown, :3] = CLOUDS[tones[shown]]
    out[shown, 3] = 255

    return Image.fromarray(out)
