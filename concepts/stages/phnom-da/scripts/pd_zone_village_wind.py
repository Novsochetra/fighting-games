"""What the storm moves on the village's houses, in frames that lie over the still pictures: the
awning's cloth, the long straws of the roof's eave with the gourds that hang there, the pumpkin vine
on the headman's tiles, the hearth's smoke torn off the ridge."""
import numpy as np

from pd_zone_village_market import CLOTH_PALE, CLOTH_RED
from pd_zone_village_matter import INK, STRAW, blank, box, glow_on, lay, letters
from pd_zone_village_plants import GOURD, GOURD_INKS, vine

FRAMES = 4
BAY = 16
TUCKED = 3
FOLD = (4, 4, 3, 3, 2, 3, 3, 4, 3, 2, 2, 3, 2, 2, 1, 1)


def awning_cloth(frame, width=82, drop=17):
    """The striped cloth, its scallops lifted one after another by the wind that runs along them."""
    canvas = blank(width, drop)
    turn = 2 * np.pi * frame / FRAMES
    for x in range(1, width - 1):
        across = (x - 1) % BAY
        wave = np.sin(2 * np.pi * x / 40 - turn)
        belly = 3.4 * np.sin(np.pi * (across + 0.5) / BAY)
        hang = 10 + round(belly + 1.7 * wave) - (1 if across in (0, BAY - 1) else 0)
        ramp = CLOTH_RED if (x - 1) // BAY % 2 == 0 else CLOTH_PALE
        # the folds lean to the right with the hem, a row for a row
        for y in range(hang):
            shift = round((1.2 + wave) * (y / hang) ** 2 * 1.6)
            fold = FOLD[(across - shift) % BAY] - (x > width * 0.66)
            level = fold - (y < 2) - (y > hang - 3) + (1 if wave > 0.7 and y > 5 else 0)
            level -= 1 if (x * 5 + y * 3) % 17 == 0 else 0
            canvas[y, x] = (*ramp[max(0, min(4, level))], 255)
        canvas[hang, x] = (*INK, 255)
    box(canvas, 0, 0, 1, 9, INK)
    box(canvas, width - 1, 0, width, 9, INK)

    # its first rows are behind the boards it hangs from
    return glow_on(canvas, (16, 30), 30, 0.45)[TUCKED:]


def eave_straws(frame, spans, width=192):
    """The straws that hang longer than the rest under a combed eave (`spans`: from, to, the row they
    start on), each bent right by as much as it is long, and two gourds on their stalks."""
    canvas = blank(width, 26)
    rng = np.random.default_rng(88)
    push = (0, 1, 2, 1)[frame]
    for left, right, top in spans:
        x = left
        while x < right:
            long, own = int(rng.integers(3, 8)), int(rng.integers(0, 2))
            level = int(rng.integers(4, 8))
            for y in range(long):
                bend = round((push + own * 0.6) * (y / 6) ** 1.4)
                canvas[top + y, min(width - 1, x + bend)] = (*STRAW[max(1, level - y // 3)], 255)
            x += int(rng.integers(3, 9))

    return canvas


def roof_gourds(frame):
    """The gourds of the long roof's vine and the leaves about them, swinging a pixel each way."""
    canvas = blank(34, 26)
    swing = (0, 1, 1, 0)[frame]
    vine(canvas, [(24 + swing, 10), (28, 14 + swing), (20 + swing, 6)], np.random.default_rng(5))
    for x, y in ((6 + swing, 2), (23 + (1 - swing), 9)):
        lay(canvas, letters(GOURD, GOURD_INKS), x, y)

    return canvas


STEPS = 8
# lit crowns, body, belly: it shows on the bright cloud as well as on the dark
SMOKE = [((182, 194, 196), 164), ((142, 156, 162), 146), ((90, 106, 114), 128)]
CELLS = 8


def drifting(grid, along, across):
    """Soft noise that comes round again every `CELLS` cells along the way the smoke goes."""
    u0, v0 = np.floor(along).astype(int), np.floor(across).astype(int)
    fu, fv = along - u0, across - v0
    fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)

    def at(du, dv):
        return grid[(u0 + du) % CELLS, (v0 + dv) % grid.shape[1]]

    return (at(0, 0) * (1 - fu) + at(1, 0) * fu) * (1 - fv) + (at(0, 1) * (1 - fu) + at(1, 1) * fu) * fv


def smoke(frame, width=82, height=46):
    """Smoke off the ridge at (8, height): it climbs a hand's breadth, then the storm lays it over to
    the right, tears it into rags and beats it thin. Its noise runs on along its way without a jump."""
    grid = np.random.default_rng(19).random((CELLS, 9))
    ys, xs = np.mgrid[:height, :width].astype(float)
    share = np.clip((xs - 4) / 75, 0.0001, 1) ** 0.6
    middle = height + 1 - 31 * share ** 0.72 + 2.5 * np.sin(share * 8 - 2 * np.pi * frame / STEPS)
    size = 4.4 + 10.5 * share
    off = (ys - middle) / size
    along = share * 11 - CELLS * frame / STEPS
    rags = 0.6 * drifting(grid, along, off * 1.4 + 4) + 0.4 * drifting(grid, along * 2, off * 2.8 + 2)
    thick = (1 - np.abs(off) ** 1.6) * (1.12 - 0.62 * share - 0.5 * share ** 5) * (0.1 + 1.6 * np.maximum(rags, 0.62 - 1.4 * share))
    thick[(xs < 4) | (np.abs(off) > 1)] = 0
    light = 2.1 * (rags - 0.5) - 0.75 * off
    canvas = blank(width, height)
    for shown, (colour, alpha) in zip((light > 0.34, np.abs(light - 0.09) <= 0.25, light < -0.16), SMOKE):
        canvas[(thick > 0.3) & shown] = (*colour, alpha)
        canvas[(thick > 0.17) & (thick <= 0.3) & shown] = (*colour, alpha // 2)

    return canvas


EAVE = ((3, 158, 0),)
WIND = {
    **{f'awning-{i}': (lambda frame=i: awning_cloth(frame)) for i in range(FRAMES)},
    **{f'eave-straws-{i}': (lambda frame=i: eave_straws(frame, EAVE)) for i in range(3)},
    **{f'roof-gourds-{i}': (lambda frame=i: roof_gourds(frame)) for i in range(2)},
    **{f'hearth-smoke-{i}': (lambda frame=i: smoke(frame)) for i in range(STEPS)},
}
