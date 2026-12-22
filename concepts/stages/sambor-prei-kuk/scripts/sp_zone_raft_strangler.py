"""The tree the old moat hands over to the causeway behind, unlike the forest's great trunks: a sugar palm a strangler
fig has taken. The palm stands straight in the middle (it covers the line the scenes change on, top to bottom), the
fig's roots lie crossed over it and stand off it on legs of their own, daylight between them, and its bough carries leaves and
lets roots down that never reached the ground.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_strangler.py      raft-trunk-far.png
"""
import numpy as np

from sp_layers_west_kit import finished, image
from sp_zone_raft_near import crown, landing_front
from sp_zone_raft_plants import sedge
from sp_zone_raft_trunks import HEIGHT, MOSS, SHADED, SHADOW

WIDTH, AXIS = 392, 300
PALM = [(12, 28, 36), (20, 42, 50), (32, 58, 62), (52, 78, 74), (92, 106, 84), (150, 146, 102)]
FIG = [(20, 40, 48), (44, 66, 68), (82, 92, 82), (126, 124, 98), (174, 162, 118), (222, 206, 152)]
# what stands behind the palm lies in its shade
FIG_FAR = [(14, 32, 40), (26, 50, 56), (44, 68, 68), (68, 88, 78), (100, 108, 84), (136, 134, 96)]


def smooth(points, count=160):
    """a curve through `points` [(x, y, how thick)]"""
    points = np.array([points[0], *points, points[-1]], float)
    out = []
    for before, start, end, after in zip(points, points[1:], points[2:], points[3:]):
        t = np.linspace(0, 1, count, endpoint=False)[:, None]
        out.append(0.5 * (2 * start + (end - before) * t + (2 * before - 5 * start + 4 * end - after) * t ** 2
                          + (3 * start - before - 3 * end + after) * t ** 3))

    return np.concatenate(out)


def strand(out, points, tones, seed=0, shade=True):
    """one root or bough: round, the sun on its upper left, its shadow on what it lies over at the lower right"""
    height, width = out.shape[:2]
    ys, xs = np.mgrid[0:height, 0:width]
    near, across, along = np.full((height, width), 9.0), np.zeros((height, width)), np.zeros((height, width))
    path = smooth(points)
    for i, (x, y, thick) in enumerate(path[::4]):
        y0, y1, x0, x1 = (int(v) for v in (max(0, y - thick - 1), min(height, y + thick + 2), max(0, x - thick - 1), min(width, x + thick + 2)))
        if y0 >= y1 or x0 >= x1:
            continue

        box = np.s_[y0:y1, x0:x1]
        dx, dy = (xs[box] - x) / thick, (ys[box] - y) / thick
        far = np.hypot(dx, dy)
        closer = far < near[box]
        near[box] = np.where(closer, far, near[box])
        across[box] = np.where(closer, dx * 0.86 + dy * 0.5, across[box])
        along[box] = np.where(closer, i, along[box])

    on = near <= 1.02
    if shade:
        cast = np.zeros_like(on)
        cast[1:, 1:] = on[:-1, :-1]
        cast[1:, 2:] |= on[:-1, :-2]
        cast &= ~on & (out[..., 3] > 0)
        out[cast] = (*SHADOW, 255)

    # furrows run along it and wander, and here and there an old scar goes round it
    thin = max(thick for *_, thick in points) < 2
    furrow = np.sin(across * 8 + np.sin(along * 0.11 + seed) * 1.7 + seed)
    grain = np.where(furrow < -0.8, -0.9, np.where(furrow > 0.86, 0.6, 0)) - (np.sin(along * 0.17 + seed * 3 + across * 1.4) > 0.955)
    grain = 0 if thin else grain
    tone = np.clip(np.rint(2.9 - 2.9 * across + grain), 0, 5).astype(int)
    out[on] = np.concatenate([np.array(tones, float)[tone[on]], np.full((on.sum(), 1), 255.0)], axis=1)


def palm(out):
    # ringed where its leaves have dropped, each ring sagging toward the eye
    for y in range(HEIGHT):
        half = 9 + (y / HEIGHT) ** 3 * 4 + 0.5 * np.sin(y / 5)
        middle = AXIS + 1.5 * np.sin(y / 60)
        for x in range(round(middle - half), round(middle + half) + 1):
            across = (x - middle) / half
            ring = (y + round(2.2 * across ** 2) + x // 5 % 2) % 6
            tone = 2.6 - 2.5 * across - (ring == 0) * 1.3 + (ring == 1) * 0.6
            out[y, x] = (*PALM[int(np.clip(round(tone), 0, 5))], 255)


# (points from where it leaves the fig's heart to where it ends, each with how thick it is there)
BEHIND = [
    [(300, 66, 6), (284, 96, 5), (270, 140, 4.4), (262, 178, 5), (246, 214, 6)],
    [(302, 82, 6), (318, 112, 5), (330, 150, 4.4), (334, 184, 5), (349, 216, 6)],
    [(296, 112, 4), (282, 142, 3), (281, 172, 3), (272, 216, 4)],
    [(306, 130, 4), (318, 152, 3), (318, 180, 3), (327, 216, 4)],
]
OVER = [
    [(309, 0, 3), (307, 26, 4), (295, 58, 5), (305, 92, 5), (296, 128, 5), (304, 166, 5), (314, 190, 6), (322, 218, 7)],
    [(292, 20, 3), (303, 50, 5), (308, 78, 5), (296, 104, 5), (306, 138, 5), (296, 170, 6), (286, 194, 7), (272, 219, 8)],
    [(304, 96, 3), (291, 118, 4), (290, 150, 4), (292, 184, 5), (295, 219, 7)],
]
# across from a leg to the palm, never two level
BRACES = [[(272, 134, 2.4), (284, 122, 3), (294, 104, 3)], [(330, 158, 2.4), (318, 138, 2.6), (306, 122, 3)], [(264, 180, 2.2), (276, 160, 2.4), (292, 152, 3)]]
# each is one of the roots, grown on upward
BOUGH = [(310, 150, 2), (303, 120, 5), (303, 88, 7.5), (292, 58, 8.4), (268, 40, 7), (236, 34, 5), (204, 24, 3)]
FORK = [(289, 132, 2), (296, 100, 5), (304, 66, 7), (317, 40, 6), (338, 24, 4.4), (366, 12, 2.6)]
# let down from the bough, never reached the ground: (x, first row, last row, how thick, how it swings aside)
LET_DOWN = [(272, 40, 118, 1.3, -4), (262, 40, 150, 1.6, 3), (252, 38, 96, 1.0, -2), (240, 36, 128, 1.4, -3), (226, 32, 84, 1.0, 2), (331, 26, 92, 1.2, 3)]


def let_down(out, x, first, last, thick, aside):
    middle = (first + last) / 2
    strand(out, [(x, first, thick), (x + aside, middle, thick), (x, last, max(0.7, thick - 0.5))], FIG, seed=x, shade=False)
    # its end frayed into three
    for dx, long in ((-2, 5), (0, 8), (2, 6)):
        for i in range(long):
            y, column = last + i, x + round(dx * i / long)
            if y < HEIGHT:
                out[y, column] = (*FIG[2 if i < long - 2 else 3], 255)


def mossed(out, cushions, seed):
    rng = np.random.default_rng(seed)
    for x, y, long in cushions:
        for i in range(long):
            column = np.nonzero(out[y + i, x - 9:x + 9, 3])[0]
            for dx in column[:int(rng.integers(1, 5))]:
                out[y + i, x - 9 + dx] = (*MOSS[2 if dx == column[0] else 1 if rng.random() < 0.6 else 0], 255)


def fig():
    out = np.zeros((HEIGHT, WIDTH, 4))
    for number, points in enumerate(BEHIND):
        strand(out, points, FIG_FAR if number > 1 else FIG, seed=number)

    palm(out)
    for box in LET_DOWN:
        let_down(out, *box)

    for number, points in enumerate([*BRACES, OVER[0], FORK, OVER[2], BOUGH, OVER[1]]):
        strand(out, points, FIG, seed=11 + number)

    mossed(out, [(262, 172, 9), (286, 48, 6), (292, 142, 12), (334, 170, 8)], 5)

    return image(out)


def main():
    picture = landing_front(WIDTH)
    picture.alpha_composite(crown(210, 40, 33), (140, 0))
    for number, (x, foot, tall) in enumerate(((258, 216, 11), (284, 214, 9), (310, 216, 12), (338, 215, 10))):
        grown = sedge(tall, 20 + number, 13, SHADED)
        picture.alpha_composite(grown, (x - grown.width // 2, foot - grown.height))

    picture.alpha_composite(fig())
    for x, *leaves in ((176, 76, 44, 34), (330, 62, 34, 41)):
        picture.alpha_composite(crown(*leaves), (x, 0))

    return finished(picture, 'raft-trunk-far')


if __name__ == '__main__':
    main()
    print('raft-trunk-far')
