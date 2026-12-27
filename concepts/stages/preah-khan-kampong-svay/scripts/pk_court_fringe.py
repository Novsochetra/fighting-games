"""What hangs under the court's ledges: broken stones of its own wall in clusters, the temple's corbels between them
(from the galleries' and the outer wall's hanging strips), roots, and the same stones in dusk behind.
"""
import numpy as np

from pk_gallery_under import rooted
from pk_sheet import clear, cut, sheet
from pk_sheet_broken import SHAPES, cluster, in_dusk, plugged
from pk_sheet_runs import mirrored, over, relit_teeth, sprig
from pk_sheet_stones import toned

# the first rows, which lie over the foot it hangs from; how far down its stones go; and its roots, which alone reach the
# last thirteen rows, all that the drawer shows over a low floor
ROOT, DEEP, TALL = 5, 24, 37
# the painter's corbels, line and all, on the halved sheets
CORBELS = {
    'long': ('pk-ground-gallery', (196, 41, 213, 57)),
    'plain': ('pk-ground-gallery', (155, 41, 173, 54)),
    'small': ('pk-ground-wall', (168, 38, 177, 48)),
}
ROOTS = [(135, 46, 150, 64), (222, 46, 235, 65)]
BEHIND = [36, 44, 30, 48, 34, 40, 46, 32, 38, 42, 36, 0]
BARK = (132, 80, 46)
DUSK = np.array([40.0, 48.0, 54.0])


def corbel(name, tall):
    picture, box = CORBELS[name]
    art = cut(sheet(picture), box)
    out = clear(tall, art.shape[1])
    out[:len(art)] = art

    return out


def run_of(mason, order, width, tall):
    """Corbels and clusters side by side, the last cluster as wide as what is left."""
    parts = []
    for turn, one in enumerate(order):
        left = width - sum(part.shape[1] for part in parts)
        wide = one if turn < len(order) - 1 else left
        parts.append(corbel(one, tall) if isinstance(one, str) else cluster(mason, wide, SHAPES[turn // 2 % len(SHAPES)], tall))

    return np.concatenate(parts, axis=1)


def hanging(mason, order, width, places):
    """The strip: `order` names a corbel or gives a cluster's width. `places`: (root, its mirror from 2 on; column)."""
    tall = DEEP - ROOT
    near = relit_teeth(run_of(mason, order, width, tall), sun=0.25, shade=0.2)
    far = np.roll(in_dusk(run_of(mason, BEHIND, width, tall - 2), DUSK, 0.62), -17, axis=1)
    held = plugged(over(np.concatenate([clear(2, width), far]), near))
    strip = np.concatenate([clear(ROOT, width), held, clear(TALL - DEEP, width)])
    # as pale as they are painted, a root under a dark ledge looks like a bone
    roots = [toned(sprig(sheet('pk-ground-gallery'), box, True), 0.84, BARK, 0.4) for box in ROOTS]

    return rooted(strip, roots + [mirrored(art) for art in roots], places)
