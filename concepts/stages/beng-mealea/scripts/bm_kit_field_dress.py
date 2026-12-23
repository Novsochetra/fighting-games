"""What the zone's builder sets by hand on the Rubble Field, at uneven distances and none twice on a screen: the
litter and the moss that would come round every four blocks if the kit's walk line had them, and the timber that
closes the end of the raiders' ramp where it comes down on the stones.

    python bm_kit_field_dress.py          # into the game, dress/field-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_atlas import stacked
from bm_kit_deck import HEMP, HONEY
from bm_kit_grass import WALK
from bm_kit_matter import paint
from bm_kit_rubble import FALLEN, GREEN, WOOD
from bm_kit_rubble_green import moss_top, standing
from bm_kit_rubble_life import DRIFTS, dropped, fern
from bm_kit_rubble_roots import limb, tapered
from bm_kit_rubble_routes import barked
from bm_kit_timber import frame_of, lashing, post as upright, split
from bm_kit_timber_ends import sawn

MAT = dict(light=4.3, grain=0.55)
# a loose piece is painted on a strip as wide as this
ROOM = 17

# moss over the edge of the road: (how wide, its mats, the tufts on them)
LIPS = {
    'lip-0': (28, ((1, 27, (5, 9, 12, 7, 10, 4)),), ((5, 2), (17, 0))),
    'lip-1': (19, ((1, 18, (4, 11, 6, 8)),), ((9, 3),)),
    'lip-2': (38, ((1, 22, (6, 12, 8, 5, 9)), (24, 37, (5, 10, 4))), ((3, 5), (13, 1), (29, 2))),
}
# leaves blown together, row by row from the highest down: a digit is a step of the leaves' ramp
LITTER = {
    'leaves-0': DRIFTS[0],
    'leaves-1': ('......55........5...', '..55.4454..45..4454.', '.443443343443.433343', '43332223322333322222', '.22..22...222...22..'),
    'leaves-2': ('...5....', '.5443.5.', '44334454', '.22.223.'),
}


def grown(plan, seed):
    width, mats, stands = plan
    moss = moss_top(width, mats, MAT, seed, False)

    return stacked(paint(moss, GREEN), paint(standing(moss, mats, stands, seed), GREEN))


def ferny(kind, seed):
    """A fern in a cushion of its own moss, its root on the walk line."""
    tones = np.full((40, 48), np.nan)
    fern(tones, 24, WALK + 4, kind, 3.9)
    foot = moss_top(48, ((19, 30, (3, 5, 2)),), MAT, seed, False)
    out = np.full_like(tones, np.nan)
    out[3:3 + len(foot)] = foot[:len(out) - 3]

    return stacked(paint(out, GREEN), paint(tones, GREEN))


def litter(rows):
    tones = np.full((len(rows), max(len(row) for row in rows)), np.nan)
    dropped(tones, rows, (len(rows) - 1, 0))

    return paint(tones, FALLEN)


def thin_root():
    """A root that comes over the edge of the road and holds on to the stones under it."""
    tones = np.full((60, 40), np.nan)
    ways = (((3, 1), (11, 2), (15, 8), (13, 16), (18, 25), (17, 33)), ((14, 9), (20, 12), (25, 19), (27, 27)))
    for way, thick in zip(ways, (4.2, 2.6)):
        way = np.array(way, float)
        far = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
        at = np.arange(0, far[-1], 0.7)
        spine = np.column_stack([np.interp(at, far, way[:, i]) for i in (0, 1)])
        along = np.full((*tones.shape, 2), np.nan)
        limb(tones, spine + (4, 6), tapered(len(spine), thick, 3, 0.8), 2.4, 4, along)
        tones = np.where(np.isnan(along[..., 1]), tones, barked(tones, along))

    return paint(tones, WOOD)


def post(tall, seed, ties):
    """A post that stands on the stones by the ramp, in the moss of its foot, `ties` the rows where rope goes
    round it."""
    frame = frame_of((ROOM, ROOM * 8), seed)
    upright(frame, (2, 0, 11, tall), 3.4)
    for row in ties:
        lashing(frame, (2, row, 11, 7))

    split(frame, (6, tall - 14), 3)
    foot = moss_top(ROOM, ((1, 15, (3, 4, 2)),), MAT, seed, False)
    moss = np.full(frame.tones.shape, np.nan)
    top = tall - WALK - 1
    moss[max(0, top):top + len(foot)] = foot[max(0, -top):]
    wood = np.where(np.arange(ROOM * 8)[:, None] < tall, frame.tones, np.nan)

    return stacked(paint(wood, HONEY), paint(frame.rope, HEMP), paint(moss, GREEN))[:tall + 2]


def stacked_ends(seed):
    """Four baulks laid with their ends out, the least of them on top: what closes a crib at its foot."""
    frame, top = frame_of((ROOM, ROOM * 4), seed), 0
    for wide, tall, left in ((11, 8, 3), (13, 10, 0), (12, 9, 3), (15, 12, 0)):
        sawn(frame, (left, top, wide, tall))
        top += tall

    return paint(np.where(np.arange(ROOM * 4)[:, None] < top, frame.tones, np.nan), HONEY)


def pieces():
    made = {name: grown(plan, 70 + i) for i, (name, plan) in enumerate(LIPS.items())}
    made |= {f'fern-{kind}': ferny(kind, 80 + kind) for kind in range(4)}
    made |= {name: litter(rows) for name, rows in LITTER.items()}

    return {
        **made, 'root': thin_root(), 'baulk-ends': stacked_ends(93),
        'post-24': post(25, 92, (5,)), 'post-32': post(33, 91, (6,)), 'post-88': post(89, 90, (8, 47)),
    }


def trimmed(art):
    rows, columns = np.nonzero(art[..., 3])

    return Image.fromarray(art[rows.min():rows.max() + 1, columns.min():columns.max() + 1])


if __name__ == '__main__':
    for name, art in pieces().items():
        picture = trimmed(art)
        save(picture, f'backdrops/beng-mealea/dress/field-kit-{name}.png', 24)
        print(name, picture.size)
