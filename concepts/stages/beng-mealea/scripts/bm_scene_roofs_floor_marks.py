"""What time has left on the floor of the cold gallery: one length of its carved band with teeth gone, moss
where the water runs, the fig's roots over the broken edges, and the evening on the stones the first bay
lets it reach."""
import numpy as np
from PIL import Image

from bm_scene_roofs_basin import basin
from bm_scene_roofs_masonry import MOSSY, STONE, SUNNY
from bm_scene_roofs_roots import COLD_ROOT, root

# where the evening's blades come down on the heap in the first bay (bm_scene_roofs_gallery.py), `down` over the
# rows of its stones: [left, right, its walk line, how many rows of it are in the light]
LEAN = 0.55
IN_THE_SUN = ((207, 219, 168, 5), (220, 229, 152, 9), (236, 241, 152, 6))
# the plinth's carved band: from where to where, its first row, and the petals that are gone or have slipped
BAND = (612, 662, 197)
GONE, SLIPPED = (3,), (5,)
# moss on the lips: [middle, how wide, how far it hangs]
MOSS = ((276, 13, 7), (333, 9, 9), (357, 7, 3), (437, 12, 8), (508, 9, 12), (606, 15, 4), (669, 8, 7), (694, 11, 6), (812, 7, 4), (752, 9, 2))
# the fig's roots over the edges it has found: [how thick at its head, its way]
ROOTS = (
    (4.5, [(430, 185), (434, 194), (431, 203), (437, 216)]), (2.4, [(428, 187), (419, 196), (411, 199), (404, 206)]), (2, [(433, 190), (441, 199), (440, 212)]),
    (3.6, [(363, 181), (358, 194), (361, 204), (351, 216)]), (2, [(361, 190), (368, 199), (373, 208)]),
    (2.6, [(299, 182), (302, 190), (297, 201), (303, 212)]), (1.6, [(302, 188), (309, 196), (308, 203)]),
)


def marked(out, which):
    if which == 'gallery':
        band(out)
        basin(out)

    evening(out)
    for spot in MOSS:
        mossed(out, *spot)

    pixels = np.asarray(out.picture()).copy()
    rooted(pixels, out)

    return Image.fromarray(pixels)


def evening(out):
    """Each blade's foot, whole along the lip it lies on and on down the stone's face to a slant end."""
    tall, wide = out.tone.shape
    y, x = np.mgrid[0:tall, 0:wide]
    x, y = x + out.left, y + out.top
    for left, right, row, deep in IN_THE_SUN:
        down, across = y - row, x - left - (y - row) * LEAN
        lit = (across >= 0) & (across < right - left) & (down >= 0) & (down < deep - across * 0.3) & ~np.isnan(out.tone)
        out.ink[lit] = SUNNY
        out.tone[lit] = np.where(down < 2, 6.4, np.clip(out.tone + 1.4, 1, 5.4))[lit]


def band(out):
    """Lotus petals along the foot of the plinth, point down between two fillets, each lit along its left."""
    left, right, row = BAND
    out.put((left - 3, row - 3, right + 3, row + 14), np.full((17, right - left + 6), 1.0), STONE)
    out.put((left - 3, row - 3, right + 3, row - 1), np.repeat([[4.4], [3.2]], right - left + 6, 1), STONE)
    out.put((left - 3, row + 12, right - 12, row + 14), np.repeat([[4.0], [2.6]], right - left - 9, 1), STONE)
    for number, start in enumerate(range(left, right - 7, 8)):
        if number not in GONE:
            fallen = 2 if number in SLIPPED else 0
            petal(out, start + fallen, row + fallen)


def petal(out, left, row):
    tone = np.full((11, 8), np.nan)
    for x, (tall, light) in enumerate(((6, 3.0), (8, 4.6), (10, 4.4), (11, 3.6), (10, 3.2), (8, 2.6), (6, 1.8), (4, 0.4))):
        tone[:tall, x] = light
        tone[tall - 1, x] = 0.4

    tone[2:6, 3] = 2
    out.put((left, row, left + 8, row + 11), tone, STONE)


def mossed(out, middle, wide, longest):
    """A cushion on the lip, and what hangs from it in threads of their own length."""
    random = np.random.default_rng(middle)
    for x in range(middle - wide // 2, middle + wide // 2 + 1):
        column = x - out.left
        if not 0 <= column < out.tone.shape[1]:
            continue

        rows = np.flatnonzero(~np.isnan(out.tone[:, column]))
        if not len(rows):
            continue

        near = 1 - abs(x - middle) / (wide / 2 + 1)
        long = 1 + int(near * longest * random.uniform(0.2, 1))
        for down in range(-1, long):
            row = rows[0] + down
            if 0 <= row < out.tone.shape[0]:
                out.tone[row, column] = max(1, 5.4 - down * 0.7 + random.uniform(-0.8, 0.4))
                out.ink[row, column] = MOSSY


def rooted(pixels, out):
    for number, (thick, points) in enumerate(ROOTS):
        here = np.zeros_like(pixels)
        root(here, [(x - out.left, y - out.top) for x, y in points], (thick, 1.2), COLD_ROOT, 0.6, number + 60)
        there = here[..., 3] > 0
        beside = np.pad(there, ((0, 0), (1, 0)))[:, :-1] & ~there & (pixels[..., 3] > 0)
        pixels[beside, :3] = COLD_ROOT[0]
        pixels[there] = here[there]
