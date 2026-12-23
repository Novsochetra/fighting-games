"""The floor of the cold gallery, stone by stone: blocks of every size under a worn paving with a lit lip,
its broken ends over the crypt, corbels that step out from the piers, and the great slabs that lie where
it has fallen in. World columns 12 to 55 of the zone in two pictures, the gallery's and the camp's."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_roofs_floor_marks import marked
from bm_scene_roofs_ground import BY_HAND, CAMP, CAMP_WALLS, CORNICE, DOWN, GALLERY, GALLERY_WALLS, TUMBLED, levels, top_at
from bm_scene_roofs_masonry import OTHER, PAVING, STONE, Masonry, stone
from bm_scene_roofs_tumble import cornice, heap

REACH, TOP = 12, 144
# how thick the paving is, and the dark under it
THICK, UNDER = 6, 2
# how light its rows are, from the lip down
LIP = (6.7, 5.5, 4.4, 4.0, 3.4, 2.5)


def lay(out, stones, random):
    for left, top, right, foot, base, ink, torn in stones:
        out.seat((left, top, right, foot), stone((foot - top, right - left), base, random, torn), ink)


def footed(out, stones, random):
    """Great stones one walks on, their own faces under a worn top."""
    for left, top, right, foot, base, ink, torn in stones:
        art = stone((foot - top, right - left), base, random, torn)
        out.seat((left, top, right, foot), art, ink)
        trodden(out, (left, top, right, foot), art, random)


def trodden(out, box, art, random):
    """The top of a stone one walks on, two or three rows deep in the light."""
    left, top, right, foot = box
    wide = right - left
    deep = 2 + (noise((max(wide, 24), 24), (6, 24), int(random.integers(1 << 20)))[0, :wide] > 0)
    rows = np.arange(foot - top)[:, None]
    lip = np.where(rows == 0, 6.6, np.where(rows == 1, 5.4, 4.2)) + 0.0 * art
    lip = np.where(rows < deep[None], lip, np.nan)
    lip[0, 0] = lip[0, -1] = np.nan
    out.put((left, top, right, foot), lip, PAVING)


def bonded(out, box, random, base=2.4):
    """Blocks of every size between two walls: courses that do not run through, some stones two courses
    tall, one in nine from another quarry."""
    left, top, right, foot = box
    taken = np.zeros((foot - top + 24, right - left), bool)
    row = 0
    while row < foot - top:
        tall = int(random.choice((7, 8, 10, 11, 13)))
        across = -int(random.integers(0, 9))
        while across < right - left:
            wide = int(random.choice((9, 12, 15, 19, 24, 31)))
            first, last = max(across, 0), min(across + wide, right - left)
            free = np.flatnonzero(~taken[row, first:last])
            if len(free) > 4:
                first, last = first + free[0], first + free[-1] + 1
                high = tall + (int(random.choice((6, 8))) if random.random() < 0.2 and last - first < 20 else 0)
                ink = OTHER if random.random() < 0.11 else STONE
                art = stone((high, last - first), base + random.uniform(-0.55, 0.5) + (ink == OTHER) * 0.6, random)
                out.put((left + first, top + row, left + last, top + row + high), art, ink)
                taken[row:row + high, first:last] = True

            across += wide

        row += tall


def paving(out, line, random, ends=(0, 0)):
    """The slabs one walks on, none as long as the next: a pale lip worn through in places, a face half as
    light, and the dark under them. `ends`: how far the first and the last reach out over the air."""
    left, right, row = line
    x, right = left - ends[0], right + ends[1]
    while x < right:
        long = int(random.choice((11, 14, 18, 23, 29, 37)))
        long = right - x if right - x - long < 10 else long
        lift = int(random.choice((-1, 0, 0, 0, 0, 1))) if long > 14 else 0
        slab(out, (x, row + lift, x + long, row), random)
        x += long


def slab(out, spot, random):
    left, top, right, row = spot
    long, tall = right - left, THICK + UNDER + row - top
    y, x = np.mgrid[0:tall, 0:long]
    seed = int(random.integers(1 << 20))
    stain = noise((max(long, 24), 24), (6, 4), seed)[:tall, :long] + noise((max(long, 24), 24), (3, 2), seed + 1)[:tall, :long] * 0.45
    tone = np.array(LIP)[np.minimum(y, THICK - 1)] + random.uniform(-0.45, 0.3)
    tone += np.where(stain > 0.4, 0.8, np.where(stain < -0.42, -1.0, 0)) * (y > 0)
    tone = np.where((y == 0) & (stain < -0.5), 5.0, tone)
    tone = np.where((x == 0) & (y > 0) & (y < THICK - 1), tone + 0.8, tone)
    tone = np.where((x == long - 1) & (y > 0), 0.5, tone)
    tone[0, 0], tone[0, -1] = 4.2, 2.6
    if long > 20 and random.random() < 0.55:
        at = int(random.integers(6, long - 6))
        for down in range(THICK):
            tone[down, min(long - 2, at + (down * seed % 3 > 0) + down // 3)] = 0.6

    # its lower edge has broken off here and there, and the dark under it goes up into the break
    worn = THICK - np.clip(np.round(noise((max(long, 24), 1), (7, 1), seed + 2)[0, :long] * 2.6), 0, 2)
    tone = np.where(y >= worn[None], 0.3, tone)
    out.put((left, top, right, top + tall), tone, np.where(y < 3 + (stain > 0.1), PAVING, STONE))


def reach_of(masses, line):
    """How far a walk line's slabs stand out over the lower ground beside it."""
    left, right, row = line
    beside = (top_at(masses, left - 1), top_at(masses, right))

    return tuple(2 if row < other < DOWN else 0 for other in beside)


def paved(masses):
    """The walk lines that still have their paving, the lowest first."""
    lines = [line for line in levels(masses) if not any(left <= line[0] < right for left, right in TUMBLED)]

    return sorted(lines, key=lambda line: -line[2])


def floor(masses, walls, seed):
    """The masses in the dark of their joints, their walls laid in it, and all that stands free by hand."""
    out = Masonry(masses[0].left - REACH, TOP, masses[-1].right + REACH, DOWN)
    random = np.random.default_rng(seed)
    for mass in masses:
        out.fill((mass.left, mass.top + 1, mass.right, mass.foot))

    for *box, light in walls:
        bonded(out, box, random, light)

    if masses is GALLERY:
        heap(out, DOWN)
        trodden(out, CORNICE, cornice(out, CORNICE, 3.3, random), random)

    for number, (stones, are_walked) in enumerate(BY_HAND):
        (footed if are_walked else lay)(out, stones, np.random.default_rng(40 + number))

    for line in paved(masses):
        paving(out, line, random, reach_of(masses, line))

    return out


def gallery_floor():
    return marked(floor(GALLERY, GALLERY_WALLS, 21), 'gallery')


def camp_floor():
    return marked(floor(CAMP, CAMP_WALLS, 34), 'camp')
