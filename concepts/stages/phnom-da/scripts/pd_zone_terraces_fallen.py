"""What has come down on the Brick Terraces and lies where it fell, each piece turned as it landed: single
bricks and blocks, a lump of wall that still holds together, and a length of a vault's ring. The light comes
from the upper left whatever way a piece lies."""
import numpy as np

from pd_kit_matter import noise
from pd_kit_terrace import BRICK, MOSS
from pd_zone_terraces_wall import shifted

LIGHT = np.array((-0.6, -0.8))
COURSES = (6, 5, 5)


def field(pixels):
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]].astype(float)

    return columns, rows


def lay(pixels, mask, tones, colours):
    steps = np.clip(np.round(tones), 0, len(colours) - 1).astype(int)
    pixels[mask, :3], pixels[mask, 3] = colours[steps[mask]], 255


def turned(pixels, spot, degrees):
    """Each pixel's place along and down a piece whose middle is at `spot`, and how much its four sides see of
    the light: the end it starts at, the end it stops at, its top, its bed."""
    columns, rows = field(pixels)
    across, down = columns - spot[0], rows - spot[1]
    turn = np.radians(degrees)
    way, up = np.array((np.cos(turn), np.sin(turn))), np.array((np.sin(turn), -np.cos(turn)))
    glow = [float(side @ LIGHT) for side in (-way, way, up, -up)]

    return across * way[0] + down * way[1], -(across * up[0] + down * up[1]), glow


def edged(tones, along, down, half, glow):
    """The outer pixel of each side, by how it is turned to the light."""
    (long, tall), (start, stop, top, bed) = half, glow
    for near, share in ((along + long, start), (long - along, stop), (tall - down, bed), (down + tall, top)):
        tones[near < 1] = 3.4 + share * 2.3

    return tones


def loose(pixels, spot, size, degrees, colours=BRICK, base=3.4):
    """One brick or block, `size` long and tall."""
    along, down, glow = turned(pixels, spot, degrees)
    half = size[0] / 2, size[1] / 2
    grain = noise(tuple(max(side, 32) for side in pixels.shape[1::-1]), (4, 3), int(spot[0] * 7 + spot[1]))
    tones = base + grain[:pixels.shape[0], :pixels.shape[1]] * 0.5
    corner = np.abs(along) + np.abs(down) > half[0] + half[1] - 1.2
    lay(pixels, (np.abs(along) < half[0]) & (np.abs(down) < half[1]) & ~corner, edged(tones, along, down, half, glow), colours)


def lump(pixels, spot, size, degrees, seed=1):
    """Courses that came down in one piece: bricks in bond, each course broken off at a length of its own."""
    random = np.random.default_rng(seed)
    along, down, glow = turned(pixels, spot, degrees)
    long, tall = size[0] / 2, size[1] / 2
    beds = np.cumsum([0, *(COURSES * 3)])
    course = np.clip(np.searchsorted(beds, down + tall, 'right') - 1, 0, 8)
    starts, stops = random.uniform(0, 5, 9)[course], random.uniform(0, 6, 9)[course]
    inside = (along > -long + starts) & (along < long - stops) & (np.abs(down) < tall)
    shift = np.array([(i % 2) * 6 + random.integers(0, 4) for i in range(9)])[course]
    brick = np.floor((along + long + shift) / 11).astype(int)
    own = random.normal(0, 0.55, (9, 12))[course, np.clip(brick, 0, 11)]
    tones = 3.3 + own
    tones[(along + long + shift) % 11 < 1] = 0.9
    tones[(down + tall - beds[course] < 1) & (course > 0)] = 0.9
    lit = inside & ~shifted(inside, (1, 0)) | inside & ~shifted(inside, (0, 1))
    dark = inside & ~shifted(inside, (-1, 0)) | inside & ~shifted(inside, (0, -1))
    tones[dark] = 0.8
    tones[lit] = 5.2 + glow[2] * 0.4
    lay(pixels, inside, tones, BRICK)


def length_of_ring(pixels, middle, reach, turns, seed=1):
    """A length of a vault's ring with the order that was set back in it, from one angle to another in degrees,
    0 to the right and 90 down: round `middle`, its inner edge `reach` from it, its two ends broken."""
    random = np.random.default_rng(seed)
    columns, rows = field(pixels)
    across, down = columns - middle[0], rows - middle[1]
    far, angle = np.hypot(across, down), np.degrees(np.arctan2(down, across)) % 360
    wide = np.degrees(5.6 / (reach + 8))
    place = (angle - turns[0]) / wide
    count = int((turns[1] - turns[0]) / wide)
    stone = np.clip(np.floor(place).astype(int), 0, count - 1)
    own = random.normal(0, 0.5, count)[stone]
    glow = (across * LIGHT[0] + down * LIGHT[1]) / np.maximum(far, 1)
    outer = reach + 12 - np.where((stone == 0) | (stone == count - 1), 3, 0) - (random.random(count) < 0.25)[stone]
    held = (place >= 0) & (place < count)
    ring, back = held & (far >= reach + 5) & (far < outer), held & (far >= reach) & (far < reach + 5) & (stone > 0)
    part = place % 1 * 5.6
    tones = 3.9 + own + glow * 0.5
    tones[far > outer - 1] = (3.4 + glow * 2.2)[far > outer - 1]
    tones[part < 1] = 0.8
    lay(pixels, ring, tones, BRICK)
    set_back = 2.1 + own * 0.5 - glow * 1.2
    set_back[(part + 2.8) % 5.6 < 1] = 0.6
    set_back[far < reach + 1] = (3.0 - glow * 1.6)[far < reach + 1]
    lay(pixels, back, set_back, BRICK)
    pixels[back & (far >= reach + 4), :3] = BRICK[0]


def greened(pixels, seed=5, share=0.62):
    """Moss on what faces up, where the rain has lain."""
    solid = pixels[..., 3] == 255
    top = solid & ~shifted(solid, (1, 0))
    grain = noise(tuple(max(side, 32) for side in pixels.shape[1::-1]), (6, 5), seed)[:pixels.shape[0], :pixels.shape[1]]
    for by in range(3):
        green = shifted(top, (by, 0)) & solid & (grain > share + by * 0.28)
        lay(pixels, green, np.full(green.shape, 4.0 - by), MOSS)


def soaked(pixels, row, rise=3, colour=(38, 24, 20)):
    """Dark and wet from `rise` rows over the flood's first line, `row`, on down."""
    wet = pixels[row - rise:]
    wet[..., :3] += (np.array(colour, float) - wet[..., :3]) * 0.34


def shaded(pixels, wall, reach=3, ink=(28, 16, 16, 118)):
    """The shade a piece throws to its lower right, on what `wall` says stands behind it."""
    solid = pixels[..., 3] == 255
    cast = np.zeros_like(solid)
    for step in range(1, reach + 1):
        cast |= shifted(solid, (step, step))
    pixels[cast & ~solid & wall] = ink
