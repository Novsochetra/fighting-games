"""What rain, grass and time have done to the moat's round tower at the sizes it is seen from farther off: its broken last
ring, bricks gone, streaks, moss along its shoulders. Used by sp_zone_raft_round_tower.py.
"""
import numpy as np

from sp_zone_raft_round_parts import MOSS, SHADE, STONE, fired, round_tone, side_of


def crown(out):
    """what is left of its last ring, a broken dome of brick with its courses showing"""
    top, half = out.plan.crown
    for y in range(top):
        up = top - y
        wide = round(half * (1 - (up / (top + 2.2)) ** 2.4) ** 0.5)
        for dx in range(-wide, wide + 1):
            if y == 0 and (dx < -1 or fired(dx, 3) > 0.5):
                continue

            tone = round_tone(dx, wide) + fired((dx + 30) // 3, y // 2) + (up % 3 == 0) * 1.6 - (y < 2) * 0.8
            out.put(dx, y, side_of(dx, wide), tone)

        out.put(-wide, y, STONE, 0.4)


def weathered(out):
    """thin and upright all of it, as a broad stain on the sunlit side reads as a figure"""
    plan, rng = out.plan, np.random.default_rng(6)
    for left, row, wide in plan.gone:
        for dx in range(left, left + wide):
            out.shade(dx, row, 3)
            out.shade(dx, row + 1, -1.4)

    for dx, top, long in plan.streaks:
        for i in range(long):
            out.shade(dx, top + i, 1.7 * (1 - i / long) + 0.3)

    for left, top, wide, hang in plan.moss:
        for i in range(wide):
            deep = max(1, round(hang * np.sin((i + 0.7) / wide * np.pi) + rng.uniform(-0.8, 0.9)))
            for j in range(-1, deep):
                shaded = side_of(left + i, 26) == SHADE
                out.put(left + i, top + j, MOSS, 0.8 + (j > 0) * 1.2 + (i % 3 == 1) + shaded * 1.4)


def seeded(out):
    # dry grass and a seedling have the crown's sunlit side, blades leaning out over it
    top, half = out.plan.crown
    rng = np.random.default_rng(4)
    for i, dx in enumerate(range(-half - 1, round(half * 0.1))):
        tall = 1 + round(rng.uniform(0.3, 1.0) * top * 0.75)
        foot = top - 1 if dx > -half else top
        for up in range(tall):
            lean = -(up > tall * 0.6) if dx < -half * 0.4 else up > tall * 0.7
            out.put(dx + int(lean), foot - up, MOSS, (0.2 if up == tall - 1 else 1.4 + (i % 2) * 1.4) + (up == 0) * 1.4)
