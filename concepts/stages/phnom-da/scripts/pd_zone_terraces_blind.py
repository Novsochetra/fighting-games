"""The blind door behind the sunk court, cut as the old brick towers have theirs: two leaves that never
opened, a vase of leaves in each, a raised band between them with three lotus bosses and no handle,
ringed colonnettes, a lintel with an arch of medallions and swags, a frieze of petals, and over it what
is left of the pediment. The first gold of the day falls across its left leaf."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise
from pd_zone_terraces_stone import WARM_STONE, Slab, petals

WIDE, TALL = 80, 96
CORNICE, LINTEL, BODY, SILL = 19, 28, 42, 84
MIDDLE = 39.5
LAMPS = (10, 70)
WARM = np.array((255, 178, 96), float)
GOLD = np.array((255, 226, 146), float)
WET = np.array((66, 70, 44), float)
# the shaft: where its left edge stands on the door's top row, how wide it is there and how much wider with
# each row it falls, how far it goes right a row; it comes down in the water before the door
SHAFT = dict(at=-31, wide=18, spread=0.05, lean=0.62)


def rounded(slab, left, top, foot, lights):
    slab.tones[top:foot, left:left + len(lights)] = np.array(lights)[None] + slab.random.normal(0, 0.1, (foot - top, len(lights)))


def ringed(slab, left):
    """A round colonnette: three knots of rings, a bud of leaves over and under the middle one."""
    rounded(slab, left, BODY, SILL, (3.6, 4.9, 4.6, 4.1, 3.6, 2.9, 2.1, 1.3))
    for top, rings in ((BODY, 3), (BODY + 18, 2), (SILL - 7, 3)):
        for ring in range(rings):
            row = top + ring * 3
            slab.tones[row, left - 1:left + 9] = (3.9, 5.6, 5.3, 4.8, 4.4, 3.8, 3.2, 2.6, 2.0, 1.4)
            slab.tones[row + 1, left - 1:left + 9] = (3.0, 4.2, 4.0, 3.6, 3.2, 2.7, 2.2, 1.8, 1.4, 1.0)
            slab.tones[row + 2, left:left + 8] = (1.8, 1.8, 1.6, 1.5, 1.3, 1.1, 0.8, 0.6)
    for row, way in ((BODY + 11, 1), (BODY + 27, -1)):
        for step, spots in enumerate(((1, 4), (0, 2, 3, 5), (1, 4))):
            for spot in spots:
                slab.tones[row + step * way, left + 1 + spot] = 1.9


VASE = ('..###..', '.#####.', '#######', '.#####.', '..###..')
# one pair of leaves off the stem: [out from it, rows up from where it leaves it]
FROND = ((1, 0), (2, 1), (3, 1), (4, 2), (5, 3), (5, 4), (4, 4))


def leaf(slab, left, wide, shaded):
    """A leaf of the door: its stile, and sunk in it one tall panel where a stem climbs out of a vase."""
    top, foot = BODY + 4, SILL
    slab.tones[top:foot, left:left + wide] = 3.5 - shaded + slab.random.normal(0, 0.1, (foot - top, wide))
    slab.tones[top, left:left + wide] = 1.3
    inside = slice(top + 3, foot - 3), slice(left + 2, left + wide - 2)
    slab.tones[inside] = 1.6 - shaded * 0.5
    slab.tones[top + 3, inside[1]], slab.tones[inside[0], left + 2] = 0.6, 0.9
    slab.tones[foot - 4, inside[1]], slab.tones[inside[0], left + wide - 3] = 3.6 - shaded, 3.0 - shaded
    stem, base = left + wide // 2, foot - 6
    for row, line in enumerate(VASE):
        for x, mark in enumerate(line):
            if mark == '#':
                slab.tones[base - 4 + row, stem - 3 + x] = 4.6 - shaded - x * 0.25 - (row == 4) * 1.4
    slab.tones[top + 6:base - 4, stem] = 4.0 - shaded
    for row in range(base - 7, top + 8, -5):
        for out, up in FROND:
            for side in (-1, 1):
                x = stem + side * out
                slab.tones[row - up, x] = 4.5 - shaded - (side > 0) * 0.5 - (out > 4) * 0.3
                slab.tones[row - up + 1, x] = 0.7
    for row, reach in ((4, 0), (5, 1), (6, 1), (7, 1), (8, 0)):
        slab.tones[top + row, stem - reach:stem + reach + 1] = 4.6 - shaded - (row > 6) * 0.8


def boss(slab, middle, row, reach):
    """A lotus seen from the front: eight petals round a bud, lit from the upper left."""
    rows, columns = np.mgrid[0:slab.tones.shape[0], 0:slab.tones.shape[1]].astype(float)
    across, down = columns - middle, rows - row
    far, turn = np.hypot(across, down), np.arctan2(down, across)
    disc = far < reach + 0.4
    petal = np.cos(turn * 8) * 0.8
    tones = 4.2 + petal - (across + down) * 0.2
    tones = np.where(np.abs(far - reach * 0.52) < 0.5, 1.7, np.where(far < reach * 0.45, 5.4 - (across + down) * 0.3, tones))
    slab.tones[disc] = tones[disc]
    cast = (np.hypot(across - 1, down - 1) < reach + 0.6) & ~disc
    slab.tones[cast] -= 1.3


def band(slab):
    """What stands in place of a gap between the leaves, proud of both, its shade on the right one."""
    rounded(slab, 36, BODY + 4, SILL, (5.2, 4.4, 3.9, 3.8, 3.8, 3.7, 3.2, 1.7))
    slab.tones[BODY + 4:SILL, 44] = 1.1
    slab.tones[BODY + 4:SILL, 45] -= 0.8
    slab.tones[BODY + 4:SILL, 38] = 2.6
    slab.tones[BODY + 4:SILL, 41] = 2.6
    for row in (BODY + 9, BODY + 23, SILL - 6):
        boss(slab, MIDDLE, row, 4.4)


def swag(slab, left, right, top, deep):
    for x in range(left, right + 1):
        share = (x - left) / (right - left)
        row = top + round(4 * deep * share * (1 - share))
        slab.tones[row, x], slab.tones[row + 1, x] = 4.6 - (x % 2) * 0.7, 1.1


def lintel(slab):
    """An arch of stone cord with a medallion on its crown and one on each haunch, swags and tassels
    hung under it, on a sunk bed."""
    slab.course(2, 78, LINTEL, 14, (74, 80), 3.8)
    slab.tones[LINTEL + 2:LINTEL + 12, 5:75] = 1.6 + slab.random.normal(0, 0.12, (10, 70))
    slab.tones[LINTEL + 2, 5:75] = 1.0
    for x in range(6, 74):
        row = LINTEL + 3 + round(3.4 * (abs(x - MIDDLE) / 34) ** 2)
        slab.tones[row:row + 3, x] = 5.0, 3.9, 1.0
    for left, right in ((8, 17), (23, 35), (44, 56), (62, 71)):
        swag(slab, left, right, LINTEL + 6, 3)
        middle = (left + right) // 2
        slab.tones[LINTEL + 8:LINTEL + 11, middle] = 4.4
        slab.tones[LINTEL + 10, middle - 1:middle + 2] = 3.9
    for middle, reach in ((20, 3.2), (MIDDLE, 4.4), (59, 3.2)):
        boss(slab, middle, LINTEL + 6, reach)


# the pediment's outline as it still stands: [across, how many rows over the cornice]
STUB = ((3, 0), (5, 3), (8, 6), (13, 8), (17, 9), (20, 12), (26, 15), (33, 17), (36, 18), (39, 16), (41, 16), (42, 11), (47, 10),
        (49, 6), (55, 5), (57, 2), (62, 1), (64, 0))
WHOLE = 36


def pediment(slab):
    """The left of it whole to its crown, with its cord and its rim of flames; past that it is broken down
    course by course, raw stone turned to the light."""
    height = np.interp(np.arange(WIDE), *zip(*STUB)).round().astype(int)
    for x in range(3, 64):
        top = CORNICE - height[x]
        if top >= CORNICE:
            continue
        slab.tones[top:CORNICE, x] = 2.9 + slab.random.normal(0, 0.14, CORNICE - top)
        cord = (5.0, 3.9, 3.7, 1.2) if x <= WHOLE else (5.0, 3.9)
        slab.tones[top:min(top + len(cord), CORNICE), x] = cord[:CORNICE - top]
    for x in range(6, WHOLE, 5):
        top = CORNICE - height[x]
        slab.tones[max(top - 2, 0):top, x], slab.tones[max(top - 1, 0):top, x + 1] = 4.7, 3.2
    for row in (CORNICE - 6, CORNICE - 11):
        slab.tones[row, WHOLE - 6:58] = np.where(np.isnan(slab.tones[row, WHOLE - 6:58]), np.nan, 1.6)
    for x, row in ((44, CORNICE - 10), (52, CORNICE - 5), (38, CORNICE - 16)):
        slab.tones[row + 1:row + 5, x] = np.where(np.isnan(slab.tones[row + 1:row + 5, x]), np.nan, 1.6)
    half = Slab(WIDE, TALL, 3)
    half.tones[:] = 2.9
    boss(half, 25, CORNICE - 1, 6.4)
    bloom = np.zeros(slab.tones.shape, bool)
    bloom[CORNICE - 7:CORNICE, 18:33] = np.hypot(*np.mgrid[-6:1, -7:8]) < 6.6
    slab.tones[bloom] = half.tones[bloom] - 0.3


def carved():
    slab = Slab(WIDE, TALL, 41, grain=0.1)
    pediment(slab)
    slab.course(1, WIDE - 1, CORNICE, 3, (22, 34), 4.0)
    slab.course(4, WIDE - 4, CORNICE + 3, 6, (70, 74), 3.6)
    petals(slab, 8, WIDE - 8, CORNICE + 3)
    lintel(slab)
    slab.tones[BODY:SILL, 3:WIDE - 3] = 2.4
    for left, lights in ((13, (4.4, 3.6, 1.5, 3.9)), (63, (3.7, 1.5, 3.2, 2.6))):
        rounded(slab, left, BODY, SILL, lights)
    slab.tones[BODY:BODY + 4, 14:66] = np.array((1.2, 2.4, 3.5, 2.7))[:, None]
    leaf(slab, 17, 19, 0)
    leaf(slab, 44, 19, 0.45)
    band(slab)
    for left in (4, WIDE - 12):
        ringed(slab, left)
    slab.shade(BODY, 3, 1.1)
    slab.course(3, WIDE - 3, SILL, 4, (26, 40), 4.2).course(0, WIDE, SILL + 4, 8, (18, 30), 3.8)
    slab.shade(SILL + 4, 2, 0.8)

    return slab


def broken(slab):
    """The cornice's right corner and a bite of the right colonnette gone, and a crack that runs down from
    the pediment's broken side through the lintel."""
    for row, from_x in ((CORNICE, 74), (CORNICE + 1, 75), (CORNICE + 2, 77), (CORNICE + 3, 74), (CORNICE + 4, 75)):
        slab.tones[row, from_x:] = np.nan
    for row, cut in ((SILL - 13, 2), (SILL - 12, 4), (SILL - 11, 5), (SILL - 10, 4), (SILL - 9, 2)):
        slab.tones[row, WIDE - 4 - cut:WIDE - 3] = 1.6
        slab.tones[row, WIDE - 5 - cut] = 4.2
    x = 50
    for row in range(CORNICE, BODY + 1):
        x += (0, 1, 0, 0, -1, 1, 0, 1)[row % 8]
        slab.tones[row, x], slab.tones[row, x + 1] = 0.5, slab.tones[row, x + 1] + 0.7


# threads of damp under the moss on its ledges, off the carved leaves: [column, first row, how long, how wide]
DRIPS = ((22, CORNICE + 3, 9, 2), (25, CORNICE + 3, 5, 3), (28, CORNICE + 3, 11, 1), (59, CORNICE + 3, 6, 2), (63, CORNICE + 3, 8, 3), (66, CORNICE + 3, 13, 1),
         (70, LINTEL + 1, 11, 2), (73, LINTEL + 1, 19, 2), (75, BODY, 26, 1), (45, 7, 10, 2), (49, 10, 7, 1), (8, SILL + 5, 6, 2), (74, SILL + 5, 6, 2),
         (21, SILL - 5, 16, 2), (31, SILL - 2, 13, 3), (47, SILL - 4, 15, 2), (56, SILL - 2, 12, 3), (61, SILL - 6, 17, 1))


def run_down(pixels, column, top, long, wide):
    """A thread of damp: as wide as it is under the moss, a pixel by its end, and broken there."""
    for step in range(long):
        part = step / long
        if part > 0.7 and step % 4 == 2:
            continue
        for aside in range(max(1, int(round(wide * (1 - part))))):
            spot = top + step, column + aside + (step > long * 0.55)
            pixels[spot][:3] += (WET - pixels[spot][:3]) * (0.7 - 0.35 * part)


def streaked(pixels, solid):
    """Rain has run down it for a thousand years: grey over its head, and threads of green off its ledges."""
    rows, columns = np.mgrid[0:TALL, 0:WIDE].astype(float)
    grain = noise((WIDE, TALL), (9, 7), 5) * 0.6 + noise((WIDE, TALL), (3, 2), 6) * 0.4
    grey = np.clip((columns / WIDE) * 0.5 + grain * 0.5 + 0.1 - np.clip((rows - 50) / 60, 0, 0.4), 0, 0.42)
    pixels[..., :3] += (np.array((126, 122, 104)) - pixels[..., :3]) * (np.floor(grey * 8) / 8)[..., None]
    for drip in DRIPS:
        run_down(pixels, *drip)
    pixels[~solid] = 0

    return pixels


def in_shaft(rows, columns):
    """How much of the shaft falls on each pixel: two beams lying side by side with a paler seam between, each
    fading over several pixels to its sides, so that it has no edge."""
    wide = SHAFT['wide'] + rows * SHAFT['spread']
    part = (columns - SHAFT['at'] - rows * SHAFT['lean']) / wide
    broad = np.clip(1 - ((part - 0.36) / 0.4) ** 2, 0, 1)
    thin = np.clip(1 - ((part - 0.86) / 0.16) ** 2, 0, 1) * 0.6

    return np.maximum(broad, thin)


def lit(pixels, solid):
    """Gold rims on what faces the sun, whole on the left and gone by the middle, the shaft across the left
    leaf, and the two lamps' warmth on its foot, no higher than their bowls."""
    rows, columns = np.mgrid[0:TALL, 0:WIDE].astype(float)
    left_edge = solid & ~np.roll(solid, 1, axis=1)
    top_edge = solid & ~np.roll(solid, 1, axis=0)
    cornice = (rows == CORNICE) | (rows == LINTEL) | (rows == SILL)
    jamb = ((columns == 5) | (columns == 6) | (columns == 13)) & (rows >= BODY) & (rows < SILL)
    seam = (columns == 36) & (rows >= BODY + 4) & (rows < SILL)
    rim = np.select([left_edge | top_edge, cornice, jamb, seam], [0.95, 0.75, 0.62, 0.45], 0)
    rim = rim * np.clip(1.25 - columns / 52, 0, 1)
    pixels[..., :3] += (GOLD - pixels[..., :3]) * rim[..., None]
    sun = np.floor(in_shaft(rows, columns) * 5 + 0.4) / 5
    bright = pixels[..., :3] * (1.12, 1.07, 0.98) + (18, 12, 0)
    pixels[..., :3] += (bright - pixels[..., :3]) * sun[..., None]
    warmth = sum(np.clip(1 - np.hypot(columns - x, (rows - TALL) * 1.4) / 20, 0, 1) for x in LAMPS)
    pixels[..., :3] += (WARM - pixels[..., :3]) * (np.floor(np.clip(warmth, 0, 1) * 6) / 6 * 0.4)[..., None]

    return pixels


MOSS_AT = ((10, 12, 4, 1), (50, 9, 5, 2), (61, CORNICE - 1, 7, 3), (25, CORNICE, 5, 1), (71, LINTEL, 5, 2), (75, SILL + 4, 5, 3), (5, SILL + 4, 5, 2))


def blind_door():
    slab = carved()
    broken(slab)
    pixels = np.asarray(slab.picture(MOSS_AT, ramp=WARM_STONE)).astype(float)
    solid = pixels[..., 3] > 0
    pixels = lit(streaked(pixels, solid), solid)
    pixels[~solid] = 0

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


if __name__ == '__main__':
    import sys
    door = blind_door()
    page = Image.new('RGBA', (door.width + 16, door.height + 8), (150, 168, 166, 255))
    page.alpha_composite(door, (8, 8))
    page.resize((page.width * 8, page.height * 8), 0).save(sys.argv[1])
