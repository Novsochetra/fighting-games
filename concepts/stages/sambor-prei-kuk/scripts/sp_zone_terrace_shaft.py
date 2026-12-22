"""The wall the last hoist rises along, from the Gallery to the Lion Terrace (sp_ride_hoist.py saves it as
`sp-shaft-dig.png` and `sp-shaft-gallery.png`): not one wall but the temple's own years, each its own masonry with an
uneven edge to the next. From the foot: the Gallery's brick and the fig's trunks, going in under a band of laterite;
a pale string course; the old temple's fine brick with its false door, plaster still on it; the later, bigger brick,
bellied out and cracked under the weight of what stands on it, and mended with whatever lay about; and the terrace's
foundation. The day comes down the shaft and widens as he rises, a whole brick lit or not.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace_shaft.py [where to look]
"""
import sys

import numpy as np
from PIL import Image

import sp_art as art
import sp_ride_walls as walls
from sp_ride_diggings import MAKERS
from sp_ride_gallery import met
from sp_zone_terrace_shaft_bond import ROWS, WIDTH, Shaft, courses, under_edge
from sp_zone_terrace_shaft_crown import crowned
from sp_zone_terrace_shaft_door import built
from sp_zone_terrace_shaft_foot import gallery_brick, stored
from sp_zone_terrace_shaft_growth import cushion, painted_band, plastered, rooted
from sp_zone_terrace_shaft_plan import (BIG, BIG_FOOT, CRACK, DOOR, EVEN, FINE, FINE_FOOT, LATERITE, LATERITE_FOOT,
                                        ROOTS, belly, light, moulded, step_of)
from sp_zone_terrace_shaft_wear import broken_face, cracked, drained, patched, putlogs

BACK = 'backdrops/sambor-prei-kuk'


def swollen(shaft):
    """the belly's own light: its upper left turned to the day, its lower right away from it"""
    ys, xs = np.mgrid[130:262, 0:WIDTH]
    away = np.hypot((xs - 236) / 64, (ys - 206) / 46)
    turned = -((xs - 236) / 64 * 0.7 + (ys - 206) / 46)
    shaft.step[130:262] += np.rint(np.where(away < 1.25, turned * 1.9 * np.clip(1.5 - away, 0, 1), 0) * 2) / 2


def upper(shaft):
    """from the terrace's foundation down to the string course, each band laid before the one that stands on it"""
    courses(shaft, (250, FINE_FOOT), FINE)
    plaster = plastered(shaft, [(66, 356, 46, 34), (24, 338, 22, 20), (130, 330, 24, 18), (316, 306, 24, 20), (346, 396, 26, 15)])
    painted_band(shaft, plaster, 352)
    putlogs(shaft, [(34, 398, ''), (104, 400, 'stub'), (146, 396, ''), (288, 398, 'fern'), (330, 368, ''), (276, 326, '')])
    broken_face(shaft, [(150, 366, 17, 16), (366, 338, 20, 24)])
    built(shaft, *DOOR)

    banded(shaft, lambda top: courses(top, (94, 118), EVEN), seed=11)
    banded(shaft, lambda top: courses(top, (118, 284), BIG, bend=belly, foot=step_of(BIG_FOOT)))
    swollen(shaft)
    patched(shaft, (84, 212), (46, 30))
    putlogs(shaft, [(150, 160, 'stub'), (208, 158, ''), (274, 156, ''), (352, 168, 'fern'), (18, 150, '')])
    broken_face(shaft, [(24, 214, 20, 15), (346, 262, 26, 13)])
    shaft.lay(MAKERS['jars'](74, 56), 300, 192)
    for x, y, wide in ((236, 153, 15), (112, 262, 12), (322, 274, 10), (22, 140, 9)):
        cushion(shaft, x, y, wide)


def banded(shaft, lay, seed=7):
    """lays one band over what is there, and the shade of its broken foot under it"""
    top = Shaft(light, seed)
    lay(top)
    shaft.step[top.solid], shaft.kind[top.solid] = top.step[top.solid], top.kind[top.solid]
    shaft.flat[top.solid] = 0
    shaft.solid |= top.solid
    under_edge(shaft, top.solid, 5)


def lower(shaft):
    broken_face(shaft, [(312, 578, 14, 16), (18, 628, 20, 14)])
    banded(shaft, lambda top: courses(top, (433, 524), LATERITE, foot=step_of(LATERITE_FOOT)))
    drained(shaft, 206, 446, 50)
    banded(shaft, moulded)
    for x, wide in ((26, 16), (140, 11), (346, 19)):
        cushion(shaft, x, FINE_FOOT + 1, wide)


def shaft_wall():
    # the Gallery's own brick, with its trunks and the raiders' lamp, is a painted picture; all over it is laid here
    shaft = Shaft(light, 3)
    shaft.lay(gallery_brick(), 0, 0)

    ground = shaft.pixels()
    shaft.solid[:] = False
    shaft.flat[:] = 0

    lower(shaft)
    upper(shaft)
    cracked(shaft, CRACK, 3)
    shaded_under(ground, shaft.solid)

    grown = rooted(shaft, ROOTS)
    over, out = shaft.pixels(), Image.fromarray(ground, 'RGBA')
    out.alpha_composite(Image.fromarray(over, 'RGBA'))

    return crowned(np.asarray(out).copy(), grown), over[..., 3] > 0


def shaded_under(values, solid):
    """the laterite's shade on the Gallery's brick and trunks that go in under it"""
    foot = [int(np.nonzero(column)[0].max()) for column in solid.T]
    for x, last in enumerate(foot):
        for i, share in enumerate((0.72, 0.62, 0.5, 0.4, 0.3, 0.2, 0.12)):
            part = values[last + 1 + i, x, :3].astype(float)
            values[last + 1 + i, x, :3] = np.rint(part * (1 - share) + np.array((22, 38, 48)) * share)


def shaft():
    values, over = shaft_wall()
    # the Gallery's day starts under the laterite, in its own brick
    under = met(walls.opaque(values[..., :3]))
    under[:ROWS][over] = values[over]

    return stored(walls.opaque(joined(under[..., :3])))


def joined(values, reach=46, beside=24):
    """what the light on the Gallery's own rows has over the last rows above them, let in a little more row by row"""
    lacking = values[ROWS:ROWS + 16].mean(axis=0) - values[ROWS - 16:ROWS].mean(axis=0)
    even = np.ones(2 * beside + 1) / (2 * beside + 1)
    lacking = np.stack([np.convolve(np.pad(lacking[:, i], beside, 'edge'), even, 'valid') for i in range(3)], axis=1)
    values[ROWS - reach:ROWS] += np.linspace(0, 1, reach)[:, None, None] * lacking[None]

    return values


def main(look=None):
    whole = shaft()
    if look:
        whole.save(look)
        return

    art.save(whole.crop((0, 0, WIDTH, ROWS)), f'{BACK}/sp-shaft-dig.png', 160)
    art.save(whole.crop((0, ROWS, WIDTH, whole.height)), f'{BACK}/sp-shaft-gallery.png', 96)


if __name__ == '__main__':
    main(*sys.argv[1:])
