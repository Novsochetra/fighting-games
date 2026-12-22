"""The three small shrines beside the far tower of the Dry Forest and their trees, no two alike, paler still than the
tower they stand by. Called by sp_layers_west_forest.py.
"""
import numpy as np
from scipy import ndimage

import sp_zone_raft_tower as near
from sp_layers_west_kit import hazed, image, rgba
from sp_zone_forest_ink import canvas

FRONT, LEFT, RIGHT, STONE, MOSS, VOID = near.FRONT, near.LEFT, near.RIGHT, near.STONE, near.MOSS, near.VOID
# the sky low over the water, and how much of it lies between
SKY, AIR = (222, 222, 208), 0.3
# its shade as the air leaves it, a grey blue and no teal, and the edge its sunlit side has against the pale sky
SHADED, EDGE = np.array((92, 104, 108)), (156, 118, 78)


def shrine(tiers, seed):
    """a small square one of the group: its sunlit side, its front, its shade, a blind door, leaves on its crown"""
    out, rng = near.Drawing((83, tiers[-1][0] + tiers[-1][2])), np.random.default_rng(seed)
    for top, half, tall in tiers:
        for y in range(top, top + tall):
            for dx in range(-half, half + 1):
                ramp = LEFT if dx < -half * 0.2 else FRONT if dx < half * 0.55 else RIGHT
                fired = np.sin((dx // 3 + y) * 12.9 + seed) * 0.6
                out.put(dx, y, ramp, 0.2 if y == top else 2.6 if y == top + 1 else 1.3 + fired)

        gone = int(rng.integers(1, 3))
        out.ramp[top, near.MIDDLE + half + 1 - gone:near.MIDDLE + half + 1] = -1

    foot = out.ramp.shape[0]
    for y in range(foot - 9, foot):
        for dx in range(0, 4):
            out.put(dx, y, VOID if y > foot - 9 else STONE, 1)

    for i in range(5):
        out.put(-3 + i, i % 2, MOSS, 0.6 + i * 0.4)
        out.put(-tiers[2][1] + i, tiers[2][0] + (i in (1, 2)), MOSS, 1 + i * 0.3)

    return drawn_out(out.picture(), tiers)


def drawn_out(picture, tiers):
    values = rgba(picture)
    for top, half, tall in tiers:
        turned = round(near.MIDDLE + half * 0.55)
        side = values[top:top + tall, turned:near.MIDDLE + half + 1, :3]
        side += (SHADED + (side.mean(axis=-1, keepdims=True) - 90) * 0.35 - side) * 0.85
        lit = values[top:top + tall, near.MIDDLE - half:round(near.MIDDLE - half * 0.2), :3]
        lit += (np.array((244, 222, 170)) - lit) * 0.6
        values[top + 1:top + tall, near.MIDDLE - half, :3] = EDGE

    return image(values)


def walls(mask):
    """without the pixels that stand by themselves in the painting's sky"""
    parts, _ = ndimage.label(mask, np.ones((3, 3)))

    return mask & (np.bincount(parts.ravel())[parts] > 5)


def in_the_air(trees, rows=24):
    """the far towers that look over the painted trees, in the first `rows`: their shade was a strong teal on a sunlit side
    that melted into the sky, so from across the water each was a lone dark curve"""
    values = rgba(trees)
    part = values[:rows]
    red, green, blue = (part[..., i].copy() for i in range(3))
    shaded, sunlit = walls(green - red > 12), walls((red > 232) & (red - blue > 34))

    grey = part[..., :3].mean(axis=-1, keepdims=True)
    part[..., :3] = np.where(shaded[..., None], np.array((150, 158, 158)) + (grey - 140) * 0.45, part[..., :3])
    # an edge is where more of the wall follows
    part[sunlit & np.roll(sunlit, -1, axis=1) & ~np.roll(sunlit, 1, axis=1), :3] = (188, 160, 122)

    return image(values)


LEAVES = [(196, 186, 118), (166, 166, 104), (134, 144, 100), (104, 126, 108)]


def bunch(array, middle, row, half):
    """one round of leaves: gold on its upper left, teal at its lower right, its rim uneven"""
    for dy in range(-half, half + 1):
        for dx in range(-round(half * 1.5), round(half * 1.5) + 1):
            rough = 0.16 * np.sin(dx * 2.4 + middle) + 0.16 * np.sin(dy * 3.1 + row)
            if (dx / (half * 1.5)) ** 2 + (dy / half) ** 2 > 0.95 + rough:
                continue

            sun = (dx / 1.5 + dy * 1.3) / half + rough * 1.6
            tone = 0 if sun < -0.75 else 1 if sun < 0 else 2 if sun < 0.85 else 3
            if 0 <= row + dy < array.shape[0] and 0 <= middle + dx < array.shape[1]:
                array[row + dy, middle + dx] = (*LEAVES[tone], 255)


def tree(array, x, top, foot, wide):
    """a thin trunk that forks under a flat crown of four bunches"""
    for y in range(top + 5, foot):
        array[y, x + (y < top + 12)] = (*((140, 116, 98) if y % 5 else (112, 100, 92)), 255)

    for i in range(5):
        array[top + 9 - i, max(0, x - i)] = (124, 106, 94, 255)

    for dx, dy, size in ((-0.55, 5, 0.4), (0.6, 4, 0.44), (-0.15, 2, 0.5), (0.25, 6, 0.32)):
        bunch(array, x + round(dx * wide), top + dy, max(2, round(size * wide * 0.8)))


def group(width, rows, trees, shrines):
    """trees behind, shrines before them, all on one foot row"""
    array = canvas(width, rows)
    for x, top, wide in trees:
        tree(array, x, top, rows, wide)

    out = image(hazed_part(array))
    for x, tiers, seed in shrines:
        one = hazed(shrine(tiers, seed), SKY, AIR + 0.1)
        out.alpha_composite(one.crop((x_from := near.MIDDLE - 14, 0, x_from + 29, one.height)), (x - 14, rows - one.height))

    return out


def hazed_part(array):
    return rgba(hazed(image(array.astype(float)), SKY, 0.16))


def west_group():
    return group(62, 44, [(9, 14, 9), (33, 10, 10), (54, 20, 7)],
                 [(20, [(0, 3, 3), (3, 5, 5), (8, 7, 6), (14, 9, 7), (21, 10, 13)], 1), (45, [(0, 3, 3), (3, 5, 4), (7, 6, 5), (12, 7, 12)], 2)])


def east_group():
    return group(64, 38, [(50, 6, 11), (12, 15, 8)], [(33, [(0, 2, 2), (2, 4, 4), (6, 6, 5), (11, 8, 13)], 3)])
