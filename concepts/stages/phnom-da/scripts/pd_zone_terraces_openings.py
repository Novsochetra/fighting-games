"""Holes in a brick wall: round vaults with their rings and the order set back in them, and the bricks that
are gone round a break."""
import numpy as np

from pd_kit_terrace import BRICK
from pd_zone_terraces_wall import GOLD, GROUND, grown, shifted

RIM = 0.2


def vault(wall, middle, wide, spring, crown, ring=6, order=5, gold=0):
    """A round opening `wide` across from pier to pier, its sides upright under rise `spring`, its top
    at rise `crown`; a ring of bricks on end round it, and a second order set back inside."""
    half, tall = wide / 2, crown - spring
    across = wall.x + 0.5 - middle
    up = GROUND - wall.row - 0.5 - spring

    def inside(by):
        round_top = (across / (half + by)) ** 2 + (np.maximum(up, 0) / (tall + by)) ** 2 < 1

        return round_top & (np.abs(across) < half + by)

    arch_ring(wall, inside(ring) & ~inside(0) & (up > 0) & wall.solid, across, up, (half + ring / 2, tall + ring / 2))
    set_back(wall, inside(0) & ~inside(-order) & wall.solid, across, up, half)
    wall.solid &= ~inside(-order)
    edges(wall, inside(-order), inside(0), across, gold)


def arch_ring(wall, mask, across, up, size, colours=BRICK):
    half, tall = size
    turn = np.arctan2(up / tall, across / half) / np.pi
    count = max(9, int(np.pi * (half + tall) / 2 / 5.5) // 2 * 2 + 1)
    place = np.clip(turn, 0, 0.9999) * count
    own = wall.random.normal(0, 0.5, count + 1)[place.astype(int)]
    part = place % 1
    width = np.pi * (half + tall) / 2 / count
    tones = 4.2 + own + (turn - 0.35) * 1.3
    tones = np.where((1 - part) * width < 1.0, tones + 0.9, tones)
    tones = np.where(part * width < 1.0, 0.9, tones)
    wall.lay(mask, tones, colours)
    outer = mask & ~shifted(mask, (1, 0)) | mask & ~shifted(mask, (0, 1)) | mask & ~shifted(mask, (0, -1))
    wall.lay(outer & (wall.stone >= 0) & ~shifted(mask, (1, 0)), np.full(mask.shape, 5.6), colours, 0.7)
    rim = grown(mask, 1) & ~mask & wall.solid & (up > 1)
    wall.darken(rim, 0.5)


def set_back(wall, mask, across, up, half):
    """The order behind the ring: in the ring's shadow on its left and top, in the light on its right."""
    lit = np.clip(across / half, -1, 1)
    course = (wall.row % 5 == 4) | ((wall.x + (wall.row // 5) * 5) % 9 == 0)
    tones = 1.7 + np.where(up > 0, lit * 0.9, np.where(lit > 0, 1.3, -0.2)) + wall.random.normal(0, 0.25, mask.shape)
    wall.lay(mask, np.where(course, tones - 0.8, tones), BRICK)


def edges(wall, hole, front, across, gold):
    """The pier on the opening's right turns its lit side to it, the pier on its left its dark one."""
    lit = wall.solid & ~hole & shifted(hole, (0, 1)) & (across > 0)
    dark = wall.solid & ~hole & shifted(hole, (0, -1))
    wall.lay(lit, np.full(hole.shape, 3.9), BRICK)
    wall.lay(dark, np.full(hole.shape, RIM), BRICK)
    front_lit = wall.solid & ~front & shifted(front, (0, 1)) & (across > 0)
    brick_edge(wall, front_lit, gold)


def brick_edge(wall, line, gold=0):
    """An upright edge turned to the light: brick ends long and short in turn, each brighter than the
    wall by its own share, its corner brightest, and some that the weather has dulled."""
    wall.darken(line & wall.blocks & (wall.random.random(line.shape) < 0.8), 0.3, (208, 142, 104))
    line = line & ~wall.blocks
    course = wall.course()
    count = course.max() + 1
    own = wall.random.uniform(0.1, 1, count) * (wall.random.random(count) > 0.2)
    long = np.where(np.arange(count) % 2, wall.random.integers(8, 12, count), wall.random.integers(3, 6, count))
    joint = wall.is_joint()
    for step in range(12):
        here = shifted(line, (0, step)) & wall.solid & ~joint & (step < long[course])
        last = here & (step == long[course] - 1)
        wall.darken(last, 0.35)
        bright = here & ~last
        glow = (own[course] * (0.24 if step else 0.48))[bright][:, None]
        wall.rgb[bright] += (np.array((226, 158, 112)) - wall.rgb[bright]) * glow
    if gold:
        wall.lay(line & ~joint & (own[course] > 0.35), np.where(own[course] > 0.7, 3, 2), GOLD, gold)


def broken(wall, mask, share=0.5):
    """The bricks in `mask` are gone, whole ones; the ones left round the hole show their ends."""
    ramp = wall.matter.get('ramp', BRICK)
    gone = wall.whole_bricks(mask, share) & wall.solid
    wall.solid &= ~gone
    under = wall.solid & shifted(gone, (-1, 0))
    above = wall.solid & shifted(gone, (1, 0))
    wall.lay(under, np.full(mask.shape, RIM), ramp, 0.85)
    wall.darken(wall.solid & shifted(gone, (-2, 0)) & ~under, 0.4)
    wall.lay(above, np.full(mask.shape, 5.4), ramp, 0.8)
    wall.lay(wall.solid & shifted(gone, (0, 1)), np.full(mask.shape, 5.0), ramp, 0.8)
    wall.lay(wall.solid & shifted(gone, (0, -1)), np.full(mask.shape, 0.4), ramp, 0.8)


def hung(wall, area):
    """In `area` a brick holds only by the course over it: what has none there falls too."""
    borne(wall, area, 1)


def rests(wall, area):
    """In `area` a brick stands only on the course under it."""
    borne(wall, area, -1)


def borne(wall, area, down):
    ids, place = np.unique(wall.stone, return_inverse=True)
    place = place.reshape(wall.stone.shape)
    # at the picture's own end there is always something that bears it
    beside = shifted(np.ones_like(wall.solid), (down, 0))
    for _ in range(10):
        edge = area & wall.solid & beside & (place != np.roll(place, down, axis=0))
        whole = np.bincount(place[edge], minlength=len(ids))
        held = np.bincount(place[edge & shifted(wall.solid, (down, 0))], minlength=len(ids))
        loose = (whole > 0) & (held < whole * 0.5)
        wall.solid &= ~(loose[place] & area)
