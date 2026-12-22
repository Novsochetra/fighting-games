"""The air the Yeak's club cuts: the level sweep that passes in front of him and the slam that comes
down over his head, as pale gold streaks with a sharp head and a tail that tears into lines."""
import numpy as np

# from the streak's heart to its torn edge
AIR = [(255, 250, 226), (252, 226, 150), (222, 170, 92), (150, 106, 62)]


def streak(cell, middle, path, head, tail, thick, seed=3):
    """A crescent along an ellipse `path` (half width, half height), from `tail` to `head` degrees
    (0 ahead, 90 up, 270 toward the player), thickest a little behind its head."""
    height, width = cell[1], cell[0]
    ys, xs = np.mgrid[0:height, 0:width]
    across, down = (xs - middle[0]) / path[0], (middle[1] - ys) / path[1]
    angle = np.degrees(np.arctan2(down, across)) % 360
    way = np.sign(head - tail)
    share = ((angle - tail) * way % 360) / abs(head - tail)

    grown = np.where(share < 0.82, share / 0.82, np.sqrt(np.clip((1 - share) / 0.18, 0, 1)))
    half = np.maximum(thick * grown, 0)
    inside = share <= 1
    ring = np.hypot(across, down) + 1e-6
    steep = np.hypot(across / path[0], down / path[1]) / ring
    away = (ring - 1) / np.maximum(steep, 1e-6)
    depth = np.where(inside & (half > 0.3), 1 - np.abs(away) / np.maximum(half, 0.01), -1)
    row = np.clip(((away / max(thick, 1) + 1) * 14).astype(int), 0, 63)
    rng = np.random.default_rng(seed)
    lines = rng.uniform(0, 1, 64)
    torn = lines[row] > share * 1.9 - 0.05

    out = np.zeros((height, width, 4), np.uint8)
    drawn = (depth > 0) & ~torn
    level = np.digitize(depth, [0.22, 0.5, 0.74])
    level = np.where(share < 0.35, np.minimum(level, 1), level)
    out[drawn, :3] = np.array(AIR)[3 - level[drawn]]
    out[drawn, 3] = 255

    return out


def sweep(cell, middle):
    """Frame by frame round in front of him, from behind his back to straight ahead."""
    path = (104, 17)
    # half a turn seen level: 180 behind him, 270 nearest the player, 360 ahead
    turns = [(266, 182, 5), (322, 198, 7), (356, 236, 8), (359, 306, 5)]

    return [streak(cell, middle, path, head, tail, thick, 3 + i) for i, (head, tail, thick) in enumerate(turns)]


def slam(cell, middle):
    path = (92, 86)
    turns = [(66, 128, 7), (18, 112, 11), (-2, 74, 11), (-3, 34, 6)]

    return [streak(cell, middle, path, head, tail, thick, 9 + i) for i, (head, tail, thick) in enumerate(turns)]
