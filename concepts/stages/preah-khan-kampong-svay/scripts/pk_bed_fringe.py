"""What hangs under the baray's ledges: teeth of broken clods, torn along their cracks, and the painter's dry roots."""
import numpy as np

from pk_bed_sheet import blades, straw
from pk_bed_torn import dents, edge_lit, lined, torn
from pk_sheet import regions, solid
from pk_sheet_runs import over

# the painter's roots under his line of shells
ROOTS = [(17, 56, 29, 66), (53, 55, 62, 66)]


def tapered(keep, steepest=3):
    """Teeth that narrow downward: the drawer shows the end of a run column by column, where an upright edge would
    be left hanging as a hair."""
    rows = np.arange(len(keep))[:, None]
    foot = np.where(keep, rows, 0).max(0)
    for _ in range(12):
        foot = np.minimum(foot, np.minimum(np.roll(foot, 1), np.roll(foot, -1)) + steepest)

    return keep & (rows <= foot)


def teeth(texture, random, deepest=30):
    """What hangs: teeth of uneven width and depth, some close together, some shallow between two deep ones."""
    height, width = texture.shape[:2]
    depth, x = np.zeros(width), 0
    while x < width:
        wide = int(random.integers(16, 40))
        wide = width - x if width - x - wide < 14 else wide
        deep = random.uniform(17, deepest) if random.random() < 0.62 else random.uniform(7, 14)
        across, peak = np.linspace(-1, 1, wide), random.uniform(-0.4, 0.4)
        slope = np.where(across < peak, (across + 1) / (peak + 1), (1 - across) / (1 - peak))
        root = random.uniform(1, 6)
        depth[x:x + wide] = root + (deep - root) * slope ** 0.75
        x += wide
    # between two teeth the clods of the root are rounded off as well
    depth = np.where(depth < 9, depth + 2 - dents(texture[8::-1].transpose(1, 0, 2)), depth)
    down = np.arange(height)[:, None]
    keep = tapered(torn(texture, down <= np.minimum(depth - 4, height - 8), down >= np.minimum(depth + 4, height - 2)))

    return edge_lit(lined(texture, keep), keep, sun=0.3)


def root_of(box):
    """A root in the shade, with a dark side: one pixel of pale line would be lost on a pale sky."""
    band = straw(blades(box, 108))
    left, top, right, bottom, _ = max(regions(solid(band)), key=lambda one: one[4])
    root = np.pad(band[top:bottom, left:right] * [0.66, 0.62, 0.6, 1], ((0, 0), (1, 0), (0, 0)))
    shade = np.roll(solid(root), -1, 1) & ~solid(root)
    root[shade] = [54, 52, 50, 255]

    return root


def rooted(hung, random, apart=(34, 70)):
    """Dry roots out of the underside, between the clods and never lower than the picture is tall."""
    out, x = hung.copy(), int(random.integers(*apart))
    roots = [root_of(box) for box in ROOTS]
    while x < hung.shape[1] - 16:
        root = roots[int(random.integers(len(roots)))]
        root = root[:, ::-1] if random.integers(2) else root
        # it comes out where its own first row is
        stem = x + int(np.flatnonzero(solid(root[0])).mean())
        y = np.flatnonzero(solid(hung[:, stem])).max() + 1
        rows = min(len(root), len(out) - y)
        if rows >= 5:
            at = np.s_[y:y + rows, x:x + root.shape[1]]
            out[at] = over(root[:rows], out[at])
        x += int(random.integers(*apart))

    return out
