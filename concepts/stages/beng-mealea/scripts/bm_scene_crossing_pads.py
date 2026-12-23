"""Lotus on open water, in islands with clear water round them: round leaves lying flat, the further the
smaller and the closer, each lit along its far rim and notched, its own shade under it, flowers over them."""
import numpy as np

from bm_inks import LEAF, LOTUS
from bm_scene_crossing_parts import WATERS, picture

AIR = np.array((207, 224, 189), float)


def dab(pixels, row, start, end, colour):
    if 0 <= row < pixels.shape[0]:
        pixels[row, max(0, start):max(0, end)] = (*np.round(colour).astype(np.uint8), 255)


def leaf_inks(haze, tone):
    """Its rim, its face, its own shade and its shade on the water, `tone` steps lighter or darker."""
    green = LEAF['moat']
    inks = [green[min(6, 5 + tone)], green[3 + tone], green[2 + tone], WATERS[1]]

    return [ink + (AIR - ink) * haze * share for ink, share in zip(inks, (1, 1, 1, 0.5))]


def leaf(pixels, place, inks, notch):
    """One round leaf from its edge on: two rows of it far off, four close by."""
    x, row, wide = place
    rim, face, shade, dark = inks
    left = x - wide // 2
    if wide < 7:
        dab(pixels, row + 1, left + 1, left + wide, dark)
        dab(pixels, row, left, left + wide, face)
        dab(pixels, row, left, left + max(1, wide // 2), rim)

        return

    thick = 3 if wide >= 12 else 2
    dab(pixels, row + thick - 1, left + 3, left + wide, dark)
    for line in range(thick):
        inset = 0 if line == thick // 2 else 2 if thick == 3 else 1
        dab(pixels, row - 1 + line, left + inset, left + wide - inset, (rim, face, shade)[line] if thick == 3 else (rim, face)[line])

    dab(pixels, row - 1, left + round(wide * 0.7), left + wide - 1 - thick // 3, face)
    cut = left + round(wide * notch)
    dab(pixels, row + thick - 2, cut, cut + 1 + (thick == 3), dark)


def flower(pixels, place, near):
    x, row = place
    tall = 2 if near < 0.4 else 3
    for up in range(tall):
        half = 0 if up == tall - 1 else 1 + (near > 0.6 and up == 0)
        dab(pixels, row - up, x - half, x + half + 1, LOTUS[5 if up else 4])

    dab(pixels, row - tall // 2, x + 1, x + 2, LOTUS[3])


def island(canvas, box, seed, sizes=(4, 9), haze=(0.3, 0.0), flowers=3):
    """An island of leaves inside `box`, broadest in the middle and ragged at both its ends; `sizes` and
    `haze` are of its far row and of its near one."""
    left, top, right, foot = box
    random = np.random.default_rng(seed)
    pixels = np.asarray(canvas).copy()
    row, blooms = top, []
    while row <= foot:
        near = (row - top) / max(1, foot - top)
        wide = sizes[0] + (sizes[1] - sizes[0]) * near
        # a boat's shape seen from its side, the foot of it the fuller
        reach = (right - left) / 2 * np.sqrt(max(0.05, 1 - ((near - 0.6) / 0.72) ** 2))
        x = (left + right) / 2 - reach * random.uniform(0.75, 1.0)
        while x < (left + right) / 2 + reach * random.uniform(0.75, 1.0):
            own = max(3, round(wide * random.uniform(0.72, 1.2)))
            if random.uniform() < 0.86:
                tone = int(random.choice((-1, 0, 0, 0, 1)))
                leaf(pixels, (round(x), row, own), leaf_inks(np.interp(near, (0, 1), haze), tone), random.uniform(0.25, 0.65))
                blooms.append((round(x), row - 1, near))

            x += own * random.uniform(0.78, 1.12) + (random.uniform() < 0.1) * wide

        row += 2 if wide < 7 else 3

    for pick in random.choice(len(blooms), min(flowers, len(blooms)), replace=False):
        x, row, near = blooms[pick]
        flower(pixels, (x, row), near)

    canvas.paste(picture(pixels[..., :3].astype(float), pixels[..., 3] > 0))

    return canvas
