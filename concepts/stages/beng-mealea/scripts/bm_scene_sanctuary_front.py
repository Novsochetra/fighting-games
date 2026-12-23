"""What grows nearer than the fight, in the court's two lower corners: a nest fern on either side, dark against the light,
with the last of the sky along the upper edge of every leaf and the stones seen between them."""
import numpy as np
from PIL import Image

from bm_art import without_specks
from bm_kit_matter import ramp
from bm_light import shifted
from bm_scene_field_roots import curve

# as many rows more than the screen's as a shake lifts it
TALL, SHAKE, WIDE, PAD = 216, 8, 416, 16
SIZE = (WIDE, TALL + SHAKE)
# what is under a leaf, its face, and the sky along the edge of a farther leaf and of a nearer one
UNDER, FACE, FAR_RIM, RIM, TIP = ramp('#0a222a', '#113540', '#2b6668', '#5c9c98', '#a4d3bb')
# (from, over, to, half its width where it is widest) on the screen's columns and rows, hindmost first
FRONDS = {
    'left': (
        ((2, 228), (0, 186), (-10, 176), 2.4), ((6, 228), (18, 180), (34, 188), 2.5), ((2, 228), (4, 182), (15, 171), 2.7),
        ((8, 230), (22, 199), (36, 204), 2.6), ((0, 230), (-4, 202), (-12, 200), 2.6),
    ),
    'right': (((380, 228), (380, 194), (390, 186), 2.4), ((377, 228), (370, 192), (356, 197), 2.5), ((374, 230), (366, 208), (350, 213), 2.3)),
}


def near(points):
    """How far each pixel is from the line's own width, and where along it (0 to 1) it is nearest."""
    line = curve([(x + PAD, y, half) for x, y, half in points])
    y, x = np.mgrid[:SIZE[1], :WIDE]
    far = np.hypot(x[..., None] - line[:, 0], y[..., None] - line[:, 1]) - line[:, 2]

    return far.min(-1), far.argmin(-1) / len(line)


def frond(pixels, spot, rim):
    """One leaf like a strap over what is there already: dark, and lit only where its edge looks at the sky."""
    (x, y), (over_x, over_y), (to_x, to_y), half = spot
    share = np.linspace(0, 1, 7)
    across = (1 - share) ** 2 * x + 2 * share * (1 - share) * over_x + share ** 2 * to_x
    down = (1 - share) ** 2 * y + 2 * share * (1 - share) * over_y + share ** 2 * to_y
    away, along = near(list(zip(across, down, half * np.interp(share, (0, 0.4, 0.75, 1), (0.7, 1, 0.6, 0)))))
    leaf = away <= 0
    pixels[(shifted(leaf, 1, 0) | shifted(leaf, 0, 1) | shifted(leaf, 0, -1)) & (pixels[..., 3] > 0)] = (*UNDER, 255)
    pixels[leaf] = (*FACE, 255)
    pixels[leaf & ~shifted(leaf, -1, 0)] = (*UNDER, 255)
    lit = leaf & ~shifted(leaf, 1, 0) & (along > 0.3)
    pixels[lit] = (*rim, 255)
    pixels[lit & (along > 0.66) & (along < 0.86)] = (*(TIP if rim is RIM else RIM), 255)


def front():
    pixels = np.zeros((*SIZE[::-1], 4), np.uint8)
    for clump in FRONDS.values():
        for i, spot in enumerate(clump):
            frond(pixels, spot, FAR_RIM if i < len(clump) // 2 else RIM)

    return without_specks(Image.fromarray(pixels), 5)
