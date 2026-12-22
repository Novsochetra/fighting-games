"""The bare brick walls the hero fells (`sp_zone_moat_shell`, `sp_zone_ravine_tower`, `sp_zone_fig_pier`,
`sp_zone_terrace_pier`) as `sp_topples.py` needs them: the frames of their fall and the bridge each becomes,
all one wall, turned with every brick kept.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_mason import COURSE, rgb
from sp_mason_bricks import edged
from sp_mason_growth import tuft
from sp_mason_wear import broken_under, steps, struck_through
from sp_topples_bits import hung, spilled
from sp_topples_fall import GROWS_FROM, eased
from sp_topples_lean import turned
from sp_topples_shape import OUTLINE, picture, values

# room over a standing wall for its grass
OVER = 8
# from this angle its left side is the one that looks up at the sun
LIES_FROM = 40
STUB = [(0, 3), (6, 1), (13, 4), (19, 6), (26, 3), (31, 5), (36, 2)]


def drawn(wall, grass=()):
    """a wall as pixels, one pixel round it, its grass over all"""
    array = np.pad(edged(wall.pixels(), **wall.look.rim), ((OVER, 0), (0, 0), (0, 0)))
    for seed, (x, y, tall) in enumerate(grass):
        tuft(array, x + 1, y + 1 + OVER, seed, tall)

    return array.astype(np.uint8)


def stub(shell):
    """the last courses of it, still standing where it broke off"""
    wall = shell.wall()
    # a shell may break off higher up, in a shape of its own
    rows, outline = getattr(shell, 'BROKEN_OFF', (9, STUB))
    gone = steps([point for point in outline if point[0] < wall.width], wall.width)
    wall.without(0, wall.height - rows)
    for x, top in enumerate(gone):
        wall.kind[:top, x] = 0
        wall.tone[top, x] = min(8, wall.tone[top, x] + 2)

    return edged(wall.pixels(), **wall.look.rim).astype(np.uint8)


def pose(angle, foot, back, sink):
    """where the lower right corner of its foot is: it slips off the edge as it goes over, so that it ends
    with its upper side on the walk line"""
    over = eased((angle - 24) / 62)

    return foot[0] - (back - 1) * over, foot[1] + sink * over


def frames(shell, angles, size, foot, back=5, bridge=True):
    """standing, leaning, giving way, then an angle a frame; it is let out a little at a time to its whole
    length once it is well over, where nobody sees it grow. One that leaves no `bridge` stays on the ground"""
    out, left = [], stub(shell) if bridge else None
    grown, sink = shell.STANDS, shell.WIDE if bridge else 0
    for angle in angles:
        if angle > GROWS_FROM:
            grown = min(shell.TALL, grown + 10)

        canvas = np.zeros((size[1], size[0], 4), np.uint8)
        if bridge:
            paste(canvas, left, foot[0] - left.shape[1] + 1, foot[1] - left.shape[0] + 1)

        wall = drawn(shell.wall(grown, lying=angle > LIES_FROM), shell.GRASS)
        fallen = turned(canvas, wall, angle, pose(angle, foot, back, sink))
        if hasattr(shell, 'bedded'):
            shell.bedded(fallen, foot, angle)

        out.append(picture(fallen))

    return out


def turned_round(shell, angles, size, foot):
    """its fall the other way, for a strip the game draws mirrored: the sun on its far side here"""
    out = []
    for angle in angles:
        canvas = np.zeros((size[1], size[0], 4), np.uint8)
        wall = drawn(shell.wall(), shell.GRASS)[:, ::-1]
        out.append(picture(turned(canvas, wall, angle, pose(angle, foot, 1, 0))))

    return out


def fewer(pictures, colours):
    """their rarest tones laid on the nearest other one until so many are left"""
    arrays = [values(one) for one in pictures]
    solid = np.concatenate([array[array[..., 3] > 0][:, :3] for array in arrays])
    tones, counts = np.unique(solid, axis=0, return_counts=True)
    tones, counts = tones.astype(float), counts.astype(float)
    became = {}
    while len(tones) > colours:
        gaps = ((tones[:, None] - tones[None]) ** 2).sum(axis=2) + np.eye(len(tones)) * 1e9
        cost = gaps * np.minimum(counts[:, None], counts[None])
        one, other = np.unravel_index(cost.argmin(), cost.shape)
        rare, kept = (one, other) if counts[one] < counts[other] else (other, one)
        became[tuple(tones[rare].astype(int))] = tuple(tones[kept].astype(int))
        counts[kept] += counts[rare]
        tones, counts = np.delete(tones, rare, axis=0), np.delete(counts, rare)

    for array in arrays:
        for tone, other in became.items():
            array[(array[..., :3] == tone).all(axis=2) & (array[..., 3] > 0), :3] = other

    return [picture(array) for array in arrays]


def paste(canvas, array, left, top):
    height, width = array.shape[:2]
    solid = array[..., 3] > 0
    canvas[top:top + height, left:left + width][solid] = array[solid]


def in_one_piece(array):
    """without the crumbs of it that nothing holds any more"""
    labels, _ = ndimage.label(array[..., 3] > 0)
    array[labels != np.bincount(labels[labels > 0]).argmax()] = 0

    return array


def lying(shell):
    """down: its upper side level and lit, no line drawn along it, as feet stand there"""
    whole = shell.wall(shell.TALL, lying=True)
    broken_under(whole, getattr(shell, 'BURST', []))
    struck_through(whole, getattr(shell, 'HOLES', {}))
    if hasattr(shell, 'shaded_under'):
        shell.shaded_under(whole)

    wall = drawn(whole)[OVER:]
    down = np.asarray(Image.fromarray(wall, 'RGBA').transpose(Image.Transpose.ROTATE_270)).copy()

    return in_one_piece(down[1:]) if hasattr(shell, 'HOLES') else down[1:]


def heaved(canvas, left, walk, uneven, tones):
    """its walk line a pixel or two up or down where a brick stands out of it or is gone (`uneven`)"""
    for number, by in uneven.items():
        x = left + number * COURSE
        if by < 0:
            canvas[walk:walk - by, x:x + COURSE] = 0
            canvas[walk - by, x:x + COURSE, :3] = tones[1]
        else:
            canvas[walk - by:walk, x:x + COURSE - 1] = (*tones[1], 255)
            canvas[walk - by, x:x + COURSE - 1, :3] = tones[0]
            canvas[walk - by:walk, x + COURSE - 1] = (*tones[2], 255)


def rimmed(heap, look):
    """loose bricks with the wall's own line round them, if it has one"""
    array = values(heap)
    if look.rim:
        array[(array == OUTLINE).all(axis=2), :3] = look.rim['dark']

    return picture(array)


def heaped(canvas, span, tones, look):
    """loose bricks two or three deep on its walk, over both banks"""
    near, far = (rimmed(heap, look) for heap in (spilled(24, 5, slope=1.0, tones=tones), spilled(36, 6, tones=tones)))
    left, right, walk = span
    paste(canvas, values(near), left - 4, walk - near.height + 1)
    paste(canvas, values(far)[:, ::-1], right - 24, walk - far.height + 1)


def deck(shell, length, back=5, floor=None):
    """the bridge: the wall itself between the banks, its foot on the near one, its crown on the far one,
    bricks burst out where both struck, its own roots and dry creepers hanging under it, and
    what burst out of it on the ground `floor` under its walk line. Centred on the span"""
    # room beside it for its stub
    pad, walk = max(48, shell.WIDE + 4), 17
    wall = lying(shell)
    canvas = np.zeros((walk + max(wall.shape[0] + 18, (floor or 0) + 1), length + 2 * pad, 4), np.uint8)
    left = stub(shell)
    paste(canvas, left, pad - left.shape[1] + 1, walk - left.shape[0] + 1)
    paste(canvas, wall, pad - back - 1, walk)
    if hasattr(shell, 'bedded'):
        shell.bedded(canvas, (pad, walk), 90)

    if hasattr(shell, 'landed'):
        shell.landed(canvas, (pad + length, walk))

    for seed, share in enumerate((0.16, 0.27, 0.43, 0.58, 0.74, 0.86)):
        x = pad + round(length * share)
        under = int(np.nonzero(canvas[:, x, 3])[0][-1])
        hung(canvas, x, under - 1, 7 + seed * 5 % 11, seed)

    tones = [rgb(shell.FACE[i]) for i in (8, 6, 4)]
    heaved(canvas, pad - back, walk, getattr(shell, 'UNEVEN', {}), tones)
    for at, wide, seed in ((6, 30, 7), (30, 44, 9)) if floor else ():
        heap = values(rimmed(spilled(wide, seed, rows=(0.8, 0.35), slope=0.6, tones=tones), shell.LOOK))
        paste(canvas, heap, pad + at, walk + floor - heap.shape[0] + 1)

    if hasattr(shell, 'strewn'):
        shell.strewn(canvas, (pad, pad + length, walk))
    else:
        heaped(canvas, (pad, pad + length, walk), tones, shell.LOOK)

    for seed, share in enumerate((0.22, 0.52, 0.8)):
        tuft(canvas, pad + round(length * share), walk, seed + 40, 4, 2)

    return picture(canvas), walk


def rubble(shell, size=(96, 28)):
    """one that leaves no bridge: three drums of it that have parted and rolled, sunk in its own brick"""
    wall = lying(shell)
    out = np.zeros((size[1], size[0], 4), np.uint8)
    for (start, end), at, turn in (((0, 24), (3, 6), 6), ((25, 45), (33, 12), -8), ((47, wall.shape[1]), (58, 5), 9)):
        drum = edged(wall[2:, start:end].astype(float)).astype(np.uint8)
        turned(out, drum, turn, (at[0] + drum.shape[1], at[1] + drum.shape[0]))

    tones = [rgb(shell.FACE[i]) for i in (8, 6, 4)]
    for x, seed in ((0, 11), (42, 6)):
        heap = values(spilled(54, seed, rows=(0.95, 0.55, 0.2), slope=0.4, tones=tones))
        paste(out, heap, x, size[1] - heap.shape[0])

    return picture(out)
