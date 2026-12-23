"""The plane right behind the road (`moat-grove`, drift 0.6, 1220 wide): beds of lotus and reeds in the water under
the causeway and in its breaches; and the great tree on the bank, its crown in the wind (`moat-grove-flow`)."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, shrunk, snapped, toward, without_purple
from bm_inks import inks
from bm_scene_causeway_isles import afloat
from bm_scene_causeway_lotus import pad, part

WIDE, TALL = 1220, 216
AIR = (164, 204, 194)
WOOD = inks('leaf', 'moss', 'bark', zone='moat')
BANK = 186


# from the row its trunk is bare of leaves, the dark line down the side the sun does not reach
BARE, SHADED = 78, np.array([46, 84, 80])


def tree(width=126):
    """The pale tree of the `moat-mid` painting, alone, turned round so the morning is on its left."""
    parts = [picture for _, picture in pieces(snapped('moat-mid').crop((80, 10, 232, 204)), share=0.002)]
    alone = without_purple(max(parts, key=lambda one: one.height * one.width))
    small = shrunk(onto(alone, palette_of([alone], 26)), width=width).transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    return edged(toward(onto(small, WOOD), AIR, 0.1))


def edged(picture):
    """Its trunk's far side drawn from the boughs to the roots, or its cream would run out into the water."""
    pixels = np.asarray(picture).copy()
    for y in range(BARE, picture.height - 3):
        solid = np.flatnonzero(pixels[y, :, 3])
        # one unbroken run of the row is the trunk
        if solid.size and solid[-1] - solid[0] + 1 == solid.size:
            pixels[y, solid[-1], :3] = SHADED
            pixels[y, solid[-1] - 1, :3] = (pixels[y, solid[-1] - 1, :3] * 0.55 + SHADED * 0.45).astype(np.uint8)
            pixels[y, solid[0], :3] = (pixels[y, solid[0], :3] * 0.6 + SHADED * 0.4).astype(np.uint8)

    return Image.fromarray(pixels)


# [left, row of the water, (part, how far along), ...]
BEDS = (
    (330, 191, ('tall', 0), ('leaf', 16), ('cup', 30)),
    (452, 190, ('wide', 0), ('seed', 20)),
    (560, 192, ('curled', 0), ('tall', 18), ('seed', 38)),
    (700, 190, ('leaf', 0), ('low', 18)),
    # low and short, so at the ferry it lies behind the bamboo and the water by the thorns is clear
    (806, 191, ('cup', 0), ('seed', 19)),
    (960, 190, ('wide', 0), ('seed', 24)),
    (1080, 191, ('curled', 0), ('leaf', 16)),
)
PADS = ((300, 189, 15), (372, 193, 18), (392, 190, 11), (430, 192, 13), (500, 193, 17), (520, 190, 10),
        (622, 193, 16), (642, 191, 12), (748, 193, 18), (768, 191, 10), (884, 193, 15), (904, 190, 11), (1004, 193, 17), (1140, 193, 14))


def grove():
    out = Image.new('RGBA', (WIDE, TALL))
    for left, line, width in PADS:
        out.alpha_composite(toward(pad(width), AIR, 0.2), (left, line))

    for left, line, *parts in BEDS:
        for name, along in parts:
            out = afloat(out, toward(part(name, 0.66), AIR, 0.2), left + along, line)

    return onto(out, palette_of([out], 40))


FRAMES, MARGIN = 4, 3
# the row of the tree's picture its trunk no longer moves from
STEM = 96


def tree_flow():
    """The tree's frames side by side; it is laid `MARGIN` left of where it stands, its foot on `BANK`."""
    still = np.asarray(tree())
    tall, wide = still.shape[:2]
    frames = []
    for frame in range(FRAMES):
        out = np.zeros((tall, wide + MARGIN * 2, 4), np.uint8)
        for y in range(tall):
            # the wind goes down through the crown, so its top is ahead of its lower boughs
            swing = np.sin(2 * np.pi * (frame / FRAMES - y / 88)) * 2.1 * max(0, 1 - y / STEM) ** 0.8
            by = MARGIN + round(swing)
            out[y, by:by + wide] = still[y]

        frames.append(out)

    return Image.fromarray(np.hstack(frames))
