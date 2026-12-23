"""The stones along a kit's edges: whole ones, so an edge laid over the wall's own field reads as
stones standing in front of it. Every side stone ends on a cell's own rows, so each cell of a side
meets every other."""
import numpy as np

from bm_kit_matter import LIGHT

OUTLINE = 0.2


def stone_shape(box, spec, random):
    """Where the stone in `box` (left, top, right, bottom) is, and where each pixel lies in it: a
    rounded square with a wobble, never twice the same."""
    left, top, right, bottom = box
    y, x = np.mgrid[top:bottom, left:right]
    across = (x + 0.5 - left) / (right - left) * 2 - 1
    down = (y + 0.5 - top) / (bottom - top) * 2 - 1
    angle = np.arctan2(down, across)
    turns = random.uniform(0, 2 * np.pi, 2)
    wobble = spec.get('wobble', 0.12) * (np.sin(2 * angle + turns[0]) + np.sin(3 * angle + turns[1]))
    power = spec.get('square', 3.2)
    far = (np.abs(across) ** power + np.abs(down) ** power) ** (1 / power)

    return far < 1.06 + wobble, across, down


def blob(tones, box, spec, random, open_side=''):
    """One rounded stone, its joint round it but none on the `open_side` (l, r or b) in the air."""
    left, top, right, bottom = box
    inside, across, down = stone_shape(box, spec, random)
    lit = across * LIGHT[0] + down * LIGHT[1]
    body = spec['base'] + random.normal(0, spec.get('own', 0.3)) + lit * spec.get('round', 0.9)
    body = body + random.normal(0, spec.get('rough', 0.3), body.shape)

    before = lambda axis: np.roll(inside, 1, axis)
    after = lambda axis: np.roll(inside, -1, axis)
    upper = inside & (~before(0) | (down < -1 + 2 / (bottom - top)))
    lefts = inside & (~before(1) | (across < -1 + 2 / (right - left)))
    body[upper | lefts] += spec.get('edge', 0.7)
    lower = inside & (~after(0) | (down > 1 - 2 / (bottom - top)))
    rights = inside & (~after(1) | (across > 1 - 2 / (right - left)))
    if open_side != 'b':
        body[lower] = spec['joint_tone']

    body[rights] = OUTLINE if open_side == 'r' else spec['joint_tone']

    # a gap between two stones bites into the edge a pixel or two, or a wall's side is a zip
    bite = int(random.integers(1, spec.get('bite', 2) + 1))
    x, y = np.arange(right - left)[None], np.arange(bottom - top)[:, None]
    near = {'l': x < bite, 'r': x >= right - left - bite, 'b': y >= bottom - top - bite, '': x < 0}[open_side]
    air = ~inside & near
    into = tones[top:bottom, left:right]
    into[...] = np.where(inside, body, np.where(air, np.nan, np.where(np.isnan(into), spec['joint_tone'], into)))


def side(spec, seed, which, rows):
    """A run of edge stones: `rows` is how tall each one is, `deep` how far they reach into the wall.
    The left is lit, the right turned from the light."""
    random = np.random.default_rng(seed)
    tones = np.full((sum(rows), 16), np.nan)
    light = spec.get('left', 0.7) if which == 'l' else -spec.get('right', 1.1)
    own = {**spec, 'base': spec['base'] + light}
    top = 0
    for tall in rows:
        deep = int(random.integers(*spec['deep']))
        sunk = int(random.random() < spec.get('sunk', 0.35))
        left = sunk if which == 'l' else 16 - sunk - deep
        blob(tones, (left, top, left + deep, top + tall), own, random, which)
        top += tall

    return tones


def foot(width, spec, seed):
    """16 rows of underside: stones side by side along the last rows, in the shade, some of them a
    pixel or two short, so an underside is never a ruled line."""
    random = np.random.default_rng(seed)
    tones = np.full((16, width), np.nan)
    own = {**spec, 'base': spec['base'] - spec.get('under', 1.2), 'edge': spec.get('foot_edge', spec.get('edge', 0.7))}
    talls = spec.get('foot_talls', (5, 9))
    x = 0
    while x < width:
        wide = int(random.integers(*spec['wide']))
        wide = width - x if width - x - wide < spec['wide'][0] else wide
        short = int(random.choice((0, 0, 1, 2)))
        blob(tones, (x, 16 - int(random.integers(*talls)), x + wide, 16 - short), own, random, 'b')
        last = tones[:16 - short, x:x + wide]
        last[-1] = np.where(np.isnan(last[-1]), np.nan, OUTLINE)
        x += wide

    return tones
