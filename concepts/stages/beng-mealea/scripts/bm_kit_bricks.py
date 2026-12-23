"""A brick kit's edges: the wall's own courses, their ends in and out as the bond has them, so an
edge is the wall's bricks and never a frame round them."""
import numpy as np

from bm_kit_atlas import CELL, HALF, WALK, beside, lay
from bm_kit_edges import OUTLINE
from bm_kit_masonry import cut_up, pieces_field
from bm_kit_matter import paint, shaded
from bm_kit_parts import inner, side_shade, under_shade


def brick_ends(stone, talls, seed, which):
    """One cell of edge: a brick end a course, a long one and a short one in turn, one worn back."""
    random = np.random.default_rng(seed)
    boxes, top, turn = [], 0, int(random.integers(0, 2))
    for tall in talls:
        deep = int(random.integers(10, 13)) if (len(boxes) + turn) % 2 else int(random.integers(5, 8))
        boxes.append((0 if which == 'l' else CELL - deep, top, deep, tall))
        top += tall

    lone = pieces_field((CELL, CELL), boxes, random, 0.2)
    light = 0.9 if which == 'l' else -1.1
    tones = shaded(lone, {**stone, 'base': stone['base'] + light, 'broad': 0, 'faint': 1, 'edge': 0.8})
    tones[lone['gap'] == 0] = stone['joint_tone']
    cover = np.zeros((CELL, CELL), bool)
    for left, first, wide, tall in boxes:
        cover[first:first + tall, left:left + wide] = True
        worn = int(random.random() < 0.3)
        rim = left + worn if which == 'l' else left + wide - 1 - worn
        cover[first:first + tall, left if which == 'l' else left + wide - 1] = worn == 0
        tones[first:first + tall - 1, rim] = 5.4 if which == 'l' else OUTLINE
        # the corner of each brick is worn off, so the edge is never a ruled line
        cover[first + tall - 1, 0 if which == 'l' else CELL - 1] = False

    return np.where(cover, tones, np.nan)


def edge(stone, colours, shade, spec, seed, which):
    return lay(side_shade(which, shade, spec), paint(brick_ends(stone, spec['talls'], seed, which), colours))


def footing(width, stone, colours, shade, seed, tall=6):
    """The last course over the air, in shade, some of its bricks slipped down a row less."""
    random = np.random.default_rng(seed)
    boxes, left = [], 0
    for wide in cut_up(width, (7, 13) if width > CELL else (6, 10), random):
        boxes.append((left, CELL - tall, wide, tall + 1))
        left += wide

    tones = shaded(pieces_field((width, CELL * 2), boxes, random, 0.2), {**stone, 'base': stone['base'] - 1.1, 'broad': 0})[:CELL]
    tones[:CELL - tall] = np.nan
    for left, _, wide, _ in boxes:
        tones[CELL - int(random.integers(0, 2)):, left:left + wide] = np.nan

    return lay(under_shade(shade, width), paint(tones, colours))


def half(width, stone, colours, tops, key, seed):
    art = footing(width, stone, colours, (0, 0, 0), seed)[HALF:]
    out = np.zeros((CELL, width, 4), np.uint8)
    out[:HALF] = lay(art, tops[key][WALK:WALK + HALF])
    out[0:HALF][out[0:HALF][..., 3] < 255] = 0
    if key in ('left', 'one'):
        out[HALF - 1, :2] = 0

    if key in ('right', 'one'):
        out[HALF - 1, -2:] = 0

    return out


def brick_parts(stone, colours, shade, spec, tops, talls):
    own = {**spec, 'talls': talls}
    cell = lambda seed, which: edge(stone, colours, shade, own, spec['seed'] + seed, which)
    solid = {**stone, 'under': 1.1, 'wide': (6, 10)}
    feet = {key: footing(tops[key].shape[1], stone, colours, shade, spec['seed'] + i) for i, key in enumerate(('run', 'left', 'right'))}

    return dict(
        tops=tops, sides=dict(l=np.concatenate([cell(1, 'l'), cell(2, 'l')]), r=np.concatenate([cell(3, 'r'), cell(5, 'r')])),
        corners=dict(l=cell(6, 'l'), r=cell(7, 'r'), bl=cell(8, 'l'), br=cell(9, 'r')),
        feet=feet, inner=inner(solid, colours, shade, spec, None), post=beside(cell(1, 'l'), cell(3, 'r')),
        treads={key: half(tops[key].shape[1], stone, colours, tops, key, spec['seed'] + 30 + i) for i, key in enumerate(tops)},
        round=dict(top=(1,), foot=(2, 1)),
    )
