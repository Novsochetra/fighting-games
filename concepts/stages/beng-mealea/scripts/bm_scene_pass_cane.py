"""The canes of the raiders' hurdle and the cord it is tied with, drawn line by line in the zone's own light
(bm_scene_pass_iron.py).
"""
import numpy as np

from bm_kit_matter import ramp

NAVY = (20, 29, 42)
# the hurdle is well paler than whoever fights before it, hero or raider: grey-tan canes, the edge that looks at the
# lamp past it (24-beng-mealea-lamps.js) in its amber, and nothing dark but where two of them cross
CANE = ramp('#5c6260', '#868773', '#a7a487')
OLD = ramp('#5b5450', '#87765f', '#ab9673')
CORD = ramp('#5f574d', '#a2906f', '#cdb98c')
BY_LAMP = ramp('#a8733a', '#dda24b', '#f4c86a')
TIP = (222, 214, 178)
# the thin shade along a cane's foot side, against the wall
RIM = (48, 54, 62)


def rod(pixels, start, end, colours, thick=3, tip=0):
    """A straight round thing: its body, pale along its upper left, amber along its right the nearer it is to the
    lamp, a thin shade under it, and `tip` pale pixels at its far end, cut to a point. Where it crosses another
    there is a dark line between them."""
    (x0, y0), (x1, y1) = start, end
    tall, wide = pixels.shape[:2]
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    long = np.hypot(x1 - x0, y1 - y0)
    ahead = (x1 - x0) / long, (y1 - y0) / long
    along = (x - x0) * ahead[0] + (y - y0) * ahead[1]
    # its light side is the one that looks up and to the left
    side = (ahead[1], -ahead[0]) if ahead[1] - ahead[0] < 0 else (-ahead[1], ahead[0])
    off = (x - x0) * side[0] + (y - y0) * side[1]

    half = np.where(along > long - tip, thick / 2 * np.clip((long - along) / max(tip, 1), 0.2, 1), thick / 2)
    ring = (along > -1.2) & (along < long + 1.2) & (np.abs(off) < half + 1.05)
    body = (along > -0.4) & (along < long + 0.4) & (np.abs(off) <= half)
    tone = np.where(off > half * 0.34, 2, np.where(off > -half * 0.4, 1, 0))

    crossed = ring & (pixels[..., 3] > 0)
    under = ring & (off < 0) & ~crossed
    pixels[under, :3], pixels[under, 3] = RIM, 255
    pixels[crossed, :3] = NAVY
    pixels[body, :3], pixels[body, 3] = colours[tone[body]], 255

    # the lamp's side of it: the lower right edge, on the half of the hurdle that is turned to it
    lit = body & (off <= -half * 0.3) & (x > 18) if side[0] < 0 else body & (off >= half * 0.3) & (x > 18)
    pixels[lit, :3] = BY_LAMP[np.clip((x[lit] - 18) // 8, 0, 2).astype(int)]
    if tip:
        pixels[body & (along > long - tip * 0.62), :3] = TIP


def knots(pixels, start, end, every, colours):
    """The joints of a cane, a dark ring with a light one after it."""
    (x0, y0), (x1, y1) = start, end
    long = np.hypot(x1 - x0, y1 - y0)
    for at in np.arange(every * 0.6, long, every):
        x, y = round(x0 + (x1 - x0) * at / long), round(y0 + (y1 - y0) * at / long)
        spot = np.s_[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
        inside = (pixels[spot][..., :3] != NAVY).any(-1) & (pixels[spot][..., :3] != RIM).any(-1) & (pixels[spot][..., 3] > 0)
        pixels[spot][inside, :3] = colours[0]


def lashed(pixels, x, y, wide=5):
    """A turn of cord round two canes where they cross."""
    for row in range(3):
        for column in range(wide):
            tone = 2 if (row + column) % 3 == 0 else 1 if row < 2 else 0
            pixels[y + row, x + column] = (*CORD[tone], 255)

    pixels[y + 3, x:x + wide] = (*NAVY, 255)
