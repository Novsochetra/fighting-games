"""The leaf-edged gable stones of the temple: one flat slab, one border of flames, one rosette. Told by its
three corners, so the same stone stands, leans, lies broken or is only its own tip."""
import numpy as np

from bm_props_carve import filled, nearest
from bm_props_flames import CROWNS, border, stamped
from bm_props_matter import cleared_at, drawn, lay, put
from bm_props_shapes import grain
from bm_props_worn import beside, solid_in, uncrumbed

FIELD_LIGHT = 0.5
# four broad petals set cornerwise, two tones off the stone they are cut in at the most: with more of them, or
# paler, it is a snowflake
LOTUS = ('..hhh...hho..', '.hhooo.hooom.', 'hhooooshoooom', 'hooooosooooom', 'hoooooshooomm', '.sooohhhooms.', '..ssshomsss..', '.hhoooomooms.',
         'hoooooshoommm', 'hooooosooommm', 'hoooomsoommmd', '.oomm...ommd.', '..mm.....dd..')
LOTUS_TONES = dict(h=0.25, o=0.15, m=0.07, d=0.0, s=-0.17)


def rosette(out, middle, ink):
    lotus = drawn(LOTUS, {letter: (ink, FIELD_LIGHT + light) for letter, light in LOTUS_TONES.items()})

    return lay(out, lotus, round(middle[0]) - 6, round(middle[1]) - 6)


def moulded(out, points, ink, thick=3.4):
    """The raised band between the flames and the field: lit where it looks up or left."""
    far, side = nearest(np.asarray(points, float), (out.width, out.height))
    light = np.clip(0.66 + side * 0.28, 0.26, 0.96)

    return put(out, np.where(far < thick / 2, light, np.where(far < thick / 2 + 0.8, 0.26, np.nan)), ink)


def gable_slab(out, left, tip, right, ink='stone', leaves=(5, 5), flower=0.62, seed=3):
    """A solid gable between its two feet and its tip."""
    left, tip, right = (np.asarray(point, float) for point in (left, tip, right))
    middle, foot = (left + tip + right) / 3, (left + right) / 2
    border(out, right, tip, middle, leaves[1], ink)
    border(out, left, tip, middle, leaves[0], ink)
    stamped(out, CROWNS, tip - foot, tip, ink)
    filled(out, [left, tip, right], FIELD_LIGHT + grain(out.width, out.height, (9, 5), seed, 0.08), ink)
    moulded(out, [left, tip, right], ink)
    moulded(out, [left, right], ink, 4.4)
    if flower:
        rosette(out, tip + (foot - tip) * flower, ink)

    return out


def split(out, x, slope, drop):
    """Cracked through from the top down: what is right of the crack has slid `drop` lower."""
    rows, columns = np.mgrid[0:out.height, 0:out.width]
    line = x + rows * slope + np.sin(rows * 0.9) * 1.3
    after = columns > line
    for values, empty in ((out.light, np.nan), (out.ink, '')):
        moved = np.full_like(values, empty)
        moved[drop:] = np.where(after, values, moved)[:-drop]
        values[:] = np.where(after, moved, values)

    crack = np.abs(columns - line - 0.5) < 1
    solid = solid_in(out)
    out.light[crack & solid] = 0.0
    lip = solid & beside(crack) & ~crack & (columns < line)
    out.light[lip] = np.clip(out.light[lip] + 0.2, 0.3, 1)

    return uncrumbed(cleared_at(out, crack & (rows < 6)))
