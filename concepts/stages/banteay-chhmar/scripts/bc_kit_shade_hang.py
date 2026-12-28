"""What hangs under the shaded kits' undersides, 768 wide and up to 48 tall, its first five rows lying in
the rim it hangs from: broken courses of stone that end at every height, and what grows out of them. Each
gives its layers, back to front, as (picture, is it stone)."""
import numpy as np

from bc_kit_shade_edges import drawn, kissed
from bc_kit_shade_growth import beard, creeper, fern
from bc_kit_shade_lay import lengths
from bc_kit_shade_matter import noise, paint, sheet_of
from bc_kit_shade_roots import root
from bc_kit_shade_stones import Stone

WIDE, TALL = 768, 48


def reach(clusters, seed, least=7.0):
    """How deep the stones go in each column, and never the same way twice."""
    x = np.arange(WIDE)
    deep = np.full(WIDE, least) + noise((WIDE, 8), (26, 8), seed)[0] * 2.5
    for middle, half, down in clusters:
        far = np.minimum(np.abs(x - middle), WIDE - np.abs(x - middle))
        deep = np.maximum(deep, down * np.clip(1 - (far / (half * 1.2)) ** 2.6, 0, 1) ** 0.5)

    return deep + noise((WIDE, 8), (7, 8), seed + 1)[0] * 1.8


def broken_courses(clusters, courses, spec, seed):
    """Stones broken off at every height: one is there only as far as its cluster reaches. The sheet
    begins eight rows over the strip's own first row."""
    random = np.random.default_rng(seed)
    deep, stones, top = reach(clusters, seed), [], -4
    for tall, wides in courses:
        left = int(random.integers(0, 12))
        for wide in lengths(WIDE, wides, random):
            down = float(np.median(deep[np.arange(left, left + wide) % WIDE])) - top
            if down >= 5:
                sunk = int(random.choice((0, 4, 5, 6, 7))) if top < 0 else 0
                high = min(tall, down) - 0.6 - sunk
                stones.append(Stone(
                    left + wide / 2, top + sunk + 8 + high / 2, wide - 0.8, high, random.normal(0, 2.0) if down < tall + 4 else 0,
                    random.uniform(*spec['corner']), (int(random.integers(2, 4)), random.uniform(2, 5)) if random.random() < 0.5 else (),
                    int(random.choice(len(spec['mix']), p=spec['mix'])), random.normal(0, spec['own']), 1.0, random.uniform(0.4, 1), tuple(random.uniform(-1.5, 1.5, 4)),
                ))
            left += wide
        top += tall

    return stones


def in_shade(tones, depth=1.5):
    """Stones darken toward what they hang over, and a little light comes back up from below."""
    return tones - np.linspace(0, depth, len(tones))[:, None]


def stones_of(clusters, courses, spec, ramps, seed):
    stones = broken_courses(clusters, courses, spec, seed)
    tones, kinds = drawn((WIDE, TALL + 16), stones, {**spec, 'base': spec['base'] - 0.1}, seed + 2)
    tones, kinds = kissed(in_shade(tones[8:8 + TALL]), spec['base'] - 0.6, seed + 3, 0.2), kinds[8:8 + TALL]

    return paint(tones, ramps, kinds)


GALLERY_CLUSTERS = ((18, 17, 27), (60, 13, 15), (104, 24, 37), (152, 12, 14), (188, 18, 25), (236, 15, 18), (281, 26, 39), (334, 13, 15), (371, 19, 28),
                    (418, 14, 17), (455, 22, 34), (508, 12, 14), (547, 20, 27), (590, 14, 18), (634, 25, 38), (683, 15, 15), (724, 17, 29))


def spread(count, seed, room=WIDE):
    """Places along the strip, none close to the next and no two the same way apart."""
    random = np.random.default_rng(seed)

    return ((np.arange(count) + random.uniform(-0.36, 0.36, count)) * room / count).astype(int) % room


def broken_blocks(spec, ramps, moss_ramp, root_ramp):
    """The gallery's: corbel stones, ferns out of their joints, thin roots and creepers, beards of moss."""
    random = np.random.default_rng(17)
    stone = stones_of(GALLERY_CLUSTERS, ((11, (12, 24)), (9, (11, 20)), (8, (9, 16)), (8, (8, 13))), spec, ramps, 21)
    roots, back, front, leaves, moss = sheet_of(WIDE, TALL, 5)
    for i, x in enumerate(spread(27, 31)):
        root(roots, (x, 2), dict(long=random.uniform(20, 44), thick=0.8 if i % 3 else 1.3, forks=i % 3, bend=0.13, pull=0.3), random)
    for i, x in enumerate(spread(30, 32)):
        creeper(back if i % 2 else front, x, (3, int(random.integers(16, 46))), random, 2.6 if i % 2 else 3.6)
    for i, x in enumerate(spread(16, 33)):
        fern(leaves, (x, int(random.integers(5, 14))), int(random.integers(11, 17)), random)
    for i, x in enumerate(spread(18, 34)):
        beard(moss, x, int(random.integers(3, 7)), (4, int(random.integers(11, 22))), random)

    over = [paint(moss, moss_ramp), paint(leaves, moss_ramp), paint(front, moss_ramp)]

    return [(paint(back, moss_ramp), False), (paint(roots, root_ramp), False), (stone, True), *((one, False) for one in over)]


HEART_CLUSTERS = ((30, 26, 30), (92, 18, 18), (146, 28, 38), (214, 16, 16), (262, 26, 32), (330, 20, 18), (388, 30, 40), (452, 16, 16), (503, 26, 30), (566, 20, 19),
                  (627, 29, 39), (694, 17, 16), (740, 20, 28))


def curtains(spec, ramps, moss_ramp, root_ramp):
    """The heart's: huge broken blocks, and before them long beards of moss, curtains of silver roots,
    ferns and creepers, dark ones behind and light ones in front."""
    random = np.random.default_rng(41)
    stone = stones_of(HEART_CLUSTERS, ((13, (16, 32)), (11, (14, 26)), (10, (10, 20))), spec, ramps, 45)
    behind, before, back, front, dim, moss, leaves = sheet_of(WIDE, TALL, 7)
    for i, x in enumerate(spread(46, 51)):
        root(behind if i % 2 else before, (x, 1), dict(long=random.uniform(24, 47), thick=0.8 if i % 4 else 1.9, forks=i % 3, bend=0.12, pull=0.3), random)
    for i, x in enumerate(spread(30, 52)):
        beard(dim if i % 3 == 0 else moss, x, int(random.integers(3, 9)), (3, int(random.integers(16, 46))), random, 2.9 if i % 3 == 0 else 4.3)
    for i, x in enumerate(spread(20, 53)):
        creeper(back if i % 2 else front, x, (3, int(random.integers(22, 47))), random, 2.6 if i % 2 else 3.8)
    for i, x in enumerate(spread(14, 54)):
        fern(leaves, (x, int(random.integers(5, 13))), int(random.integers(11, 17)), random)
    layers = [(back, moss_ramp), (behind - 1, root_ramp), (dim, moss_ramp)]
    over = [(before, root_ramp), (moss, moss_ramp), (leaves, moss_ramp), (front, moss_ramp)]

    return [*((paint(*one), False) for one in layers), (stone, True), *((paint(*one), False) for one in over)]
