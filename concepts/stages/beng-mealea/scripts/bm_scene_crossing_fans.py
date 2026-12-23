"""One leaf of a sugar palm, as every such palm of the crossing has them, near and far."""
import numpy as np


def stroke(tones, start, end, bend, tone, thick=1):
    """From `start` to `end`, its end bent down by `bend` rows."""
    steps = np.linspace(0, 1, 30)
    for share in steps:
        x = start[0] + (end[0] - start[0]) * share
        y = start[1] + (end[1] - start[1]) * share + bend * share ** 2.4
        for side in range(thick if share < 0.7 else 1):
            row, column = round(y), round(x) + side
            if 0 <= row < tones.shape[0] and 0 <= column < tones.shape[1]:
                tones[row, column] = tone


def edged(tones, leaf):
    """`leaf` over what is there already, a thin dark all round where it crosses that."""
    inside = ~np.isnan(leaf)
    around = np.pad(inside, 1)
    beside = around[:-2, 1:-1] | around[2:, 1:-1] | around[1:-1, :-2] | around[1:-1, 2:]
    tones[beside & ~np.isnan(tones)] = 0
    tones[inside] = leaf[inside]


def fan(tones, heart, spec, thick=2):
    """A stalk, and at its end the rays: every other one in its neighbour's shade, those that look up and to
    the left a step lighter, their outer half lighter still. `spec`: which way, in half turns from the right and up; how long its stalk
    is; how long its rays; how far they are open, in half turns; how far their tips bend; its step of green."""
    way, stalk, reach, spread, bend, green = spec
    leaf = np.full(tones.shape, np.nan)
    turn = way * np.pi
    hub = (heart[0] + np.cos(turn) * stalk, heart[1] - np.sin(turn) * stalk * 0.92)
    stroke(leaf, heart, hub, 0, green)
    rays = 7 if reach > 9 else 6 if reach > 6 else 5
    for number in range(rays):
        away = (number / (rays - 1) - 0.5) * 2
        ray = turn + away * spread * np.pi / 2 * 1.3
        long = reach * (1 - 0.26 * away ** 2) * (1 if number % 2 else 0.88)
        end = (hub[0] + np.cos(ray) * long, hub[1] - np.sin(ray) * long * 0.94)
        sunny = np.sin(ray) * 0.75 - np.cos(ray) * 0.55
        tone = green + (sunny > 0.2) + (sunny > 0.8 and green > 1) - (number % 2 == 0)
        half = ((hub[0] + end[0]) / 2, (hub[1] + end[1]) / 2)
        stroke(leaf, hub, end, bend, max(0, tone), thick)
        if sunny > 0.5 and green > 1:
            stroke(leaf, half, end, bend * 0.8, min(5, tone + 1))

    edged(tones, leaf)
