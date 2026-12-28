"""What hangs under a kit's undersides: teeth of its own stones, long and short, that thin out to a
point, a darker row of them behind, and moss, roots and creepers over them. A strip goes round
sideways and is clear below; its first five rows lie over the underside's own foot."""
import numpy as np

from bc_kit_light import depths, lit, slopes
from bc_kit_tones import around, noise

ROOT = 5
# no stone smaller than a fist hangs alone from this row down
PEBBLES = 14


def reach_of(width, spec, seed):
    """How far down the matter reaches in each column: great teeth, middling ones and stubs."""
    random = np.random.default_rng(seed)
    reach = spec['least'] + noise((width, 8), (9, 8), seed + 1)[0] * 2
    for apart, long, half in spec['teeth']:
        count = round(width / apart)
        for i in range(count):
            x = (i + random.uniform(0.08, 0.92)) * width / count
            tall, wide = random.uniform(*long), random.uniform(*half)
            lean = random.uniform(-0.35, 0.35)
            far = (np.arange(width) - x + width / 2) % width - width / 2
            side = np.where(far > 0, far / (1 + lean), -far / (1 - lean)) / wide
            reach = np.maximum(reach, tall * (1 - np.clip(side, 0, 1) ** spec.get('blunt', 1.5)) * (side < 1))

    return reach


def held(keep):
    """Only what holds on to the strip's first rows: a stone with nothing over it would float."""
    out = np.zeros_like(keep)
    out[:ROOT] = keep[:ROOT]
    while True:
        near = out | np.roll(out, 1, 1) | np.roll(out, -1, 1)
        near[1:] |= out[:-1]
        near[:-1] |= out[1:]
        near &= keep
        if (near == out).all():
            return out
        out = near


def borne(labels, stay, share=0.45):
    """Without the stones that hang by a corner, and the pebbles at the tips."""
    stay = stay.copy()
    for number in sorted(np.flatnonzero(stay), key=lambda one: np.argmax((labels == one).any(1))):
        mine = labels == number
        columns = np.flatnonzero(mine.any(0))
        tops = np.argmax(mine[:, columns], 0)
        over = [top < ROOT or stay[labels[max(0, top - 4):top, column]].any() for top, column in zip(tops, columns)]
        loose = tops.min() > PEBBLES and mine.sum() < 60
        stay[number] = np.mean(over) >= share and not loose

    return stay


def stones_near(stones, hand, far=3):
    return np.any([np.roll(stones, hand * step, 1) for step in range(1, far + 1)], 0)


def teeth(field, spec, height, seed):
    """Whole stones: one stays when most of it is in a tooth, and the joint between two that stay."""
    labels = field[:height]
    width = labels.shape[1]
    reach = reach_of(width, spec, seed)
    rows = np.arange(height)[:, None]
    count = field.max() + 1
    inside = np.bincount(labels.ravel(), (rows < reach[None]).ravel(), count) / np.maximum(1, np.bincount(labels.ravel(), minlength=count))
    # a stone the strip's own foot would cut goes
    whole = np.bincount(field[height - 1:height + 1].ravel(), minlength=count) == 0
    stay = (inside > spec.get('share', 0.5)) & whole
    stay[0] = False
    stay = borne(labels, stay)
    stones = stay[labels]
    joint = (labels == 0) & (around(stones).sum(0) >= 4)
    # a narrow gap between two that hang side by side is a joint too, or they read as loose teeth
    joint |= (labels == 0) & stones_near(stones, 1) & stones_near(stones, -1)
    head = np.where(rows < spec.get('brow', 4), rows < 2 + (reach[None] % 3), False)

    keep = held(stones | joint | head)

    return np.where(keep, labels, 0), keep, reach


def shaded(labels, keep, reach, light, spec, seed):
    """The teeth go into shade as they fall; a dark line on their right and under them."""
    tones = lit(labels, light, seed)
    down = np.arange(len(tones))[:, None] / np.maximum(reach, 14)[None]
    tones = tones - np.clip(down, 0, 1.2) * spec['fall'] - spec.get('shade', 0.3)
    clear_right, clear_left = ~np.roll(keep, -1, 1), ~np.roll(keep, 1, 1)
    clear_below = ~np.vstack([keep[1:], np.zeros((1, keep.shape[1]), bool)])
    tones = np.where(clear_left, tones + 0.8, tones)
    tones = np.where(clear_right | clear_below, np.minimum(tones, 0.2), tones)

    return np.where(keep, np.maximum(tones, 0), np.nan)


def foot_of(solid):
    """The last painted row of every column, -1 where there is none."""
    return np.where(solid.any(0), solid.shape[0] - 1 - np.argmax(solid[::-1], 0), -1)


def beards(solid, spec, seed):
    """Moss that hangs over the teeth in soft pads, longest where a tooth is, dark at its tips."""
    height, width = solid.shape
    foot = foot_of(solid)
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for x, wide, long in [(random.uniform(0, width), random.uniform(*spec['half']), random.uniform(*spec['long'])) for _ in range(spec['count'])]:
        start = random.uniform(*spec['from'])
        for column in range(int(x - wide), int(x + wide) + 1):
            side = (column - x) / wide
            top, tall = start + abs(side) * 3, long * (1 - abs(side) ** 1.7) + random.uniform(-1.4, 1.4)
            for y in range(max(0, round(top)), min(height, round(top + tall))):
                if y <= foot[column % width] + spec.get('over', 2):
                    share = (y - top) / max(1, tall)
                    out[y, column % width] = spec['tone'] - share * spec['fall'] - side * 0.8 + random.choice((0, 0, 0.8, -0.6))

    return out


def far_teeth(field, spec, height, seed):
    """The row behind, deep in the shade, its stones just told apart: joint, body, lit edge."""
    labels, keep, _ = teeth(np.roll(field, field.shape[1] // 3, 1), spec, height, seed)
    depth = depths(labels, 3)
    slope = slopes(depth, 3)
    tones = np.select([depth == 0, (depth == 1) & (slope > 0.1), depth == 1], [0, 3, 1], 2.0)
    fade = np.arange(height)[:, None] / height

    return np.where(keep, np.maximum(tones - (fade > 0.55) * (tones > 1), 0), np.nan)


def backed(solid):
    """The small gaps a tooth closes round, which would show as specks of sky."""
    open_air = np.zeros_like(solid)
    open_air[-1] = ~solid[-1]
    while True:
        near = open_air | around(open_air, 0).any(0)
        near[0] = open_air[0]
        near &= ~solid
        if (near == open_air).all():
            return ~solid & ~open_air
        open_air = near
