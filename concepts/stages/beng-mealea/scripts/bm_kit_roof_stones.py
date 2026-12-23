"""One carved roof stone and the courses they lie in. Each stone is cut with ribs of its own width, its
lower end a roll that breaks into a round end for every rib, and it laps over the course under it and
throws a hard shade on it. Courses have sagged, some stones have slid, a few are plain where the carving
has scaled off."""
import numpy as np

from bm_kit_matter import noise

TALL, LAP = 15, 4
# across a rib from its furrow, by how wide the rib is
RIBS = {
    5: (-2.1, 1.0, 0.7, -0.1, -0.9),
    6: (-2.1, 1.0, 0.9, 0.3, -0.3, -1.0),
    7: (-2.2, 0.8, 1.1, 0.6, 0.1, -0.4, -1.1),
    8: (-2.3, 0.7, 1.1, 0.8, 0.3, -0.1, -0.6, -1.2),
}
# the rows of a stone's foot: a groove, the roll in the light, its underside
FOOT = (-1.2, 1.1, 0.5, -0.5)
CAST = ((1, 2.8), (2, 1.8), (3, 0.8))


def roof_stone(wide, random):
    """One stone on the flat, a part of its ribs worn flat if it is an old one."""
    pitch = int(random.choice([size for size in RIBS if wide >= 2 * size]))
    ribs = max(2, round(wide / pitch))
    across = (np.arange(wide) * ribs / wide % 1 * pitch).astype(int)
    profile = np.array(RIBS[pitch])[across]
    out = np.repeat(profile[None], TALL + LAP, 0)
    if random.random() < 0.3:
        first, long = int(random.integers(0, wide // 2)), int(random.integers(wide // 4, wide // 2))
        out[LAP:-6, first:first + long] *= 0.3

    out[-4:] = np.array(FOOT)[:, None] + out[-4:] * np.array((0.5, 0.45, 0.45, 0.4))[:, None]
    furrow = across == 0
    out[-3:, furrow] = -2.4
    out[-1, across == pitch - 1] = -2.6
    # its first furrow stays dark: a lit joint would run down the ribs like paint
    out[:-4, 0] = np.minimum(out[:-4, 0], -1.4)
    out[:, -1] = -2.8

    return out + 3.9 + float(np.clip(random.normal(0, 0.4), -0.7, 0.6))


def course_of(left, right, random):
    """One course as (first column, how wide, how far down from its place)."""
    out, sag = [], 0
    while left < right:
        wide = int(random.choice((23, 27, 32, 36, 41, 47)))
        wide = right - left if right - left - wide < 18 else wide
        sag = int(np.clip(sag + random.choice((-1, 0, 0, 0, 1)), 0, 2))
        slid = int(random.choice((2, 3))) if random.random() < 0.1 else 0
        out.append((left, wide, sag + slid))
        left += wide

    return out


def slope(tones, labels, field, random):
    """The courses of one stretch of roof, `field` as (left, right, the row its ribs end on, the highest
    row it shows), over whatever is there, the lowest course first."""
    left, right, foot, top = field
    row = foot
    while row > top - TALL:
        for first, wide, down in course_of(left, right, random):
            art = roof_stone(wide, random)
            rows = np.arange(row + down - len(art), row + down)
            keep = (rows >= max(top, 0)) & (rows < foot + 1)
            place = np.ix_(rows[keep], np.arange(first, first + wide))
            shade_on(tones, (row + down, first, wide), foot)
            tones[place] = art[keep]
            labels[place] = labels.max() + 1

        row -= TALL


def shade_on(tones, spot, foot):
    row, first, wide = spot
    for down, dark in CAST:
        if row + down - 1 < foot:
            at = tones[row + down - 1, first:first + wide]
            at[:] = np.maximum(at - dark, 0.6)


def weathered(tones, seed):
    """Two sizes of worn patch over the whole slope, with clean edges."""
    size = tones.shape[::-1]
    wear = noise(size, (9, 4), seed) + noise(size, (4, 3), seed + 1) * 0.5

    return tones + np.select([wear > 0.66, wear < -0.74], [0.7, -0.8], 0)
