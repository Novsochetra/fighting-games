"""The small dressing stood on each zone's new top, as the game stands it (its foot `GROUND_SINK`
rows under the walk line, drawn over the ground and its lips), before and after `at_dress.py`:

    python3 at_dress_map.py   writes autotile-notes/dress-<kit>.png (x3), old pieces over new ones
"""
from collections import defaultdict

import numpy as np
from PIL import Image

from at_dress import KIT_OF, committed, dressed, pieces
from at_maps import SHADES, backdrop, graded
from at_source import NOTES
from at_tiler import laid
from at_kits import OUT

GROUND_SINK = 3
ROWS = ['.' * 44] * 3 + ['#' * 44] * 2
WALK = 3 * 16


def stood(canvas, piece, x, sink):
    height, width = piece.shape[:2]
    top = WALK - height + sink
    area = canvas[top:top + height, x:x + width]
    alpha = piece[..., 3:4] / 255
    area[..., :3] = piece[..., :3] * alpha + area[..., :3] * (1 - alpha)


def row_of(kit, names, change):
    ground = laid(ROWS, OUT / f'kit-auto-{kit}.png', SHADES[kit]).astype(np.float64)
    picture = backdrop(kit, (ground.shape[1], 216))[216 - ground.shape[0]:]
    alpha = ground[..., 3:4] / 255
    picture[..., :3] = ground[..., :3] * alpha + picture[..., :3] * (1 - alpha)
    x = 4
    for name in names:
        piece, sink = change(name)
        if x + piece.shape[1] >= picture.shape[1]:
            break

        stood(picture, piece, x, sink)
        x += piece.shape[1] + 3

    return graded(picture, kit)


def families():
    found = defaultdict(list)
    for path in pieces():
        if not path.stem[-1].isdigit() or path.stem.endswith('-0'):
            found[KIT_OF[path.stem.split('-')[0]]].append(path)

    return found


if __name__ == '__main__':
    for kit, paths in families().items():
        names = {path.stem: committed(path) for path in paths}
        before = row_of(kit, names, lambda name: (names[name], 0))
        after = row_of(kit, names, lambda name: (dressed(name, names[name]), GROUND_SINK))
        both = np.clip(np.rint(np.concatenate([before, after], axis=0)), 0, 255).astype(np.uint8)
        image = Image.fromarray(both, 'RGBA')
        image.resize((image.width * 3, image.height * 3), Image.NEAREST).save(NOTES / f'dress-{kit}.png')
        print('dress', kit, len(paths))
