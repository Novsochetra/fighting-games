"""The Laterite Cut's jar shelf drawn in code: a slab of stone grown out of an uncut stub and propped by a
timber. Its columns are offsets in the zone."""
import numpy as np

from pd_dress_hill_tone import BARK
from pd_hill_kit import picture_of
from pd_zone_cut_ground import fringe_run, ground, over, top_run
from pd_zone_cut_wood import lashing, pole

# the shelf: its walk line, the columns it spans, the stub it stands on and the bench under it
WALK, LEFT, RIGHT, BENCH = 72, 156, 240, 120
STUB = (224, 240, 105)
TOP = WALK - 16
UNDER = np.array((46, 22, 40), float)


def thickness(x):
    """Thin at its tip, thickest where it leaves the stub."""
    return round(np.interp(x, (LEFT + 2, 196, 214, STUB[0]), (6, 13, 19, 24)))


def slab_mask():
    rows = np.arange(TOP, BENCH + 1)[:, None]
    columns = np.arange(LEFT, RIGHT)[None]
    feet = np.array([WALK + thickness(x) if x < STUB[0] else STUB[2] for x in range(LEFT, RIGHT)])[None]
    mask = (rows >= WALK) & (rows < feet)
    tip = columns - (LEFT + 2)
    mask &= ~((tip < 3) & ((rows - WALK < 3 - tip) | (feet - rows <= 3 - tip)))
    mask &= columns >= LEFT + 2
    ragged = np.repeat(np.random.default_rng(3).integers(0, 3, 20), 4)[:rows.shape[0]][:, None]
    mask &= ~((columns >= RIGHT - ragged) & (rows > WALK + 1))

    return mask, feet[0]


def shelf_body():
    mask, feet = slab_mask()
    body = ground(LEFT, RIGHT, TOP, BENCH + 1, shade=False)
    body[~mask] = 0
    for i, foot in enumerate(feet):
        reach = min(12, foot - WALK - 3)
        for row in range(foot - reach, foot):
            share = (row - foot + reach + 1) / reach * 0.62
            body[row - TOP, i, :3] = body[row - TOP, i, :3] * (1 - share) + UNDER * share

    return body, mask, feet


def lit_ends(body, mask):
    """The tip's end and the stub's side lit from the left; the stub dark on its right."""
    edge = mask & ~np.roll(mask, 1, axis=1)
    body[edge, :3] = body[edge, :3] * 1.3 + 10
    away = mask & ~np.roll(mask, -1, axis=1)
    body[away, :3] *= 0.55

    return body


def with_teeth(body, feet):
    """The kit's own teeth under the shelf, short at the tip, none over the stub."""
    teeth = fringe_run(LEFT, RIGHT)
    for i, foot in enumerate(feet):
        x = LEFT + i
        if x >= STUB[0] or x < LEFT + 3:
            continue
        reach = min(teeth.shape[0] - 5, round((x - LEFT) * 0.45))
        for down in range(reach):
            row = foot + down
            if teeth[5 + down, i, 3] and row <= BENCH:
                body[row - TOP, i] = teeth[5 + down, i]

    return body


def shadow_on_wall(body, feet):
    """Its shade on the wall behind, where nothing of it is drawn."""
    for i, foot in enumerate(feet):
        if not 194 <= LEFT + i < STUB[0]:
            continue
        for down in range(18):
            row = foot + down
            if row <= BENCH - 2 and body[row - TOP, i, 3] == 0:
                body[row - TOP, i] = (24, 12, 18, round(110 * (1 - down / 18)))

    return body


def shelf():
    """`cut-corbel`: last row on the bench; its walk line 48 over it."""
    body, mask, feet = shelf_body()
    gravel = top_run(LEFT, RIGHT)
    gravel[16:][~mask[16:32]] = 0
    gravel[:16][:, ~mask[16]] = 0
    body[:32] = over(body[:32], gravel)
    body = with_teeth(lit_ends(body, mask), feet)
    body = shadow_on_wall(body, feet)
    pole(body, (198 - LEFT, BENCH - TOP), (179 - LEFT, feet[179 - LEFT] - 2 - TOP), (5, 4), BARK, 11, 0.6)
    lashing(body, 175 - LEFT, 184 - LEFT, feet[179 - LEFT] - 4 - TOP, 2)

    return picture_of(body)


def props():
    return {'cut-corbel': shelf()}
