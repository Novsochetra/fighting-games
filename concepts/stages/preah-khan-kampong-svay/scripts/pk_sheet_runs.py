"""Long runs that go round without a seam: a strip lengthened from its own parts, grass or sand laid over whole
stones, and what hangs under a ledge. Every run is as long as the wall (512), so no stretch of it comes back
on one screen.
"""
import numpy as np

from pk_sheet import clear, cut, regions, solid
from pk_sheet_stones import INK, SHADE, SUN, is_dark, mixed

CELL = 16
# the walk line is row 16 of a run: a cell of blades over it, a cell of stone under it
LIP = CELL


def mirrored(part):
    return part[:, ::-1].copy()


def over(low, high):
    return np.where(solid(high)[..., None], high, low)


def deepened(part, height, at=0):
    out = clear(height, part.shape[1])
    out[at:at + len(part)] = part[:height - at]

    return out


def chained(parts, length, order=None, overlap=0):
    """Parts end to end, in an `order` of their own if given, then again, cut to the length at the last part's
    end. `overlap`: how many columns two neighbours may share, laid where they are most alike."""
    height = max(len(part) for part in parts)
    line = [deepened(parts[at], height) for at in (order or range(len(parts)))]
    out = line[0]
    for part in line[1:]:
        out = joined(out, part, overlap)
    if out.shape[1] < length:
        raise SystemExit(f'the parts make {out.shape[1]} columns, not {length}')

    return closed(out, length, overlap)


def joined(left, right, overlap):
    if not overlap:
        return np.concatenate([left, right], axis=1)

    unlike = [np.abs(left[:, -by:] - right[:, :by]).mean() for by in range(1, overlap + 1)]
    by = int(np.argmin(unlike)) + 1
    seam = left[:, -by:].copy()
    # each row changes hands at a place of its own, so no seam runs straight down
    hands = (np.arange(len(left)) * 7 % (by + 1))[:, None] <= np.arange(by)[None]

    return np.concatenate([left[:, :-by], np.where(hands[..., None], right[:, :by], seam), right[:, by:]], axis=1)


def closed(run, length, overlap):
    """What is too long comes off as whole columns of the quietest places, so the run's own ends still meet."""
    out = run
    while out.shape[1] > length:
        extra = out.shape[1] - length
        unlike = np.abs(np.diff(out, axis=1)).sum((0, 2))
        unlike[:3] = unlike[-3:] = np.inf
        quiet = sorted(np.argsort(unlike, kind='stable')[:extra * 3:3][:extra])
        out = np.delete(out, quiet, axis=1)

    return out


def is_straw(values):
    """Dry grass, sand and leaves: yellow, where laterite is red."""
    red, green, blue = (values[..., i] for i in range(3))

    return solid(values) & (green > red * 0.5) & (green > blue * 1.3) & (red > 95)


def grass_of(values, walk, span, down=7):
    """A stretch of the painter's grass as a run: its blades over the walk line, its mat on it, and the tips
    that hang over the stones. The first rows under the walk line are closed, as they are walked on."""
    low, high = span
    band = cut(values, (low, walk - LIP, high, walk + CELL))
    straw = is_straw(band)
    keep = straw.copy()
    keep[LIP:LIP + 3] = solid(band)[LIP:LIP + 3]
    # under its closed rows the mat hangs only from itself
    for y in range(LIP + 3, 2 * CELL):
        keep[y] &= keep[y - 1] & (y < LIP + down)
    blades = band.copy()
    dark = solid(band) & ~straw
    root = np.median(band[LIP:LIP + 3][straw[LIP:LIP + 3]][:, :3], axis=0) * [0.62, 0.55, 0.6]
    blades[dark, :3] = root
    keep[:LIP] = (solid(band) & (straw | touching(straw)))[:LIP]

    return unspecked(np.where(keep[..., None], blades, 0))


def touching(mask):
    near = np.zeros_like(mask)
    for down, across in ((1, 0), (0, 1), (0, -1)):
        near |= np.roll(mask, (-down, across), (0, 1))

    return near


def unspecked(values, least=3):
    """No lone pixels: what hangs together in fewer than `least` goes."""
    out = values.copy()
    for left, top, right, bottom, count in regions(solid(values), join=1):
        if count < least:
            out[top:bottom, left:right] = 0

    return out


def shadowed(stones, mat, share=0.5):
    """The dusk a hanging mat throws on the two rows of stone under its tips."""
    laid = solid(mat)
    out = stones
    for reach, amount in ((1, share), (2, share * 0.5)):
        under = np.roll(laid, reach, 0) & ~laid & solid(stones)
        under[:reach] = False
        out = mixed(out, under, INK, amount)

    return out


def topped(stones, mat):
    """A mat over a course of whole stones that starts under the walk line: a run of two cells' height."""
    course = np.concatenate([clear(LIP, stones.shape[1]), stones])

    return over(shadowed(course, mat), mat)


def teeth_of(values, box, spans, root_tone=0.8):
    """The painter's broken underside as whole parts, each cut where a joint is and little hangs."""
    left, top, right, bottom = box
    band = cut(values, box)
    band[is_straw(band) & (np.arange(len(band)) > 4)[:, None], :3] *= root_tone

    return [band[:, low - left:high - left] for low, high in spans]


def relit_teeth(strip, sun=0.4, shade=0.4):
    """Loose stones lit from the right as the wall's are: warm by a line on the right, dusky by one on the left."""
    rock = ~is_dark(strip)
    beside = lambda step: ~np.roll(rock, step, 1) & rock
    wide = rock & np.roll(rock, 1, 1) & np.roll(rock, 2, 1) | rock & np.roll(rock, -1, 1) & np.roll(rock, -2, 1)
    out = mixed(strip, beside(-1) & wide, SUN, sun)
    out = mixed(out, beside(1) & wide, SHADE, shade)
    under = rock & ~np.roll(rock, -1, 0) & wide

    return mixed(out, under, SHADE, shade)


def before(strip, far, drop=3, haze=0.5, height=32):
    """The same broken stones again behind, lower and lost in dusk, so the underside has a depth."""
    # it loses its longest roots, which would be cut across at the foot
    behind = deepened(far[:height - drop - 1], height, drop)
    behind[solid(behind), :3] += (SHADE * 0.62 - behind[solid(behind), :3]) * haze

    return over(behind, deepened(strip, height))


def dried(values, cast=(0.96, 1.03, 1.2), dim=0.96):
    """Straw paler and less orange, as grass is at the end of the dry season."""
    out = values.copy()
    straw = is_straw(values)
    out[straw, :3] = np.clip(out[straw, :3] * cast * dim, 0, 255)

    return out


def sprig(values, box, is_root=False):
    """A tuft or a root alone. A root is cut where it hangs in the clear, line and all; a tuft is lifted off the
    ground line it was painted on."""
    band = cut(values, box)
    keep = solid(band) if is_root else is_straw(band)
    left, top, right, bottom, _ = max(regions(keep, join=1), key=lambda one: one[4])
    alone = np.where(keep[..., None], band, 0)[top:bottom, left:right]

    return alone if is_root else alone[:-1]


def planted(wall, places, pitch=CELL, dim=0.82):
    """Tufts and roots in a wall's joints: (art, its left column, the course, whether it hangs). A tuft stands on
    the foot of its course; a root hangs from the joint over it."""
    out = wall.copy()
    height, width = wall.shape[:2]
    for art, x, course, hangs in places:
        dull = art.copy()
        dull[solid(dull), :3] *= 1.08 if hangs else dim
        y = course * pitch - 1 if hangs else (course + 1) * pitch - 1 - len(art)
        at = np.ix_((np.arange(art.shape[0]) + y) % height, (np.arange(art.shape[1]) + x) % width)
        out[at] = np.where(solid(dull)[..., None], dull, out[at])

    return out
