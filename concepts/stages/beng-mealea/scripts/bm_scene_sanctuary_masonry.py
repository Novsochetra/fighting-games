"""Cut stones that were laid level nine hundred years ago, from the side: faces worn in flat patches, upper edges that catch
the hour here and there, corners knocked off, an end turned away into the bluer stone. Each is drawn from its own
box, so none is there twice and none is a ruled rectangle."""
import numpy as np
from PIL import Image

from bm_art import outlined
from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_heap_light import patchy
from bm_kit_matter import paint
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_marks import BAR, PETAL

# a capital's or a base's mouldings, row by row from its upper edge down, over and over
MOULDED = (1.4, 0.2, -1.6, 0.9, -0.2, -1.4, 0.7, 0)
STONES = np.concatenate([STONE['heap'], BLUES])
BLUER = len(STONE['heap'])


def outline_of(wide, tall, random, under):
    """Which pixels of its box a stone still fills. `under`: how many rows its lower side has lost at most."""
    out = np.ones((tall, wide), bool)
    rows, columns = np.mgrid[:tall, :wide]
    for at_right, at_foot in ((0, 0), (1, 0), (0, 1), (1, 1)):
        reach, drop = random.integers(1, max(2, min(7, wide // 4))), random.integers(1, max(2, min(5, tall // 3)))
        if random.random() < 0.62:
            across, down = wide - 1 - columns if at_right else columns, tall - 1 - rows if at_foot else rows
            out &= across / reach + down / drop >= 1

    lost = np.clip(np.round(patchy((wide, 32), (6, 9), int(random.integers(999)))[0] * under + under * 0.4), 0, under)

    return out & (rows < tall - lost)


def faced(mask, base, random):
    """How light each pixel is, and where the face is turned away from the moon."""
    tall, wide = mask.shape
    seed = int(random.integers(9999))
    rows, columns = np.mgrid[:tall, :wide]
    grain = patchy((wide, tall), (5, 2.6), seed) + patchy((wide, tall), (2.2, 1.6), seed + 1) * 0.5
    tones = base + np.where(grain > 0.5, 0.8, 0) - np.where(grain < -0.62, 0.8, 0)
    away = columns >= wide * random.uniform(0.7, 0.86) + patchy((32, tall), (9, 3), seed + 2)[:tall, :1] * 2.4
    tones[away] -= 0.8
    # from the lit edges in: bright in lengths, and dull where it was knocked about
    runs = patchy((max(wide, tall) + 32, 32), (5, 9), seed + 3)[0]
    for (at, along), much in (((depth(mask, 0), columns), (1.9, 0.7)), ((depth(mask, 1), rows), (1.7, 0.5))):
        for i, more in enumerate(much):
            tones += np.where((at == i) & (rows < tall * 0.75), more * np.where(runs[along] > -0.45, 1, 0.3), 0)

    foot = depth(mask[::-1], 0)[::-1]
    tones -= np.select([foot == 1, foot == 2], [1.2, 0.6], 0)

    return tones, away


def depth(mask, axis):
    """How many of the stone's own pixels lie before each one, from its upper or its left side."""
    return np.where(mask, np.cumsum(mask, axis) - 1, 99)


def scarred(tones, mask, random):
    """A crack down from its upper side with a lit lip, and a worn hollow or two that are wider than they are deep."""
    tall, wide = mask.shape
    if wide > 12 and random.random() < 0.55:
        x, lean = float(random.integers(4, wide - 5)), random.choice((-0.6, -0.3, 0.4, 0.7))
        for y in range(int(random.integers(tall // 2, tall))):
            at = int(np.clip(round(x), 0, wide - 2))
            tones[y, at], tones[y, at + 1] = 0.3, tones[y, at + 1] + 0.7
            x += lean + random.choice((-0.6, 0, 0.6))

    for _ in range(wide * tall // 130):
        y, x = random.integers(2, max(3, tall - 3)), random.integers(2, max(3, wide - 5))
        tones[y, x:x + 3] -= 1.1
        tones[y + 1, x + 1:x + 3] += 0.7


def petalled(tones, away):
    """A row of lotus petals under a bar, worn away where the stone was broken."""
    wide = tones.shape[1]
    art = np.array([list((row * wide)[:wide]) for row in (*BAR, *PETAL)], float)[:len(tones) - 1]
    tones[1:1 + len(art)] = art - away[1:1 + len(art)] * 0.8


def one(box, seed, base, look):
    """(tones, whether of the bluer stone, mask) of one stone in its own box."""
    left, top, right, bottom = box
    random = np.random.default_rng(seed)
    wide, tall = right - left, bottom - top
    mask = outline_of(wide, tall, random, look.get('under', 0))
    tones, away = faced(mask, base + random.uniform(-0.3, 0.3), random)
    if look.get('moulded'):
        tones = np.where(away, base - 0.9, base) + np.array(MOULDED)[np.arange(tall) % len(MOULDED)][:, None]
    elif look.get('petals'):
        petalled(tones, away)
    else:
        scarred(tones, mask, random)

    joint = (depth(mask[::-1], 0)[::-1] == 0) | (depth(mask[:, ::-1], 1)[:, ::-1] == 0)
    tones = np.where(joint, 0, np.clip(tones, 1, 6))

    return tones, away | bool(look.get('odd')), mask


def laid(size, corner, boxes, seed, base=2.4, moss=0.2, looks=None):
    """The stones in `boxes` (left, top, right, bottom, how many rows its bed drops from end to end) of the screen, on a
    picture whose upper left corner is `corner` there, the hindmost first. `looks` by a stone's place: `odd`, `moulded`, `petals`, `under`, `base`."""
    names, solid = np.zeros(size[::-1], int), np.zeros(size[::-1], bool)
    for i, (left, top, right, bottom, lean) in enumerate(boxes):
        look = (looks or {}).get(i, {})
        tones, bluer, mask = one((left, top, right, bottom), seed * 31 + i, look.get('base', base), look)
        steps = np.clip(tones.round().astype(int), 0, BLUER - 1) + np.where(bluer & (tones > 0.5), BLUER, 0)
        for x in range(right - left):
            column, drop = left + x - corner[0], top - corner[1] + round(lean * x / (right - left))
            rows = np.flatnonzero(mask[:, x]) + drop
            inside = (rows >= 0) & (rows < size[1])
            if 0 <= column < size[0]:
                names[rows[inside], column], solid[rows[inside], column] = steps[mask[:, x], x][inside], True

    out = np.zeros((*names.shape, 4), np.uint8)
    out[solid, :3], out[solid, 3] = STONES[names[solid]], 255
    out[solid & (names == 0), :3] = OUTLINE['heap']

    return outlined(Image.fromarray(grown(out, names, moss, seed)), OUTLINE['heap'])


def grown(out, names, share, seed):
    """Moss that sits on an open upper edge in cushions and lets a tongue down here and there."""
    solid = out[..., 3] > 0
    size = names.shape[::-1]
    up = solid & (names % BLUER >= 3) & ((np.roll(names, 1, 0) == 0) | ~np.roll(solid, 1, 0))
    wet = patchy(size, (11, 30), seed + 1) + patchy(size, (3, 3), seed + 2) * 0.3
    long = 1 + np.clip(np.round(patchy(size, (2.6, 9), seed + 3) * 1.8 + 1), 0, 3)
    here = up & (wet > np.quantile(wet, 1 - share))
    for down in range(4):
        spots = np.roll(here & (long > down), down, 0) & solid & (names > 0)
        out[spots] = paint(np.full(names.shape, 4.0 - down), MOSS['heap'])[spots]

    return out
