"""The tree the forest ends behind (its `cutAt`), so it hands over to the old moat behind a solid thing and not by a
cross-fade: forked low, its right limb straight over the line the scenes change on, its left one leaning back over the
forest, on plank roots, brown in the morning's light, unlike the dark straight trunk by the bell a screen on. A young
strangler fig has seeded itself in its fork and lets its first roots down the bole.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_forked.py      raft-trunk-entry.png
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import finished, image
from sp_zone_raft_leaves import BROAD, NEAR, clump, settled
from sp_zone_raft_near import crown
from sp_zone_raft_plants import sedge
from sp_zone_raft_strangler import smooth
from sp_zone_raft_trunks import HEIGHT, SHADED

# the line the scenes change on stands `AXIS` columns along the picture
WIDTH, AXIS = 320, 200
BARK = [(24, 38, 46), (42, 54, 58), (70, 70, 62), (106, 90, 66), (148, 120, 80), (194, 162, 106), (228, 200, 142)]
# the side turned from the sun, in the light the water throws up
COOL = [(24, 38, 46), (38, 54, 58), (56, 71, 69), (84, 96, 82), (148, 120, 80), (194, 162, 106), (228, 200, 142)]
PALE_ROOT = [(74, 82, 70), (142, 134, 100), (208, 194, 146)]

# (x, y, how thick) from the ground up
BOLE = [(197, 240, 27), (196, 200, 25), (195, 164, 20.5), (197, 136, 18.5), (203, 112, 13), (204, 84, 11.5), (200, 50, 11), (201, 20, 10), (199, -14, 9.5)]
LEANING = [(203, 178, 15), (194, 146, 15.5), (177, 114, 12.5), (154, 90, 10.5), (138, 64, 9.5), (130, 34, 8.5), (126, -12, 7.5)]
TWIG = [(146, 78, 6), (128, 71, 4.6), (113, 58, 3.4), (100, 34, 2.4)]
# plank roots: (row it leaves the bole on, how far out it stands at the picture's foot, how it bows)
PLANKS = [(-1, 146, 40, 2.1), (1, 156, 48, 1.7)]


def round_wood(out, points, seed, cracks):
    """a trunk or limb: lit on its upper left, a little of the water's light on its far edge, long cracks running with it that
    fork and close, never a row of furrows"""
    rng = np.random.default_rng(seed)
    path = smooth(points, 80)
    steps = np.hypot(*np.diff(path[:, :2], axis=0).T)
    gone = np.concatenate([[0], np.cumsum(steps)])
    ys, xs = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    near, across, along = (np.full(xs.shape, value) for value in (9.0, 0.0, 0.0))
    for (x, y, thick), far_on in zip(path, gone):
        dx, dy = (xs - x) / thick, (ys - y) / thick
        far = np.hypot(dx, dy)
        closer = far < near
        near, along = np.where(closer, far, near), np.where(closer, far_on, along)
        across = np.where(closer, dx * 0.92 + dy * 0.38, across)

    on = near <= 1 + 0.04 * np.sin(along * 0.45 + seed)
    tone = 3.3 - 2.7 * across + 0.35 * np.sin(along * 0.09 + across * 3 + seed) - 0.9 * (np.abs(across) > 0.9) * (across > 0)
    tone = np.where(across > 0.84, 1.5, tone)
    for start in gone[-1] * rng.uniform(0, 1, cracks) ** 1.35:
        long, side = rng.uniform(9, 26), rng.uniform(-0.88, 0.78)
        thick = path[min(len(path) - 1, np.searchsorted(gone, start)), 2]
        line = side + 0.9 / thick * np.sin((along - start) * 0.35 + side * 9)
        inside = (along > start) & (along < start + long)
        tone = np.where(inside & (np.abs(across - line) < 0.55 / thick), tone - 1.7, tone)
        tone = np.where(inside & (np.abs(across - line - 1.1 / thick) < 0.55 / thick), tone + 0.9, tone)

    out[on] = inked(tone[on])


def inked(tone, tones=BARK):
    steps = np.clip(np.rint(tone), 0, len(tones) - 1).astype(int)

    return np.concatenate([np.array(tones, float)[steps], np.full((*steps.shape, 1), 255.0)], axis=-1)


def plank(out, side, top, reach, bow):
    """a thin wall of a root run out from the bole: its edge in the light, its flat side in tones that follow that edge, cracked
    along it, the right one in the bole's own cool shade"""
    rng = np.random.default_rng(top)
    flat, edge, inside, tones = ((3.2, 1.9), 5.6, 4.4, BARK) if side < 0 else ((2, 1), 4, 3, COOL)
    cracks = [(rng.uniform(0.1, 0.9), rng.integers(top + 8, HEIGHT - 8), rng.integers(9, 30)) for _ in range(16)]
    for y in range(top, HEIGHT):
        share = (y - top) / (HEIGHT - top)
        inner, outer = AXIS - 4 + side * 15, AXIS - 4 + side * (16 + reach * share ** bow)
        span = round(abs(outer - inner))
        split = [round(span * at) for at, first, long in cracks if first < y < first + long]
        # it turns from the light toward the bole, past a line that wanders
        turn = span * 0.45 + 2.5 * np.sin(y / 6 + side)
        for i in range(span + 1):
            tone = flat[0] if i > turn else flat[1]
            tone += -1.2 if i in split else 0.9 if i - 1 in split else 0
            tone = edge if span - i < 2 else inside if span - i < 3 else tone
            out[y, round(inner + side * i)] = inked(np.array(tone), tones)


def let_down(out, x, y, long, wander, seed):
    # a young fig's root down the bark, its own shade to its right, thinning to its tip
    for i in range(long):
        column = round(x + wander * np.sin(i / 11 + seed) + 0.8 * np.sin(i / 4.3 + seed))
        row = y + i
        if row >= HEIGHT or not out[row, column, 3]:
            return

        out[row, column + 1] = (*BARK[1], 255)
        out[row, column] = (*PALE_ROOT[2 if i < long * 0.75 else 1], 255)
        if i < long * 0.55:
            out[row, column + 1] = (*PALE_ROOT[1], 255)
            out[row, column + 2] = (*BARK[1], 255)


# (x, row it starts on, how long, how it wanders, seed)
FIG_ROOTS = [(186, 128, 64, 3.0, 1), (192, 124, 88, 2.2, 4), (198, 126, 46, 2.6, 2), (181, 126, 30, 1.8, 6)]
# (middle x and y, half width, half height, tone), the furthest first
FIG_LEAVES = [(187, 108, 15, 10, 1.6), (178, 104, 11, 8, 3.2), (192, 98, 12, 9, 3.6), (184, 114, 13, 7, 2.6)]


def tree():
    out = np.zeros((HEIGHT, WIDTH, 4))
    round_wood(out, TWIG, 5, 4)
    round_wood(out, LEANING, 3, 26)
    for box in PLANKS:
        plank(out, *box)

    round_wood(out, BOLE, 8, 95)
    for root in FIG_ROOTS:
        let_down(out, *root)

    rng = np.random.default_rng(12)
    for box in FIG_LEAVES:
        clump(out, box, NEAR, rng, BROAD)

    return image(settled(out))


# (columns from the line, foot row, how tall)
GRASS = [(-52, 216, 13), (-68, 210, 9), (52, 216, 11), (68, 214, 9)]


def main():
    picture = Image.new('RGBA', (WIDTH, HEIGHT))
    picture.alpha_composite(crown(290, 48, 35), (18, 0))
    for number, (dx, foot, tall) in enumerate(GRASS):
        grown = sedge(tall, 30 + number, 13, SHADED)
        picture.alpha_composite(grown, (AXIS + dx - grown.width // 2, foot - grown.height))

    picture.alpha_composite(tree())
    picture.alpha_composite(crown(84, 42, 36), (72, 0))

    return finished(picture, 'raft-trunk-entry')


if __name__ == '__main__':
    main()
    print('raft-trunk-entry')
