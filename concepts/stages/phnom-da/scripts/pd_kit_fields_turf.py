"""The fields' turf as one long picture, laid by the world's own columns: three screens of road without
one stretch twice. The mat lets down short, middling and long locks in uneven clumps, its line
wanders, feet have worn it to the clay where the fights are, rain stands in the hollows, and the
stubble of the last rice is left on it. 32 rows: 16 over the walk line, 16 under it."""
import numpy as np

from pd_kit_atlas import WALK, lay
from pd_kit_grass import shadow_under, tufts
from pd_kit_matter import noise, paint

WIDE = 1152
# worn to the clay: [from, how long] in world columns (the levee's come round past the picture's end)
WORN = ((432, 30), (516, 21), (786, 25), (846, 32), (1066, 14), (1218 - WIDE, 34), (1292 - WIDE, 27), (1404 - WIDE, 20))
# where rain stands in them: [from, how long]
PUDDLES = ((438, 17), (853, 19), (1225 - WIDE, 21))
# clumps of cut rice left in rows: [middle, how many, how tall]
STUBBLE = ((421, 3, 6), (482, 4, 7), (548, 3, 5), (774, 2, 6), (822, 4, 8), (1118, 3, 6),
           (1180 - WIDE, 3, 7), (1266 - WIDE, 4, 8), (1330 - WIDE, 3, 6), (1360 - WIDE, 2, 5))
WATER = ((226, 226, 206), (150, 160, 160), (92, 102, 104))
BLADES = (
    dict(blades=(3, 6), tall=(2, 5), spread=1.6, tip=4.6, every=(5, 13), root=1),
    dict(blades=(4, 8), tall=(5, 10), spread=2.0, tip=5.6, every=(24, 61), root=1),
)


def locks(random):
    """How far the turf hangs under the walk line, column by column: in runs of short, of middling and of
    long, no run as long as the last, each lock pointed on a slope of its own."""
    long, x, last = np.full(WIDE, 2.0), 0.0, None
    while x < WIDE:
        kind = random.choice([one for one in ((2, 4), (4, 7), (7, 13)) if one != last])
        last = tuple(int(edge) for edge in kind)
        until = x + random.uniform(*((9, 26) if last[0] == 2 else (6, 19) if last[0] == 4 else (3, 11)))
        while x < until:
            reach, slope = random.uniform(*last), random.uniform(1.4, 4.2)
            far = np.abs(np.arange(WIDE) - x % WIDE)
            long = np.maximum(long, reach - np.minimum(far, WIDE - far) * slope)
            x += random.uniform(2, 5)

    return long.round().astype(int)


def worn_share(spans=WORN):
    """0 on whole turf, 1 in the middle of a worn place, with frayed ends."""
    share = np.zeros(WIDE)
    fray = noise((WIDE, 8), (3, 8), 77)[0] * 1.6
    for start, long in spans:
        x = np.arange(long)
        share[(start + x) % WIDE] = np.clip((np.minimum(x, long - 1 - x) + 1 + fray[(start + x) % WIDE]) / 5, 0, 1)

    return share


def crowns():
    """How far the turf stands over the walk line: it wanders a pixel or two, never on a beat."""
    slow, quick = noise((WIDE, 8), (23, 8), 5)[0], noise((WIDE, 8), (6, 8), 6)[0]

    return np.clip((0.8 + slow * 1.1 + quick * 0.7).round(), 0, 3).astype(int)


def mat(random, crown, long, worn):
    out = np.full((32, WIDE), np.nan)
    streak = random.normal(0, 0.55, WIDE)
    streak = streak + 0.4 * np.roll(streak, 1) + noise((WIDE, 8), (31, 8), 9)[0] * 0.5
    for x in range(WIDE):
        if worn[x] > 0.55:
            continue
        top, foot = WALK - (crown[x] if worn[x] < 0.2 else 0), WALK + (long[x] if worn[x] < 0.2 else 2)
        for y in range(top, foot):
            down = (y - top) / max(1, foot - top)
            out[y, x] = 4.9 - down * 3.6 + streak[(x + (y - WALK) // 3) % WIDE]
        out[foot - 1, x] = min(out[foot - 1, x], 1)

    return out


def clay(worn):
    """The trodden clay of a worn place: its lit lip a pixel lower than the turf in the middle, a paler
    crust under it that breaks up downward, a few pebbles."""
    out = np.full((32, WIDE), np.nan)
    crust = noise((WIDE, 8), (5, 8), 21)[0]
    grain = noise((WIDE, 32), (4, 2), 22)
    for x in np.flatnonzero(worn > 0.2):
        low = WALK + (worn[x] > 0.8)
        deep = low + 3 + round(max(0, 2 * worn[x] + crust[x] * 2))
        for y in range(low, deep):
            out[y, x] = 5.4 - (y - low) * 0.75 + grain[y, x] * 0.5
        out[deep - 1, x] = 1.8

    return out


def stood_water(picture):
    """Rain in a worn place: the sky's pale line on it, a dark one under, its ends in the clay."""
    for start, long in PUDDLES:
        for i in range(long):
            x, edge = (start + i) % WIDE, min(i, long - 1 - i)
            picture[WALK + 1, x] = (*WATER[0 if edge > 1 and i % 11 not in (3, 4) else 1], 255)
            if edge > 0:
                picture[WALK + 2, x] = (*WATER[1 if (i // 3) % 3 else 2], 255)
            if edge > 3:
                picture[WALK + 3, x] = (*WATER[2], 255)

    return picture


def stubble(random):
    """Cut rice: short upright stalks in clumps, straw at the cut, green where they shoot again."""
    out = np.full((32, WIDE), np.nan)
    for middle, count, tall in STUBBLE:
        for i in range(count):
            root = middle + (i - (count - 1) / 2) * 9 + random.uniform(-1.8, 1.8)
            for stalk in range(int(random.integers(2, 5))):
                x = round(root + (stalk - 1.5) * 1.7) % WIDE
                high = max(3, int(tall * random.uniform(0.45, 1)))
                for y in range(high):
                    out[WALK - y, x] = 0.4 + 2.3 * y / high + (0.5 if stalk % 2 else 0)
                out[WALK - high, x] = 2.9

    return out


def turf(ramps, shade, seed=41):
    random = np.random.default_rng(seed)
    worn, long, crown = worn_share(), locks(random), crowns()
    grass = mat(random, crown, long, worn)
    spots = {}
    for i, kind in enumerate(BLADES):
        x, spots[i] = random.uniform(0, 9), []
        while x < WIDE - 1:
            if worn[int(x)] < 0.1 or (i == 0 and random.random() < 0.18):
                spots[i].append(x)
            x += random.uniform(*kind['every'])
        tufts(grass, kind, seed + 11 * (i + 1), spots=spots[i])

    mats = shadow_under(paint(grass, ramps['grass']), shade, (130, 70, 30))
    ground = stood_water(lay(paint(clay(worn), ramps['clay']), mats))

    return lay(ground, paint(stubble(random), ramps['stubble']))
