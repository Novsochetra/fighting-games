"""The roof camp's lean-to and its cloth. The tarp is one sheet, told by where each spot (u across, v down)
of it is, so its two patches stay sewn where they are when it hangs, sags, curls and flies away."""
import numpy as np

from bm_props_lines import along
from bm_props_matter import blank, lay, put
from bm_props_parts import crate, jar, knot, shaded
from bm_props_shapes import grain, stone
from bm_props_wood import bamboo, upright
from bm_props_worn import beside, slid, solid_in

ACROSS, DOWN = np.meshgrid(np.linspace(0, 1, 260), np.linspace(0, 1, 260))
# (ink, from u, to u, from v, to v)
PATCHES = (('indigo', 0.13, 0.36, 0.16, 0.42), ('rust_cloth', 0.56, 0.84, 0.44, 0.74))


def spread_out(size, spots):
    """Each pixel's (u, v) and whether we see the cloth's back there, from where every spot of it is."""
    width, height = size
    x, y = np.moveaxis(spots, -1, 0)
    turned = np.gradient(x, axis=1) * np.gradient(y, axis=0) - np.gradient(y, axis=1) * np.gradient(x, axis=0) < 0
    column, row = x.round().astype(int), y.round().astype(int)
    seen = (column >= 0) & (column < width) & (row >= 0) & (row < height)
    out = np.full((height, width, 3), np.nan)
    out[row[seen], column[seen]] = np.dstack([ACROSS, DOWN, turned])[seen]

    return np.moveaxis(out, -1, 0)


def tarp(size, spots, seed, folds=3.4, base=0.6):
    """The sheet with its long folds, its hem and its patches."""
    across, down, back = spread_out(size, spots)
    fold = np.sin((across * folds + 0.16 * down + seed * 0.3) * 2 * np.pi)
    light = base + np.where(fold > 0.35, 0.17, np.where(fold < -0.5, -0.2, 0)) * (0.5 + 0.5 * down) - (across - 0.4) * 0.12
    light = light + grain(*size, (5, 4), seed, 0.05)
    light = np.where(down < 0.05, light + 0.14, np.where(back > 0, light - 0.26, light))
    out = put(blank(*size), np.clip(light, 0.16, 0.96), 'tarp')
    for ink, left, right, top, foot in PATCHES:
        sewn(out, (across > left) & (across < right) & (down > top) & (down < foot) & ~(back > 0), ink)

    edge = solid_in(out) & beside(~np.pad(solid_in(out), 1))[1:-1, 1:-1]
    out.light[edge] = 0.0

    return out


def sewn(out, mine, ink):
    """A patch of duller cloth, the folds running on through it, its stitches showing."""
    out.ink[mine] = ink
    out.light[mine] = np.clip(out.light[mine] - 0.2, 0.16, 0.5)
    y, x = np.nonzero(mine & beside(solid_in(out) & ~mine))
    stitch = (x + y) % 3 == 0
    out.ink[y[stitch], x[stitch]], out.light[y[stitch], x[stitch]] = 'rope', 0.86


def frame_of(width, height, drop=9):
    """Two stakes, the left one higher, and a pole tied across them for the cloth to hang on."""
    out = blank(width, height)
    put(out, upright(bamboo, 5, height, 2, base=0.52), 'bamboo', 1, 0)
    put(out, upright(bamboo, 5, height - drop, 3, base=0.52), 'bamboo', width - 6, drop)
    pole = slid(put(blank(width, 5), bamboo(width, 5, 8, base=0.66), 'bamboo'), drop)
    lay(out, pole, 0, 2)
    knot(out, 1, 2)

    return knot(out, width - 6, drop + 1)


def stores(out):
    """What is kept under the cloth: a crate and a mat, dark but for the edge the light finds."""
    put(out, stone(37, 30, 4, base=0.1, wear=0), 'rust_cloth', 5, 11)
    put(out, stone(22, 4, 5, base=0.5, wear=0), 'straw', 5, 37)

    return shaded(lay(out, crate(18, 15, 6, slats=3), 24, 26), (5, 11, 42, 38), 0.2)


def lean_to():
    """A patched tarp down to the roof on our side: whoever sits behind it sees us first."""
    out = stores(frame_of(46, 41))
    sag = 1.8 * np.abs(np.sin(ACROSS * 4 * np.pi))
    hem = 36 + 1.4 * np.sin(ACROSS * 6.5 * np.pi + 1) - 1.6 * np.sin(np.clip(ACROSS * 2.4 - 1.2, 0, 1) * np.pi)
    top = 4 + ACROSS * 9 + sag * 0.8
    x = 3 + ACROSS * 39 + np.sin(DOWN * np.pi) * (0.5 - ACROSS) * -2
    lay(out, tarp((46, 41), np.dstack([x, top + (hem - top) * DOWN]), 2))
    for i in range(5):
        knotted = 3 + round(i * 9.6), 3 + round(i * 2.2)
        out.light[knotted[1]:knotted[1] + 3, knotted[0]], out.ink[knotted[1]:knotted[1] + 3, knotted[0]] = (0.4, 0.9, 0.6), 'rope'

    return out


def lean_to_bare():
    """The frame once the tarp is off: the crate and a mat, a gourd left behind."""
    out = frame_of(46, 41)
    lay(out, crate(18, 15, 6, slats=3), 24, 26)
    put(out, stone(22, 4, 5, base=0.55, wear=0), 'straw', 5, 37)

    return lay(out, jar([1.5, 2, 1.5, 2.5, 3, 2, 3, 4, 4.5, 4.5, 4], 3, gloss=0.3), 9, 28)


# the cloth's upper and lower edge at each moment of its flight, five points along each
FLIGHT = (
    (((4, 20), (14, 7), (27, 3), (40, 6), (50, 15)), ((8, 42), (18, 38), (29, 33), (42, 31), (52, 33))),
    (((5, 21), (15, 7), (29, 4), (43, 9), (52, 23)), ((12, 37), (21, 29), (31, 25), (41, 29), (50, 40))),
    (((14, 12), (24, 5), (35, 8), (45, 5), (53, 10)), ((12, 27), (24, 25), (35, 31), (45, 26), (52, 24))),
)
FLYING = (56, 45)


def tarp_flying():
    """The lean-to's cloth thrown off: up over the frame, arched on the wind, gone. Its foot curls back."""
    frames = []
    for i, (top, foot) in enumerate(FLIGHT):
        reach = np.where(DOWN < 0.88, DOWN / 0.88, 1 - (DOWN - 0.88) * 1.3)
        swell = np.sin(reach * np.pi)[..., None] * np.array([(2, 0), (0, -1.5), (1.5, 1)][i])
        first, last = along(top, ACROSS), along(foot, ACROSS)
        curl = np.dstack([np.sin(reach * 6.6 + i) * 1.8, np.zeros_like(reach)])
        frames.append(tarp(FLYING, first + (last - first) * reach[..., None] + swell + curl, 2 + i, base=0.6))

    return frames
