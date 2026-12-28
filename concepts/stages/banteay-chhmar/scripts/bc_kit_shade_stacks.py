"""The Numbering Yard's wall: stacks of dressed stones on timber bearers, no two built alike, a slit of shade
with more stones in it between one and the next, sand blown on their ledges and lying at their foot."""
import numpy as np

from bc_kit_shade_lay import ashlar, lengths
from bc_kit_shade_matter import calmed, noise, paint, sheet_of, stacked
from bc_kit_shade_stones import Stone, each, pile, shaded
from bc_kit_shade_wear import cracked, drilled, tooled
from bc_kit_shade_wood import beam, beam_end, rope, tag

WIDE, TALL = SIZE = (768, 256)
BEARER = 5
# where the yard's sand lies at the foot of the stacks, in the world's own rows, which are the wall's
DRIFT = 203


def dressed(box, spec, random):
    x, y, wide, tall = box
    chip = (int(random.integers(0, 4)), random.uniform(0.14, 0.3) * min(wide, tall)) if random.random() < 0.3 and min(wide, tall) > 9 else ()

    return Stone(x + wide / 2, y + tall / 2, wide - 0.9, tall - 0.9, random.normal(0, 0.3), random.uniform(*spec['corner']), chip,
                 int(random.choice(len(spec['mix']), p=spec['mix'])), random.normal(0, spec['own']), random.uniform(spec['shy'], 1), random.uniform(0.2, 1),
                 tuple(random.uniform(-0.7, 0.7, 4)))


def course(left, right, random):
    """The lengths of one course: mostly long stones, or many small ones, or both."""
    sizes = ((20, 46), (12, 30), (9, 18))[int(random.choice(3, p=(0.45, 0.35, 0.2)))]

    return lengths(right - left, sizes, random)


def stack(left, wide, spec, random):
    """One stack from the sheet's top to its foot: its stones and the rows of its bearers."""
    stones, bearers, top = [], [], -int(random.integers(0, 14))
    foot = top + TALL
    while top < foot:
        room = foot - top
        tall = int(random.choice((8, 10, 11, 13, 15, 17, 20))) if room > 40 else room if room <= 22 else room // 2
        at, end = left + int(random.integers(0, 3)), left + wide - int(random.integers(0, 3))
        for piece in course(at, end, random):
            stones.append(dressed((at, top, piece, tall), spec, random))
            at += piece
        top += tall
        if random.random() < 0.42 and foot - top > 30:
            bearers.append(top)
            top += BEARER

    return stones, bearers


def stacks(spec):
    random = np.random.default_rng(19)
    stones, bearers, left = [], [], 0
    for wide in lengths(WIDE, (58, 136), random):
        slit = int(random.integers(2, 5))
        own, rows = stack(left, wide - slit, spec, random)
        stones += own
        bearers += [(left, wide - slit, row) for row in rows]
        left += wide

    return stones, bearers


def deeper(spec):
    """What stands behind the stacks, seen in their slits and between their bearers: stones in deep shade."""
    behind = {**spec, 'base': 1.5, 'joint': 0.0, 'edge': 0.8, 'turn': 0.8, 'rough': 0.4, 'round': 0.4, 'wides': (4, 5, 6), 'chips': 0, 'tilt': 0.5, 'lean': 1.0, 'silt': 0.0}

    return calmed(shaded(pile(SIZE, ashlar(SIZE, 71, behind, 4), 73), behind))


def wall(spec, ramps):
    cream, honey, grey, sand, wood, cord = ramps
    stones, bearers = stacks(spec)
    laid = pile(SIZE, stones, 23, warp=0.4, joint=1.0)
    tones = calmed(shaded(laid, spec))
    tones = tooled(drilled(cracked(tones, laid, 0.1, 4), laid, 0.16, 5), laid, 0.24, 6)
    gap = laid['deep'] < -0.6
    tones[gap] = deeper(spec)[gap]

    timber, random = sheet_of(*SIZE), np.random.default_rng(29)
    for left, wide, row in bearers:
        under_stack(timber, (left, wide, row), random)
    lashes, papers = lashed(stones, random)
    kinds = np.where(gap, 0, each(laid, 'kind'))

    return stacked(paint(tones, np.array([cream, honey, grey]), kinds), paint(timber, wood), paint(blown(laid), sand), paint(lashes, cord), paint(papers, cream), drift(sand, cream))


def lashed(stones, random):
    """Ropes round a few of the bigger stones, and a blank tag on a few more."""
    cords, papers = sheet_of(*SIZE, 2)
    big = [stone for stone in stones if stone.tall > 13 and stone.wide > 24]
    order = random.permutation(len(big))
    for one in order[:8]:
        rope(cords, big[one], random)
    for one in order[8:15]:
        tag(cords, papers, big[one], random)

    return cords, papers


def under_stack(out, place, random):
    """What a course stands on: one long bearer seen from its side, or short ones seen on their ends."""
    left, wide, row = place
    if random.random() < 0.4:
        beam(out, (left + 1, row), (wide - 2, BEARER - 1), random)

        return

    x = left + int(random.integers(2, 7))
    while x < left + wide - 8:
        beam_end(out, (x, row), (int(random.integers(7, 11)), BEARER), random)
        x += int(random.integers(17, 31))


def blown(laid):
    """Sand blown onto the ledges the stones make and into the joints over them, in some stretches."""
    where = noise(SIZE, (40, 30), 31) + 0.5 * noise(SIZE, (9, 7), 32)
    up = (laid['faces'] @ np.array([0, -1.0]) > 0.7) & (laid['deep'] > 0) & (laid['deep'] < 1.1)

    return np.where(up & (where > 0.3), 5.0 + noise(SIZE, (3, 2), 33) * 0.6, np.nan)


def drift(sand, cream):
    """The sand at the foot of the stacks: low heaps with a broad lit crown, grains and short ripples in
    clusters, and chips of the masons' stone half sunk in it."""
    x, rows, random = np.arange(WIDE), np.arange(TALL)[:, None], np.random.default_rng(39)
    crown = np.round(DRIFT + noise((WIDE, 8), (70, 8), 35)[0] * 4 + noise((WIDE, 8), (22, 8), 36)[0] * 2.4)
    deep = rows - crown
    fine, broad = noise(SIZE, (5, 1.6), 37), noise(SIZE, (26, 6), 38)
    tones = 4.0 - np.clip(deep / 22, 0, 1) * 1.7 + np.where(fine > 0.55, 0.9, 0) - np.where((fine < -0.5) & (broad < 0.2), 0.9, 0)
    tones = np.select([deep == 0, deep <= 2], [5.8, 4.9], tones)
    heap = paint(np.where((deep >= 0) & (rows < 246), tones, np.nan), sand)

    chips = []
    for at in random.permutation(WIDE)[:34]:
        wide, sunk = random.uniform(4, 13), random.uniform(0, 12)
        chips.append(Stone(at, crown[at] + sunk, wide, wide * random.uniform(0.5, 0.8), random.uniform(-14, 14), 1.4, (), 0, random.normal(0, 0.4)))
    lying = pile(SIZE, chips, 41, warp=0.5)
    tones = np.where(lying['deep'] == -0.5, 0.8, np.where(lying['deep'] > 0, shaded(lying, dict(base=5.2, joint=0.5)), np.nan))
    half = np.roll(~np.isnan(tones), 1, 0) & (noise(SIZE, (4, 3), 43) > -0.2)
    tones = np.where(np.roll(np.isnan(tones), -2, 0) & half, np.nan, tones)

    return stacked(heap, paint(tones, cream))
