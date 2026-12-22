"""The Brick Terraces: old orange brick, calmed by rain, under grey-buff paving with moss in its
joints. The wall's courses are 6, 5 and 5 rows from a cell's own first row, so the brick ends of a
side run on from the wall's bricks."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay, stacked
from pd_kit_bricks import brick_parts
from pd_kit_fringe import brick_teeth
from pd_kit_grass import shadow_under, tufts
from pd_kit_masonry import courses, cut_up, pieces_field
from pd_kit_matter import calmed, paint, ramp, shaded
from pd_kit_roots import creepers, threads
from pd_kit_strewn import flecks, recoloured

BRICK = ramp('#331a16', '#53271d', '#713526', '#8e4630', '#a7583a', '#bd6e4a', '#d18d64')
PALE = ramp('#36211b', '#583226', '#784633', '#965b42', '#ae7152', '#c48a69', '#d8a884')
PAVING = ramp('#3d3a34', '#625d51', '#837b69', '#a09680', '#bab097', '#d4cbae', '#eae3c8')
MOSS = ramp('#262c16', '#3e4620', '#586029', '#747a36', '#92954a', '#b0ae62')
SHADE = (40, 22, 22)
TALLS = (6, 5, 5)

FILL = dict(base=3.1, joint=0.5, joint_tone=1.0, round=0.35, own=0.5, rough=0.5, broad=0.4, edge=0.6, faint=0.3, patch=(48, 32))
SLAB = dict(base=3.7, joint=0.5, joint_tone=0.8, round=0.3, own=0.25, rough=0.5, broad=0.2, edge=0.9)
SPEC = dict(seed=72, light=(255, 206, 150), glow=26)
SPRIG = dict(blades=(3, 6), tall=(3, 6), spread=2.2, tip=4.6, root=1)


def paving(width, seed, ends=''):
    """One row of slabs, seven rows tall, worn at their upper corners."""
    random = np.random.default_rng(seed)
    sizes = (11, 19) if width > CELL else ((16, 16) if ends == 'lr' else (7, 9))
    boxes, left = [], 0
    for wide in cut_up(width, sizes, random):
        boxes.append((left, 0, wide, 7))
        left += wide
    tones = np.full((32, width), np.nan)
    tones[WALK:WALK + 7] = shaded(pieces_field((width, 7), boxes, random, 0.3), SLAB)
    tones[WALK:WALK + 6] += np.array([1.4, 0.8, 0.3, 0, -0.3, -0.8])[:, None]
    top = tones[WALK]
    tones[WALK] = np.where(top > 2, np.maximum(top, 5.2), top)

    return tones


def moss(width, seed, spots):
    """Moss that crept out of the joints: each patch (its middle, half its width, how far it hangs)
    is low on the slab's edge and hangs over it in a few locks of its own."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    for middle, half, hangs in spots:
        for x in range(max(0, middle - half), min(width, middle + half + 1)):
            near = 1 - abs(x - middle) / (half + 1)
            lock = random.choice((0, 0, 1, 1, 2, 3))
            top = WALK - int(near > 0.6 and random.random() < 0.5)
            foot = WALK + 1 + round(near ** 0.7 * hangs + lock * near)
            rows = np.arange(top, foot)
            out[rows, x] = 4.4 - (rows - rows[0]) * 3.2 / max(4, len(rows)) + random.normal(0, 0.35, len(rows))

    return out


def top(width, seed, ends='', patches=(), sprigs=()):
    slabs = paint(calmed(paving(width, seed, ends)), PAVING)
    if 'l' in ends:
        slabs[WALK, :1] = 0
    if 'r' in ends:
        slabs[WALK, -1:] = 0

    green = tufts(moss(width, seed + 1, patches), SPRIG, seed + 3, not ends, sprigs)

    return shadow_under(lay(slabs, paint(green, MOSS)), SHADE, (150, 80))


def fringe():
    field = courses((SCREEN, 26), (5, 6, 5, 5, 5), (6, 11), 27, start=0)
    tones = brick_teeth(field, dict(FILL, seed=6, outline=0.5, fall=1.3, shade=0.35, lit=0.8, least=6,
                                    blunt=1.7,
                                    teeth=[(28, (19, 27), (9, 15)), (28, (12, 18), (7, 11)), (21, (9, 12), (5, 8))]))
    roots = threads(tones, dict(apart=17, long=(3, 9), tone=3.0, fades=1.6), 4)

    vines = creepers((SCREEN, 26), dict(tone=4.2, at=((22, 17), (27, 11), (98, 24), (141, 13), (190, 20), (196, 13), (268, 10), (331, 22), (337, 14))), 9)

    return stacked(paint(roots, MOSS), paint(calmed(tones), BRICK), paint(vines, MOSS))


def kit():
    field = courses((SCREEN, 128), TALLS, (10, 15), 14, start=8)
    tones = calmed(shaded(field, FILL))
    fill = recoloured(paint(tones, BRICK), field, PALE, tones, 0.22, 5)
    fill = lay(fill, paint(flecks((SCREEN, 128), dict(count=60, long=(1, 4), slope=0.3, tones=(1, 2, 2)), 8), MOSS))
    tops = dict(
        run=top(64, 81, '', ((12, 8, 4), (18, 4, 6), (36, 2, 2), (55, 5, 3)), (8, 57)),
        left=top(CELL, 82, 'l', ((12, 3, 3),)), right=top(CELL, 83, 'r', ((13, 3, 6),), (10,)),
        one=top(CELL, 84, 'lr', ((4, 3, 4),), (5,)),
    )

    return dict(brick_parts(FILL, BRICK, SHADE, SPEC, tops, TALLS), fill=fill, fringe=fringe())
