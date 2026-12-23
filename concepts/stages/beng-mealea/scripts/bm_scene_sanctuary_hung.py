"""What hangs under the court's slabs, over the water of the gallery: roots that came through the joints, and beards of
moss from the wettest edges."""
import numpy as np
from PIL import Image

from bm_art import outlined
from bm_inks import MOSS, OUTLINE
from bm_scene_field_roots import limb
from bm_scene_sanctuary_fig import barked

# each root from the joint it comes out of to its end in the air: (column, row, half its width)
ROOTS = (
    ((153, 187, 1.7), (155, 193, 1.4), (152, 199, 1.1), (154, 205, 0.8), (153, 209, 0.5)), ((154, 193, 0.9), (158, 198, 0.7), (159, 202, 0.4)),
    ((222, 190, 1.7), (219, 196, 1.4), (222, 202, 1), (220, 208, 0.5)), ((220, 196, 0.9), (216, 200, 0.7), (216, 204, 0.4)),
    ((374, 168, 1.7), (371, 177, 1.4), (373, 187, 1.1), (371, 196, 0.5)), ((372, 178, 0.9), (376, 184, 0.7), (377, 190, 0.4)),
)
# beards: (first column, a row in the stone over them, how wide, how long)
BEARDS = ((144, 186, 7, 4), (163, 186, 5, 3), (190, 196, 6, 4), (207, 196, 5, 6), (232, 186, 8, 5), (302, 168, 8, 5), (355, 156, 10, 5), (380, 168, 4, 5), (326, 170, 3, 3))


def beard(out, solid, spot, seed):
    """Threads side by side from the edge itself, no two next to each other of a length; what hangs there is in the
    stone's shade, and only its first threads have some light."""
    first, row, wide, long = spot
    random = np.random.default_rng(seed)
    last = 0
    for i in range(wide):
        edge = row + int(np.argmin(solid[row:, first + i]))
        most = max(1, round(long * (1 - abs(i - wide * 0.4) / wide)))
        length = int(random.choice([each for each in range(1, most + 2) if each != last]))
        for down in range(length):
            tone = 3 - down * 0.7 - (i > wide * 0.4)
            out[edge + down, first + i] = (*MOSS['heap'][int(np.clip(round(tone), 1, 3))].astype(int), 255)

        last = length


def hung(stones, corner):
    """All of it, on a picture of the stones' own size."""
    left, top = corner
    solid = np.asarray(stones)[..., 3] > 0
    light = np.full(solid.shape, np.nan)
    for i, points in enumerate(ROOTS):
        limb(light, [(x - left, y - top, half) for x, y, half in points], 70 + i, 0.6, contrast=0.3, grain=0.06)

    # a line at both its sides, or a pale root before pale water would be smoke
    out = np.asarray(outlined(barked(light, 0.8), OUTLINE['heap'])).copy()
    for i, (first, row, wide, long) in enumerate(BEARDS):
        beard(out, solid, (first - left, row - top, wide, long), 20 + i)

    return Image.fromarray(out)
