"""The rain that stands in the last gallery: a body of water, not lines on a wall. It is greener than the
stone and holds the hall upside down, the wall in it faint, the lit rooms and the evening clear."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_roofs_courses import COLD, EVENINGS

FLOOD = ramp('#113243', '#173e51', '#1b4d62', '#215c75', '#34788a', '#62a3ac', '#a8d6cf', '#effaec')


def flooded(rgb, ray, water, room):
    """`rgb` from the row `water` of the picture down: what is over it again, read from the line down and a
    third shorter, each row pushed aside by its ripple. `ray` is how much of the evening is on a place, 4 in
    the window it comes in by, `room` where one sees through the wall."""
    tall, wide = ray.shape
    for down in range(tall - water):
        source = max(water - 1 - int(down * 1.45), 0)
        aside = int(round(np.sin(down * 1.7 + 0.6) * (0.4 + down * 0.11)))
        step = np.abs(rgb[source][:, None].astype(int) - COLD[None]).sum(-1).argmin(-1)
        clear = np.roll(room[source], aside)
        seen = np.roll(step, aside)
        level = np.where(clear, seen - 0.6 + (seen > 4) * 0.4, 1.3 + (seen - 2) * 0.45) - (down > 8) * 0.5 - (down > 14) * 0.4
        row = FLOOD[np.clip(level.round(), 0, 6).astype(int)]
        lit = np.roll(ray[source], aside)
        gold = EVENINGS[np.clip(lit, 1, 3), np.clip(6 - down // 5 - (lit > 3), 3, 6)]
        rgb[water + down] = np.where((lit > 1)[:, None], gold * 0.8 + row * 0.2, row)

    rippled(rgb, water)


def rippled(rgb, water):
    """The line it meets the wall on, and a few short waves, closer together the farther off they are."""
    tall, wide = rgb.shape[:2]
    line = noise((wide, 24), (12, 24), 15)[0]
    rgb[water] = np.where((line > 0.42)[:, None], FLOOD[7], np.where((line > -0.2)[:, None], FLOOD[5], FLOOD[3]))
    random = np.random.default_rng(17)
    for down, count in ((2, 9), (4, 7), (7, 6), (11, 4), (16, 3)):
        if water + down >= tall:
            continue

        for _ in range(count):
            start, long = int(random.integers(0, wide - 20)), int(random.integers(5, 10 + down))
            spot = rgb[water + down, start:start + long]
            tone = np.abs(spot[:, None].astype(int) - FLOOD[None]).sum(-1).argmin(-1)
            gold = spot[:, 0] > spot[:, 2]
            rgb[water + down, start:start + long] = np.where(gold[:, None], spot, FLOOD[np.clip(tone + 1, 2, 6)])
