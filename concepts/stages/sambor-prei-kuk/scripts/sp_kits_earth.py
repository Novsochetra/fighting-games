"""The dig's wall: packed earth in the layers the diggers cut through, stones lying in it, and old brick footings
running in at a few heights, broken off at their ends. Drawn, and wrapping both ways.
"""
import numpy as np

from sp_kits_rock import rock_wall


def stamp(out, rows, columns, colours):
    """Lays (rows, columns) of colours, where they are not None, round the wall's edges."""
    height, width = out.shape[:2]
    for y, x, colour in zip(rows, columns, colours):
        out[y % height, x % width] = colour


def lit_step(y, x, size, edge):
    # a step of the ramp for a pixel of a lit box: pale on its top and left, dark along its foot and right
    tall, wide = size
    step = edge['body'] + (y == 0) * 2 + (y == 1) * 0.6 + (x == 0) * 0.8
    step -= (y == tall - 1) * 1.6 + (x == wide - 1) * 1.0

    return step


def pebble(out, place, size, ramp):
    """A stone the size of a fist, rounded off, lit from the upper left, a dark line along its foot."""
    tall, wide = size
    ys, xs = np.mgrid[:tall, :wide]
    inside = ((ys + 0.5 - tall / 2) / (tall / 2)) ** 2 + ((xs + 0.5 - wide / 2) / (wide / 2)) ** 2 <= 1.15
    step = 4 - (ys / tall + xs / wide) * 2.4 + (ys == 0) * 0.8
    step = np.where(inside & ~np.roll(inside, -1, 0), 0.6, step)
    steps = np.clip(np.rint(step), 0, len(ramp) - 1).astype(int)
    colours = [ramp[s] for s in steps[inside]]
    stamp(out, ys[inside] + place[0], xs[inside] + place[1], colours)


def strewn(out, spec, random):
    height, width = out.shape[:2]
    for _ in range(int(spec['pebbles'] * height * width / 1000)):
        size = (int(random.integers(3, 8)), int(random.integers(4, 11)))
        ramp = spec['stones'][int(random.integers(len(spec['stones'])))]
        pebble(out, (int(random.integers(height)), int(random.integers(width))), size, ramp)


def course(out, top, span, brick, random):
    """One course of brick from `span` (from, to): whole bricks, a joint round each, now and then one gone."""
    ramp, (tall, long) = brick['ramp'], brick['size']
    x = span[0]
    while x < span[1]:
        wide = int(random.integers(long - 2, long + 3))
        ys, xs = np.mgrid[:tall, :wide]
        gone = random.random() < brick.get('gone', 0.08)
        step = np.where(gone, np.where(ys == tall - 1, 2.4, 0.8), lit_step(ys, xs, (tall, wide), brick))
        step = step + random.normal(0, 0.35) + random.normal(0, 0.3, step.shape)
        steps = np.clip(np.rint(step), 0, len(ramp) - 1).astype(int)
        stamp(out, (ys + top).ravel(), (xs + x).ravel(), [ramp[s] for s in steps.ravel()])
        stamp(out, np.arange(tall + 1) + top - 1, [x + wide] * (tall + 1), [ramp[0]] * (tall + 1))
        stamp(out, [top - 1] * wide, np.arange(wide) + x, [ramp[0]] * wide)
        x += wide + 1


def footings(out, spec, random):
    """Runs of footing brick a few courses deep, each course a brick or two shorter or longer at its ends."""
    brick = spec['bricks']
    for top, length in brick['runs']:
        start = int(random.integers(out.shape[1]))
        # a footing steps out wider course by course down to its foot
        for i in range(int(random.integers(3, 6))):
            ragged = random.integers(-8, 9, 2) - i * brick['size'][1] // 2 * np.array([1, -1])
            span = (start + ragged[0], start + length + ragged[1])
            course(out, top + i * (brick['size'][0] + 1), span, brick, random)


def earth_wall(spec, size, seed):
    """`spec['earth']`: its layers as a drawn rock (`soil`), its `stones` and `pebbles`, its `bricks`."""
    earth = spec['earth']
    random = np.random.default_rng(seed + 1)
    out = rock_wall({'rock': earth['soil']}, size, seed)
    strewn(out, earth, random)
    footings(out, earth, random)

    return out
