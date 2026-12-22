"""What the storm carries through the Laterite Cut: leaves torn off the fig, sparks of the camp's fire that
go up on either side of the pot, never over it, and the raiders' krama tied to the end of their planks."""
import numpy as np

from pd_hill_kit import picture_of

LEAF = [(88, 98, 46), (133, 142, 72), (166, 172, 94), (206, 190, 104)]
SHAPES = [((0, 0), (1, 0)), ((0, 0), (1, 1)), ((0, 0), (0, 1)), ((1, 0), (0, 1)), ((0, 0),)]
SPARK = [(255, 240, 184), (255, 208, 96), (246, 146, 36), (210, 78, 24), (150, 40, 18)]

TORN = 10
# each leaf leaves the crown on a frame of its own: `(frame, row, columns a frame, rows a frame, tone)`
LEAVES = [(0, 14, 11, 1.4, 1), (0, 27, 9, 2.6, 2), (1, 20, 12, 0.6, 3), (2, 9, 10, 2.2, 1), (2, 33, 11, 1.1, 2), (3, 24, 9, 3.0, 0), (4, 16, 12, 1.8, 2)]


def torn_leaves(frame):
    """`cut-torn-*`: once across the picture, turning over as they go, each dipping and lifting."""
    pixels = np.zeros((66, 104, 4))
    for i, (start, row, across, down, tone) in enumerate(LEAVES):
        age = frame - start
        x, y = round(3 + across * age), round(row + down * age + 2.4 * np.sin(age * 1.1 + i * 2))
        if age < 0 or x > 101 or not 0 <= y < 64:
            continue
        for step, (right, below) in enumerate(SHAPES[(age + i) % len(SHAPES)]):
            pixels[y + below, x + right] = (*LEAF[max(tone - step, 0)], 255)

    return picture_of(pixels)


SPARKS = 8
FIRE_WIDE, FIRE_TALL = 48, 52
# `(column it leaves the fire at, how far the wind takes it, how high it gets, the beat it starts on)`
RISING = [(9, 5, 44, 0), (12, 4, 36, 3), (8, 6, 40, 6), (37, 8, 42, 1), (34, 7, 48, 4), (39, 6, 34, 5), (36, 9, 38, 7)]


def sparks(frame):
    """`cut-sparks-*`: each climbs for eight beats, white hot at first, going out where it ends."""
    pixels = np.zeros((FIRE_TALL, FIRE_WIDE, 4))
    for i, (start, across, high, beat) in enumerate(RISING):
        age = (frame + beat) % SPARKS / SPARKS
        x = round(start + across * age ** 1.6 + np.sin(age * 7 + i) * 1.2)
        y = FIRE_TALL - 3 - round(high * age)
        tone = SPARK[int(age * len(SPARK))]
        pixels[y, min(x, FIRE_WIDE - 1)] = (*tone, 255)
        if age < 0.3:
            pixels[y + 1, min(x, FIRE_WIDE - 1)] = (*SPARK[2], 255)

    return picture_of(pixels)


KRAMA = [(96, 28, 30), (146, 44, 40), (182, 62, 50), (214, 188, 150), (240, 224, 190)]
CLOTH_LONG, CLOTH_WIDE = 21, 7


def krama(frame):
    """`cut-krama-*`: a checked scarf knotted round the planks' end, its two tails out on the wind."""
    pixels = np.zeros((22, 30, 4))
    for tail, (long, wide, drop, lag) in enumerate(((CLOTH_LONG - 6, 5, 0.62, 1.3), (CLOTH_LONG, CLOTH_WIDE, 0.3, 0.0))):
        for step in range(long):
            share = step / long
            wave = np.sin(step * 0.5 - frame * np.pi / 2 - lag)
            top = 5 + drop * step * (1 - share * 0.35) + wave * 2.2 * share ** 0.8
            for down in range(round(wide * min(1, 0.45 + step * 0.16))):
                red = (step // 3 + down // 2) % 2
                tone = (1 if down // 2 % 2 else 2) if red else 4 if step // 3 % 2 else 3
                shade = tone - 1 if np.cos(step * 0.5 - frame * np.pi / 2 - lag) > 0.45 and tone not in (3,) else tone
                if step == long - 1 and down % 2:
                    continue
                pixels[min(round(top) + down, 21), 6 + step] = (*KRAMA[max(shade - (tail == 0 and shade < 3), 0)], 255)
    for row, columns in enumerate(((3, 7), (3, 7), (3, 7), (3, 7), (3, 8), (4, 8), (4, 7))):
        for x in range(*columns):
            pixels[row, x] = (*KRAMA[2 if x == columns[0] else 1 if row != 2 else 4], 255)

    return picture_of(pixels)


def blown_things():
    out = {f'cut-torn-{frame}': torn_leaves(frame) for frame in range(TORN)}
    out.update({f'cut-sparks-{frame}': sparks(frame) for frame in range(SPARKS)})
    out.update({f'cut-krama-{frame}': krama(frame) for frame in range(4)})

    return out
