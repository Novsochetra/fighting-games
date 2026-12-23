"""What the trees of the Gallery Roofs make to stand on: a roof stone the fig lifted as it grew, and the
trunk that came down over the first bay."""
import numpy as np
from PIL import Image

from bm_art import outlined
from bm_inks import STONE
from bm_kit_matter import noise, ramp
from bm_scene_roofs_fig import BARK, MOSS
from bm_scene_roofs_roots import DAY_ROOT, root

# where feet have worn the bark off the trunk
WORN = ramp('#f0c878', '#fff0b8')


def held_stone():
    """A carved roof stone the tree lifted as it grew: 48 across, its roots over it and on under it. Its
    top is 5 rows down."""
    out = np.zeros((34, 60, 4), np.uint8)
    y, x = np.mgrid[0:34, 0:60]
    body = (x >= 6) & (x < 54) & (y >= 5) & (y < 17 - (x > 49) * 3 - (x < 9) * 2)
    tone = np.where(y < 7, 6, np.where(y < 11, 5, 4)) - (x > 40) - (x > 50)
    tone = np.where(noise((60, 34), (7, 3), 9) > 0.55, tone - 1, tone)
    tone = np.where((y == 11) | (y == 16), 1, tone)
    out[body, :3] = STONE['roof'][np.clip(tone, 0, 7)][body]
    out[body, 3] = 255
    # a band of petals along its face, as on every cornice here
    for first in range(9, 48, 6):
        for across, head in ((0, 13), (1, 12), (2, 12), (3, 13)):
            out[head:16, first + across, :3] = STONE['roof'][5 - across]

    out = np.asarray(outlined(Image.fromarray(out), (20, 38, 58))).copy()
    for number, (points, widths) in enumerate((
        ([(13, 0), (15, 5), (12, 12), (14, 22), (11, 30)], (5, 1.4)),
        ([(47, 0), (45, 5), (48, 11), (45, 20), (47, 33)], (5, 1.4)),
        ([(24, 14), (26, 20), (24, 25)], (2, 1)),
        ([(37, 14), (35, 21), (38, 28)], (3, 1)),
    )):
        root(out, points, widths, DAY_ROOT, 0.3, number + 40)

    return Image.fromarray(out)


def fallen_trunk():
    """The tree that came down over the first bay: 96 across and more, its broken end to the left, its butt
    over the lip of the second roof with its shade under it, moss along its back. He walks on its row 8."""
    wide, tall, back = 116, 40, 8
    y, x = np.mgrid[0:tall, 0:wide]
    head = back + (noise((wide, 1), (23, 1), 2) * 0.9).round() + (x > 104)
    foot = back + 17 - (x / 40).round() + (noise((wide, 1), (13, 1), 6) * 1.2).round()
    splinter = np.array([0, 5, 2, 8, 4, 1, 7, 3, 9, 6])[(y // 2) % 10]
    down = (y - head) / np.maximum(foot - head, 1)
    butt = wide - 3 - (np.abs(down - 0.42) * 2.1) ** 3.2 * 9 - np.array([0, 1, 0, 2, 1])[(y // 3) % 5]
    solid = (y >= head) & (y < foot) & (x >= splinter) & (x < butt)

    furrows = noise((wide, tall), (15, 1.6), 8) * 0.17 + noise((wide, tall), (5, 1.2), 9) * 0.08
    light = np.clip(1.02 - down * 0.98 + furrows - x / wide * 0.1, 0, 1)
    out = np.zeros((tall, wide, 4), np.uint8)
    out[solid, :3] = BARK[(light * (len(BARK) - 1)).round().astype(int)][solid]
    out[solid, 3] = 255

    raw = solid & (x < splinter + 4)
    out[raw, :3] = ramp('#8a5a2c', '#c9893a', '#f2bd62')[np.clip(2 - (down * 3).astype(int), 0, 2)][raw]
    out[solid & (x > butt - 4), :3] = BARK[np.clip((light * 5).round() - 1, 0, 4).astype(int)][solid & (x > butt - 4)]

    # one knot only: two of them look back at the player
    ring = np.hypot((x - 84) / 1.8, y - back - 7)
    out[solid & (ring < 2.8), :3] = BARK[2]
    out[solid & (ring < 1.6), :3] = BARK[4]

    out = np.asarray(outlined(Image.fromarray(out), (20, 38, 58))).copy()
    under = (x >= wide - 11) & (x < wide - 2) & (y >= foot) & (y < foot + 3 - (x > wide - 5)) & (out[..., 3] == 0)
    out[under] = (28, 52, 74, 255)

    # its back has the evening along it: a lit edge in place of the dark one, worn through in a few places
    lit = noise((wide, 24), (9, 24), 12)[0] > -0.38
    for column in range(10, wide - 12):
        out[int(head[0, column]) - 1, column] = (*(WORN[1] if lit[column] else BARK[4]), 255)
        out[int(head[0, column]), column] = (*(WORN[0] if lit[column] else BARK[3]), 255)

    random = np.random.default_rng(4)
    for start, across in ((15, 11), (38, 6), (52, 17), (88, 9)):
        for column in range(start, start + across):
            near = 1 - abs(column - start - across / 2) / across
            for step in range(-2 if near > 0.7 else -1, int(near * random.integers(2, 7))):
                out[int(head[0, column]) + step, column] = (*MOSS[max(1, 4 - max(step, 0))], 255)

    for number, (column, end, across) in enumerate(((22, 33, 2), (31, 38, 3), (56, 31, 2), (74, 39, 3), (80, 30, 2), (97, 34, 2))):
        root(out, [(column, int(foot[0, column]) - 2), (column + 2, 28), (column - 1, end)], (across, 1), DAY_ROOT, 0.6, number + 7)

    return Image.fromarray(out)
