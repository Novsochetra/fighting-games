"""What the two pedestals stand on: a pier of laterite each, open gold water round them and between
them, their picture torn in it; and the causeway's back edge, which that water comes up to: a low
broken coping with a line of warm shade along it."""
import random

import numpy as np

from pd_hill_kit import picture_of, rgba
from pd_kit_atlas import lay
from pd_kit_court import LATERITE, MOSS
from pd_kit_matter import calmed, paint
from pd_zone_court_blocks import fallen_stone
from pd_zone_court_ink import dot, hexed
from pd_zone_court_stone import blank, mossed

# the pier's two courses, and how far the lower one runs out past the pedestal
UPPER, LOWER = 5, 4
PIER = UPPER + LOWER
OUT = 5
LINE = (246, 224, 170)
GOLD = np.array((226, 190, 122))
# the stone's wet foot between the glints of the water's line, and how much darker its picture is than itself
WET = (124, 94, 70)
DEEP = 0.74
# rows of what stands over the water to a row of its picture
SQUASH = 2.6
COPING = hexed('#4c3a35', '#6d5647', '#93775a', '#c4a06c')
SHADE = hexed('#7d6440', '#97794a', '#b18f58')
TUFT = hexed('#3c4722', '#5e6a30', '#8c8f44')


def pier(wide, seed):
    """One course of laterite on a wider one, which the water has kept dark; a corner of it gone."""
    rng = random.Random(seed)
    tones = blank(wide, PIER)
    for first, tall, inset, base in ((UPPER, LOWER, 0, 2.2), (0, UPPER, 3, 3.3)):
        x = inset
        while x < wide - inset:
            run = min(rng.randint(10, 17), wide - inset - x)
            if wide - inset - x - run < 6:
                run = wide - inset - x
            fallen_stone(tones, (x, first, x + run, first + tall), base + rng.uniform(-0.3, 0.3), rng)
            x += run
    # it goes on down under the water, so no edge ends it there
    tones[-2:] = tones[-3]
    # the joints are cut into the stone behind, never through it
    core = np.isnan(tones)
    core[:1], core[:, :4], core[:, -4:] = False, False, False
    tones[core] = 1.2
    green = paint(mossed(tones, seed, 0.5, 4), MOSS)

    return lay(paint(calmed(tones), LATERITE), green)


def picture_in_water(pixels, line, last, spans, seed):
    """Under each pier what stands on it, turned over and torn: solid by its foot, strokes farther on."""
    rng = random.Random(seed)
    source = pixels.copy()
    for left, right in spans:
        for row in range(line, last):
            down = row - line
            from_row = line - 1 - round(down * SQUASH)
            x = left - rng.randint(0, 3)
            while x < right:
                run = rng.randint(3, 8)
                here = slice(max(x, left), min(x + run, right))
                tone = source[from_row, here]
                if rng.random() < 1.05 - down * 0.06 and tone[:, 3].all():
                    share = 0.06 + 0.04 * down
                    pixels[row, here, :3] = np.median(tone[:, :3], axis=0) * DEEP * (1 - share) + GOLD * share
                    pixels[row, here, 3] = 255
                x += run
        met(pixels, line, (left, right), rng)


def wetted(pixels, line, spans, seed):
    """The stone is dark for the three rows the ripples reach, its upper edge ragged."""
    rng = random.Random(seed)
    for left, right in spans:
        x = left
        while x < right:
            run = min(rng.randint(3, 9), right - x)
            up = rng.choice((2, 3, 3, 4))
            pixels[line - up:line, x:x + run, :3] *= np.linspace(0.9, 0.72, up)[:, None, None]
            x += run


def met(pixels, line, span, rng):
    """Where the stone goes in: the water's line, pale and broken by the ripples into short lengths, a
    little of it lying off either corner."""
    left, right = span
    x = left - 5
    while x < right + 5:
        run = rng.randint(4, 11)
        pixels[line, x:min(x + run, right + 5)] = (*LINE, 255)
        gap = rng.randint(1, 3)
        dark = slice(max(left, x + run), min(right, x + run + gap))
        pixels[line, dark] = (*WET, 255)
        x += run + gap


def shimmer(pixels, span, rows, seed):
    """The kerb's own shade on the water right at its back, in a few lying strokes."""
    rng = random.Random(seed)
    for row, share in rows:
        x = span[0] - rng.randint(0, 6)
        while x < span[1]:
            run = rng.randint(4, 13)
            here = slice(max(x, span[0]), min(x + run, span[1]))
            if rng.random() < share:
                pixels[row, here] = (*SHADE[rng.choice((0, 1, 1, 2))], 255)
            x += run + rng.randint(1, 4)


def coping(pixels, span, walk, seed):
    """Low worn stones along the paving's back edge, two rows of them or three, here and there one
    gone; and all along under them the shade the paving starts from."""
    rng = random.Random(seed)
    x = span[0]
    while x < span[1]:
        run = min(rng.randint(8, 19), span[1] - x)
        tall = rng.choice((2, 2, 3, 3, 1, 0))
        for i in range(run):
            for up in range(1, tall + 1):
                edge = i == 0 and up == tall
                tone = 3 if up == tall and not edge else 2 if i == 0 else 1 if i < run - 1 else 0
                if i < run - 1 or up < tall:
                    dot(pixels, x + i, walk - up, COPING[tone])
            if tall < 2:
                dot(pixels, x + i, walk - 1, COPING[0 if tall == 0 else 1])
        x += run
    for root in rng.sample(range(span[0] + 6, span[1] - 6), 5):
        for i, tall in enumerate((2, 4, 3)):
            for up in range(tall):
                dot(pixels, root + i, walk - 1 - up, TUFT[2 if up == tall - 1 else i % 2])


def in_the_water(whole, line, piers, floor):
    """Everything under the piers' foot. `floor`: [left, right, walk row] of the
    paving and of what stands higher."""
    pixels = rgba(whole)
    pixels[line:] = 0
    paving, *higher = floor
    wetted(pixels, line, piers, 12)
    picture_in_water(pixels, line, paving[2], piers, 9)
    shimmer(pixels, paving[:2], ((paving[2] - 5, 0.3), (paving[2] - 4, 0.6), (paving[2] - 3, 0.85)), 21)
    coping(pixels, paving[:2], paving[2], 34)
    for left, right, walk in higher:
        shimmer(pixels, (left, right), ((walk - 4, 0.25), (walk - 3, 0.5), (walk - 2, 0.8)), 22)
        pixels[walk - 1, left:right] = (*COPING[1], 255)

    return picture_of(pixels)
