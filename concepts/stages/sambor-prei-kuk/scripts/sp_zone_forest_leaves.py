"""The leaves of the Dry Forest's crowns, laid a hand at a time as the painted trees behind them have it: a hand
is six to eight blunt leaves round one stalk, all of one tone, and a crown is a dark mass, dim hands over all
of it and down past its hem, then clumps of lit ones, gold on the upper left of each clump and going olive and
cool teal toward its lower right, so the dark shows between one clump and the next."""
import numpy as np

from sp_zone_forest_ink import put

# from the dark between the leaves to the gold on them; the same steps going cool where the crown turns away
SUNNY = ['1b2425', '2a312a', '43402a', '665630', '8f743a', 'b59248', 'd6b362', 'f0d78f']
COOL = ['161f24', '1d2d32', '2b4245', '3c5650', '55695a', '78805c', '9c9860', 'c0b270']


def leaf(array, base, angle, long, tone):
    """one leaf: narrow at its stalk, widest past its middle, blunt at its point"""
    ux, uy = np.cos(angle), np.sin(angle)
    reach = int(long) + 2
    for dy in range(-reach, reach + 1):
        for dx in range(-reach, reach + 1):
            along = dx * ux + dy * uy
            half = 0.5 + 0.72 * np.sin(np.pi * min(1, max(0, along / long)) ** 1.3)
            if 0 <= along <= long and abs(dx * uy - dy * ux) <= half:
                put(array, round(base[0]) + dx, round(base[1]) + dy, tone)


def hand(array, at, tones, chance, *, down=np.pi / 2, long=8.0, spread=4.2):
    """a hand of leaves drooping round `down`; `tones` are the hand's own and its tips' in the sun"""
    count = chance.choice([5, 6, 6, 7])
    for i in range(count):
        share = i / (count - 1) - 0.5
        angle = down + share * spread + chance.uniform(-0.15, 0.15)
        reach = long * (1.12 - abs(share) * 0.75) * chance.uniform(0.85, 1.12)
        leaf(array, at, angle, reach, tones[0])
        # a leaf that points up or left has the sun on its end
        if np.cos(angle) + np.sin(angle) < 0.35:
            tip = (at[0] + np.cos(angle) * (reach - 1), at[1] + np.sin(angle) * (reach - 1))
            put(array, round(tip[0]), round(tip[1]), tones[1])


def toned(ramp, tone):
    step = int(np.clip(tone, 0, len(ramp) - 1))

    return ramp[step], ramp[min(step + 1, len(ramp) - 1)]


def hem(shape, x, seed):
    """how far down a crown's leaves come at a column: a lobe, uneven, never the same twice"""
    at, half, depth = shape
    share = (x - at) / half
    if abs(share) >= 1:
        return 0

    return depth * (1 - abs(share) ** 2.4) ** 0.65 * (1 + 0.12 * np.sin(x / 7.1 + seed) + 0.1 * np.sin(x / 17.3 + seed * 2.7))


def under(array, shape, seed, chance):
    """the dark of a crown and the dim hands over it"""
    at, half, depth = shape
    for x in range(at - half, at + half):
        for y in range(int(hem(shape, x, seed) - 7)):
            put(array, x, y, SUNNY[0] if x < at else COOL[0])

    for y in np.arange(depth, -6, -5.5):
        for x in np.arange(at - half + chance.uniform(0, 6), at + half, 8):
            px, py = x + chance.uniform(-2, 2), y + chance.uniform(-2, 2)
            if py <= hem(shape, px, seed) - 6:
                ramp = COOL if (px - at) / half > chance.uniform(-0.5, 0.4) else SUNNY
                hand(array, (px, py), toned(ramp, chance.choice([1, 1, 2, 2, 3])), chance, long=chance.uniform(7, 8.6))


def clump(array, at, size, light, chance, cool):
    """lit hands lying close together, brightest at the upper left: `light` is that one's tone"""
    wide, tall = size
    for dy in np.arange(tall, -tall - 0.1, -5.6):
        reach = wide * max(0.25, 1 - (dy / (tall + 2)) ** 2) ** 0.5
        for dx in np.arange(-reach, reach + 1, 9.5):
            sun = -0.7 * dx / wide - 0.7 * dy / tall
            tone = round(light - 1.5 + 1.7 * sun + chance.uniform(-0.5, 0.5))
            ramp = COOL if dx / wide + cool > chance.uniform(0.35, 0.9) else SUNNY
            spot = (at[0] + dx + chance.uniform(-1.6, 1.6), at[1] + dy + chance.uniform(-1.2, 1.2))
            hand(array, spot, toned(ramp, max(2, tone)), chance, down=np.pi / 2 - 0.5 * dx / wide, long=chance.uniform(7, 9))


def crown(array, shape, seed, chance, *, bright=0.0):
    """one crown hanging from over the picture: `shape` is (its middle, half its width, its depth)"""
    at, half, depth = shape
    under(array, shape, seed, chance)
    for number, y in enumerate(np.arange(depth - 13, -8, -13)):
        for x in np.arange(at - half + 12 + (number % 2) * 13, at + half - 8, 27):
            px, py = x + chance.uniform(-5, 5), y + chance.uniform(-4, 3)
            if py > hem(shape, px, seed) - 11:
                continue

            across, up = (px - at) / half, 1 - py / depth
            light = 3.7 + 2.1 * up - 1.4 * across + bright + chance.uniform(-0.8, 0.8)
            clump(array, (px, py), (chance.randint(9, 13), chance.randint(5, 7)), light, chance, cool=0.35 * across - 0.1 * up)


# one small leaf off a twig, outward and down to its point: (across, down, in the sun)
LEAFLET = ((1, -1, 1), (2, -1, 1), (3, 0, 1), (2, 0, 0), (1, 0, 0), (4, 1, 1), (3, 1, 0), (2, 1, 0), (4, 2, 0), (3, 2, 0), (5, 3, 0), (5, 4, 0))


def leaflet(array, at, side, tones):
    for dx, dy, sunny in LEAFLET:
        put(array, round(at[0]) + dx * side, round(at[1]) + dy, tones[1 if sunny else 0])


def hanging(array, at, length, chance, *, lean=0.0):
    """a thin twig coming down out of the leaves, single leaves on it at uneven steps, dimmer toward its end"""
    x, y = at
    due = chance.randint(5, 12)
    for i in range(length):
        put(array, round(x), round(y + i), '5c4a30' if i % 4 else '7a6038')
        x += lean + 0.35 * np.sin(i / 4.0)
        if i != due and i < length - 1:
            continue

        due += chance.randint(4, 9)
        side = -1 if i % 2 else 1
        leaflet(array, (x, y + i), side, toned(SUNNY if side < 0 else COOL, 5 - 2 * i // length))
        if i == length - 1 or chance.random() < 0.4:
            leaflet(array, (x, y + i - 1), -side, toned(COOL if side < 0 else SUNNY, 4 - i // length))
