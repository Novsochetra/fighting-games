"""What the temple stands on, as the rides pass it: its flagstones' footing, its brick, the laterite
under it and the earth the raiders have shored, each band cut from `sp-shaft-dig-r2b` on the painting's
own pixels and laid course by course, no two courses alike, with one niche, the figs' roots and the
raiders' lamp galleries set where they are wanted.
"""
import numpy as np
from PIL import Image

import sp_art as art

SHEET = 'sp-shaft-dig-r2b'
WIDTH = 384
# rows of the snapped painting: each band's courses, and the columns clear of its shaded right side
STONE = [(10, 22), (22, 41), (41, 60)]
BRICK = [(60, 66), (66, 73), (103, 111)]
LATERITE = [(112, 130), (130, 148), (148, 166)]
CLEAN = 120
NICHE = (52, 72, 83, 101)
SHORED = (166, 232)
# columns: an earth bay between two posts, and the lamp gallery between two
BAY, GALLERY = (0, 47), (39, 95)
# the shade in the ground is blue-teal, never grey
SHADE = np.array((22, 42, 52), float)

_sheet = None


def sheet():
    global _sheet
    if _sheet is None:
        _sheet = art.snapped(SHEET)[0]

    return _sheet


def cut(columns, rows):
    return sheet()[rows[0]:rows[1], columns[0]:columns[1]].copy()


def turned(strip, rng):
    # a course wraps where its two ends differ least, and starts anywhere along itself
    best = min(range(84, strip.shape[1]), key=lambda end: np.abs(strip[:, 0].astype(int) - strip[:, end - 1]).sum())
    loop = strip[:, :best]
    laid = np.concatenate([loop] * (WIDTH // best + 2), axis=1)
    start = int(rng.integers(best))

    return laid[:, start:start + WIDTH]


def coursed(bands, height, seed):
    rng = np.random.default_rng(seed)
    rows, last = [], -1
    while sum(len(row) for row in rows) < height:
        pick = int(rng.integers(len(bands)))
        pick = (pick + 1) % len(bands) if pick == last else pick
        rows.append(turned(cut((0, CLEAN), bands[pick]), rng))
        last = pick

    return np.concatenate(rows)[:height]


def shored(height, storeys, shift=0):
    # bays of shored earth, storey on storey; each spells its own from the left, b a bay, g a gallery.
    # Also the middle of every lamp in them
    tall = SHORED[1] - SHORED[0]
    out = np.zeros((len(storeys) * tall, WIDTH, 3), np.uint8)
    lamps = []
    for storey, spelled in enumerate(storeys):
        x = -(shift + storey * 23) % 39 - 39
        for letter in spelled:
            piece = cut(GALLERY if letter == 'g' else BAY, SHORED)
            left, right = max(0, x), min(WIDTH, x + piece.shape[1])
            if right > left:
                out[storey * tall:(storey + 1) * tall, left:right] = piece[:, left - x:right - x]

            if letter == 'g' and 0 < x + 28 < WIDTH:
                lamps.append((x + 28, storey * tall + 28))

            x += piece.shape[1] - 8

    return out[:height], [lamp for lamp in lamps if lamp[1] < height]


def in_shade(values, light, sat=0.78, lamps=()):
    # darker toward the ground's own teal, `light` a number or a map; round a lamp the wall is lit
    values = values.astype(float)
    grey = values.mean(axis=2, keepdims=True)
    calm = grey + (values - grey) * sat
    share = np.broadcast_to(np.asarray(light, float), values.shape[:2]).copy()
    down, across = np.mgrid[:values.shape[0], :values.shape[1]]
    for x, y in lamps:
        far = np.hypot(across - x, down - y)
        share = np.maximum(share, np.select([far < 9, far < 16, far < 24], [1.0, 0.86, 0.72], 0))

    return SHADE * (1 - share[..., None]) + calm * share[..., None]


def shade_map(height, *, middle, reach=210, top=0.7, foot=0.5, edge=0.55):
    # lit round the column the hero rides in, falling off to the sides
    across = 1 - (1 - edge) * np.clip(np.abs(np.arange(WIDTH) - middle) / reach, 0, 1) ** 1.4

    return np.linspace(top, foot, height)[:, None] * across[None]


def opaque(values):
    whole = np.clip(np.rint(values), 0, 255).astype(np.uint8)

    return Image.fromarray(np.dstack([whole, np.full(whole.shape[:2], 255, np.uint8)]), 'RGBA')


def niche(light=0.8):
    # the leaf-carved stone in its niche, with somebody's candle before it
    values = in_shade(cut((NICHE[0], NICHE[2]), (NICHE[1], NICHE[3])), light)
    values[-5:-2, 14:16] = (250, 236, 200)
    values[-7:-5, 14:16] = (255, 190, 90)

    return opaque(values)


def pieces_of(name, share=0.05):
    return [picture for _, picture in art.pieces(art.keyed(name), join=1, share=share)]


def trunks(image, runs, light=0.62):
    # bare lengths of root running down the wall: (x of its foot end, the row it comes out at, its length)
    rng = np.random.default_rng(5)
    canvas = np.zeros((image.height, WIDTH, 4))
    for x, top, length in runs:
        shoot, aside = stem(length, rng), wander(length, rng, 5)
        aside = aside - aside[-1]
        rootlets(canvas, [(x + aside[i] + (0 if i % 2 else shoot.shape[1] - 2), top + i, -1 if i % 2 else 1) for i in range(24, length, 47)], rng)
        for i, row in enumerate(shoot):
            left = x + aside[i]
            canvas[top + i, left:left + len(row)] = np.where(row[:, 3:] > 0, row, canvas[top + i, left:left + len(row)])

    solid = canvas[..., 3] > 0
    canvas[solid, :3] = in_shade(canvas[..., :3], light, 0.7)[solid]
    image.alpha_composite(Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), 'RGBA'))

    return image


# the straight column among the root pieces, and the flames' own colours, too few for a palette to keep
STRAIGHT = 5
FLAME = [(255, 246, 214), (255, 206, 104), (240, 134, 48), (190, 70, 30)]


def folded(image, colours):
    return art.onto(image, np.vstack([art.palette_of([image], colours - len(FLAME)), FLAME]))


def folded_apart(image, seen):
    # the day's blues `seen` through a way and the earth's umbers round it, each to a palette of its own, or the
    # day turns grey
    values = np.asarray(image)
    inside, outside = values.copy(), values.copy()
    inside[~seen], outside[seen] = 0, 0
    whole = folded(Image.fromarray(outside, 'RGBA'), 48)
    whole.alpha_composite(folded(Image.fromarray(inside, 'RGBA'), 48))

    return whole


def wander(length, rng, reach):
    # how far aside each row of a root lies
    down = np.arange(length)
    phases = rng.uniform(0, 6.28, 2)

    return np.rint(reach * np.sin(down / 34 + phases[0]) + reach * 0.45 * np.sin(down / 13 + phases[1])).astype(int)


def stem(length, rng):
    column = np.asarray(pieces_of('sp-tile-fig-roots')[STRAIGHT]).astype(float)[4:44, 3:-3]
    turned_over = column[::-1]
    laid = np.concatenate([column if i % 2 else turned_over for i in range(length // 40 + 1)])[:length]
    keep = np.r_[0:6, 9:laid.shape[1] - 9, laid.shape[1] - 6:laid.shape[1]]

    return laid[:, keep]


def rootlets(canvas, starts, rng):
    # thin ones off the side of a trunk, feeling their way down the joints
    tones = [(206, 206, 186, 255), (146, 152, 134, 255), (60, 78, 78, 255)]
    for x, y, side in starts:
        long = int(rng.integers(26, 64))
        for i in range(long):
            thick = 2 if i < long * 0.6 else 1
            for j, tone in enumerate(tones[:thick] + tones[-1:]):
                spot = int(round(x)) + j
                if 0 <= spot < canvas.shape[1] and int(y) < canvas.shape[0]:
                    canvas[int(y), spot] = tone

            x += side * (1 if i < 10 else rng.choice([0, 0, 1])) * 0.9
            y += rng.choice([0, 1]) if i < 10 else 1


def rooted(image, places, light=0.7):
    # figs' roots down the wall from a joint: `places` are (which of sp-tile-fig-roots its foot is, x of
    # its trunk, the row it comes out at, how long its trunk is)
    rng = np.random.default_rng(1)
    roots = pieces_of('sp-tile-fig-roots')
    canvas = np.zeros((image.height, WIDTH, 4))
    for index, x, top, trunk in places:
        foot = np.asarray(roots[index]).astype(float)
        shoot = stem(trunk, rng)
        aside = wander(trunk, rng, 5)
        starts = [(x + aside[i] + (0 if i % 2 else shoot.shape[1] - 2), top + i, -1 if i % 2 else 1) for i in range(18, trunk, 37)]
        rootlets(canvas, starts, rng)
        for i, row in enumerate(shoot):
            left = x + aside[i]
            canvas[top + i, left:left + len(row)] = np.where(row[:, 3:] > 0, row, canvas[top + i, left:left + len(row)])

        crown = np.nonzero(foot[1, :, 3])[0]
        left = x + aside[-1] + shoot.shape[1] // 2 - int(crown.mean())
        for i, row in enumerate(foot):
            ends = slice(max(0, left), min(WIDTH, left + len(row)))
            part = row[ends.start - left:ends.stop - left]
            canvas[top + trunk + i, ends] = np.where(part[:, 3:] > 0, part, canvas[top + trunk + i, ends])

    solid = canvas[..., 3] > 0
    canvas[solid, :3] = in_shade(canvas[..., :3], light, 0.7)[solid]
    image.alpha_composite(Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), 'RGBA'))

    return image
