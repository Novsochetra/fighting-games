"""The inside of the drain's mouth in the collapse: old lime plaster in flat tones with hard edges, small brick
where it has come off, a fan of soot over the lamp somebody left there, and the line the flood stood to."""
import numpy as np

from pd_kit_matter import noise, ramp
from pd_zone_terraces_wall import GROUND, shifted, small_matter

PLASTER = ramp('#4b4035', '#6d5d4a', '#8f7c60', '#ad9874', '#c6b189', '#d9c69e')
LAMPLIT = ramp('#5a3d28', '#8a5f38', '#b5824c', '#d3a263', '#e8be7e', '#f4d69c')
BARE = ramp('#3a211c', '#5b3127', '#7a4231', '#94573d', '#ab6c4a', '#bf835c')
SLIME = ramp('#2f3425', '#454c31', '#5f6540')
# where the lamp's flame is, and the two places the plaster has come off: [x, rise, half across, half up]
FLAME = (460, 9)
FALLEN = ((482, 25, 8, 6), (464, 31, 5, 3))


def field_of(wall, lattice, seed):
    return noise((max(wall.width, 32), max(wall.height, 32)), lattice, seed)[:wall.height, :wall.width]


def sooted(wall, up, wander):
    """Two flat steps of dark, narrow over the flame and wide under the crown, blown a little to the right."""
    rise = up - FLAME[1] - 7
    off = np.abs(wall.x - FLAME[0] - rise * 0.16) - wander * 1.6

    return np.where(rise < 0, 0, (off < 1.6 + rise * 0.3) * 1.5 + (off < 3.4 + rise * 0.52) * 0.9)


def fallen_plaster(up, wall, wander):
    gone = np.zeros(wall.solid.shape, bool)
    for x, rise, wide, tall in FALLEN:
        gone |= ((wall.x - x) / wide) ** 2 + ((up - rise) / tall) ** 2 < 1 + wander * 0.5

    return gone


def plastered(wall, inside):
    """`inside(by)` is the mouth, `by` pixels wider all round. Deep in the ring's shade on its left and at its
    crown, in the day on its right; what the lamp reaches is of another, warmer ramp, step for step."""
    mouth, up = inside(0), GROUND - wall.row - 0.5
    wander = field_of(wall, (7, 5), 71)
    near = np.hypot(wall.x - FLAME[0], (up - FLAME[1]) * 1.05) + wander * 3.5
    shade = 1.0 * ~inside(-3) + 0.8 * ~inside(-7) + 0.6 * (wall.x > 484) * (up < 22)
    tones = 2.4 + wander * 0.8 - shade - sooted(wall, up, wander) + (near < 12) * 0.8 + (near < 20) * 0.6
    lit = near < 27
    wall.lay(mouth, tones, PLASTER)
    wall.lay(mouth & lit, tones, LAMPLIT)
    laid_open(wall, mouth, fallen_plaster(up, wall, wander), shade, lit)
    flooded(wall, mouth, up, wander)

    return wall


def laid_open(wall, mouth, gone, shade, lit):
    """Small brick in the hole, the plaster's own thickness in shade over it and pale under it."""
    hole = mouth & gone
    place = wall.row % 128, (wall.x + 7560) % 384
    light = small_matter(9)['tile'][place].astype(float) @ np.array([0.3, 0.59, 0.11])
    tones = (light - 42) / 17 - shade * 0.7 + lit * 0.7
    wall.lay(hole, tones, BARE)
    wall.lay(hole & ~shifted(hole, (1, 0)), np.full(hole.shape, 0.0), BARE)
    rim = mouth & ~hole & (shifted(hole, (1, 0)) | shifted(hole, (0, 1)))
    wall.lay(rim, np.full(hole.shape, 4.0), PLASTER)


def flooded(wall, mouth, up, wander):
    """Under the last tide's line the plaster is dark, green at its foot; the line itself a thin pale crust."""
    line = 6 + np.round(field_of(wall, (11, 40), 12) * 1.4)
    wet = mouth & (up < line) & (up > 0)
    wall.darken(wet, 0.34, (58, 52, 38))
    wall.lay(wet & (wander + (4 - up) / 5 > 0.35), 1.6 + wander, SLIME)
    crust = mouth & (up >= line) & (up < line + 1) & (wander > -0.35)
    wall.darken(crust, 0.4, (222, 210, 172))
