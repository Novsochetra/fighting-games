"""What grows, sleeps, burns and was built in the chimney, laid on its bare rock."""
import numpy as np

from pb_kit_cave_matter import noise, on_ramps
from pb_rides_draw import ROOT, coloured, set_on, stamp
from pb_rides_hoist_wall import LANDING, SIZE
from pb_rides_landing import guides, landing, lantern, niche, post, sacks
from pb_rides_matter import GUANO, PALE
from pb_rides_roost import colonies, drawn
from pb_rides_roots import FAR, roots

# colonies: from column, to column, first row, how many ranks deep, whether they are the small far ones
COLONIES = ((232, 272, 866, 4, False), (232, 262, 994, 3, False), (428, 456, 880, 2, False), (430, 462, 950, 4, False), (424, 440, 1040, 2, False),
            (286, 376, 834, 9, True), (278, 330, 904, 7, True), (334, 392, 940, 11, True), (282, 348, 996, 8, True), (346, 386, 1046, 5, True),
            (88, 160, 838, 5, False), (22, 76, 926, 6, False), (146, 200, 1018, 5, False), (490, 566, 834, 5, False), (584, 646, 896, 6, False), (500, 552, 992, 6, False))
BACK_ROOTS = ((286, 206, 6, -0.01, 190, 3), (316, 206, 3.6, 0.03, 130, 14), (350, 206, 6.4, 0.01, 210, 8), (382, 206, 4, -0.02, 150, 21))
NEAR_ROOTS = ((176, 206, 8, 0.03, 220, 31), (120, 206, 5, 0.02, 170, 44), (60, 206, 6, -0.02, 180, 47), (226, 206, 6, 0.012, 168, 90),
              (438, 206, 7.6, -0.012, 214, 52), (492, 206, 5.6, -0.03, 190, 66), (556, 206, 7, 0.02, 230, 71), (622, 206, 5, -0.02, 170, 85))
# out of the joints of the well, thin and dry
JOINT_ROOTS = ((466, 28, 2.6, 0.03, 120, 17), (548, 92, 2.2, -0.02, 96, 38), (628, 12, 3, -0.03, 150, 61), (206, 40, 2.6, -0.02, 120, 73), (90, 70, 2.4, 0.03, 100, 82))
NICHE = (478, 560)
LANDINGS = ((142, 268, 'left'), (396, 540, 'right'))


def droppings(size, bats, seed):
    """What the bats leave: pale crusts on the rock under every colony, run down in streaks."""
    random = np.random.default_rng(seed)
    tones = np.full((size[1], size[0]), np.nan)
    for x, row, small in bats:
        if random.random() < 0.45:
            start, long = row + int(random.integers(13, 40)), int(random.integers(5, 34))
            for step in range(long):
                at = x + 3 + round(np.sin((row + step) / 9))
                if start + step < size[1] and at < size[0]:
                    tones[start + step, at:at + (2 if step < long / 3 and not small else 1)] = 4.6 - step / long * 2.4 - small * 1.2

    return coloured(tones, GUANO)


def veils(size, spots, lime, seed):
    """Flowstone run down over the slate from the limestone's own foot: [x, wide, long]."""
    tones, random = np.full((size[1], size[0]), np.nan), np.random.default_rng(seed)
    thread, foot = noise((size[0], 64), (3, 64), seed)[0], size[1] - 1 - lime[::-1].argmax(0)
    for x, wide, long in spots:
        for column in range(x - wide, x + wide):
            share = abs(column - x) / wide
            reach = int(long * (1 - share ** 1.3) * (0.3 + 0.7 * random.random())) + 12
            down, start = np.arange(reach), foot[column] - 10
            light = 4.7 - (column - x) / wide * 1.8 + thread[column] * 0.9
            ripple = np.sin(down / 6.5 + thread[column] * 3) * 0.6
            tones[start:start + reach, column] = light + ripple - down / reach * 2.6

    return coloured(tones, PALE)


def jointed(spots):
    """Roots out of the joints between the well's stones: lost in the joint's own dark where they begin."""
    hung = roots(SIZE, spots)
    for x, row, *_ in spots:
        near = hung[row - 3:row + 9, x - 9:x + 10]
        near[..., :3] = (near[..., :3] * np.interp(np.arange(12), (0, 3, 11), (0.3, 0.4, 1))[:, None, None]).astype(np.uint8)

    return on_ramps(hung, [ROOT, FAR])


def dressed(picture, marks):
    """The wall with everything that never moves on it; the bats come after, on pictures of their own."""
    bats = colonies(np.random.default_rng(77), COLONIES)
    set_on(picture, veils(SIZE, ((446, 17, 130), (190, 13, 84), (566, 22, 110), (78, 18, 74), (306, 15, 60)), marks['lime'], 9), 0, 0)
    stamp(picture, droppings(SIZE, bats, 5), 0, 0)
    for hung in (roots(SIZE, BACK_ROOTS, 'far'), roots(SIZE, NEAR_ROOTS)):
        # they come out from under the well's last course
        hung[marks['well']] = 0
        set_on(picture, hung, 0, 0)
    set_on(picture, jointed(JOINT_ROOTS), 0, 0)
    set_on(picture, niche(), *NICHE)
    guides(picture)
    for left, right, inner in LANDINGS:
        landing(picture, left, right, LANDING, inner)
    furnished(picture)

    return picture, bats


def furnished(picture):
    """The landing's own things: posts under a beam with a lantern, sacks of guano waiting."""
    heap = sacks()
    post(picture, 164, LANDING - 58, LANDING)
    lantern(picture, 150, LANDING - 38, 14)
    set_on(picture, heap, 178, LANDING - heap.shape[0])
    post(picture, 508, LANDING - 62, LANDING, seed=9)
    lantern(picture, 494, LANDING - 40, 16)
    set_on(picture, heap[:, ::-1], 456, LANDING - heap.shape[0])


def asleep(bats, light, frame):
    """One frame of the colonies: the first three hardly stir, the others turn to look."""
    return drawn(SIZE, bats, light, (0.1, 0.34, 0.5, 0.3)[frame], 40 + frame)
