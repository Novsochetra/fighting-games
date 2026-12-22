"""The old sluice's own tile kit, `pd-sluice`: thin old bricks, dark with a thousand rains, a few laid
again in clay, under a coping of worn grey sandstone that the moss has nearly eaten. The terraces'
kit is its young cousin; this one is lower, wetter and greener."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay, stacked
from pd_kit_bricks import brick_parts
from pd_kit_fringe import brick_teeth
from pd_kit_grass import shadow_under, tufts
from pd_kit_masonry import courses, cut_up, pieces_field
from pd_kit_matter import calmed, noise, paint, ramp, shaded
from pd_kit_roots import creepers, threads
from pd_kit_strewn import flecks, recoloured
from pd_kit_terrace import moss

BRICK = ramp('#2b1c1a', '#432a25', '#5b3830', '#74493b', '#8c5b48', '#a4715a', '#bd8c72')
CLAY = ramp('#2e261f', '#453a30', '#5c4f41', '#736452', '#8b7a62', '#a49173', '#bfab86')
STONE = ramp('#30342f', '#4a5048', '#667063', '#839080', '#a0ab97', '#bdc5ae', '#dadfc8')
MOSS = ramp('#232b16', '#38451f', '#50612a', '#6c7b36', '#8b9648', '#abb35e')
SHADE = (30, 24, 24)
TALLS = (4, 4, 4, 4)

FILL = dict(base=2.9, joint=0.5, joint_tone=0.9, round=0.3, own=0.6, rough=0.55, broad=0.7, edge=0.5, faint=0.2, patch=(56, 28))
SLAB = dict(base=3.6, joint=0.5, joint_tone=0.7, round=0.3, own=0.35, rough=0.7, broad=0.3, edge=0.9)
SPEC = dict(seed=141, light=(226, 226, 190), glow=22)
SPRIG = dict(blades=(3, 6), tall=(3, 7), spread=2.2, tip=4.6, root=1)


def coping(width, seed, ends=''):
    """One course of long sandstones, eight rows tall, chipped at their upper corners."""
    random = np.random.default_rng(seed)
    sizes = (14, 26) if width > CELL else ((16, 16) if ends == 'lr' else (7, 9))
    boxes, left = [], 0
    for wide in cut_up(width, sizes, random):
        boxes.append((left, 0, wide, 8))
        left += wide
    tones = np.full((32, width), np.nan)
    tones[WALK:WALK + 8] = shaded(pieces_field((width, 8), boxes, random, 0.5), SLAB)
    tones[WALK:WALK + 7] += np.array([1.3, 0.9, 0.2, 0, -0.2, -0.6, -1.1])[:, None]
    top = tones[WALK]
    tones[WALK] = np.where(top > 2, np.maximum(top, 5), top)

    return tones


def top(width, seed, ends='', patches=(), sprigs=()):
    slabs = paint(calmed(coping(width, seed, ends)), STONE)
    if 'l' in ends:
        slabs[WALK, :1] = 0
    if 'r' in ends:
        slabs[WALK, -1:] = 0
    green = tufts(moss(width, seed + 1, patches), SPRIG, seed + 3, not ends, sprigs)

    return shadow_under(lay(slabs, paint(green, MOSS)), SHADE, (150, 80))


def fringe():
    field = courses((SCREEN, 26), (4, 4, 4, 4), (6, 11), 127, start=0)
    tones = brick_teeth(field, dict(FILL, seed=16, outline=0.4, fall=1.4, shade=0.4, lit=0.8, least=5, blunt=1.7,
                                    teeth=[(34, (16, 21), (9, 15)), (28, (11, 17), (7, 11)), (21, (8, 11), (5, 8))]))
    roots = threads(tones, dict(apart=13, long=(4, 12), tone=3.0, fades=1.6), 14)
    vines = creepers((SCREEN, 26), dict(tone=4.0, at=((12, 16), (20, 23), (61, 12), (104, 22), (110, 14), (171, 19), (233, 24), (240, 12), (301, 18), (352, 23))), 19)

    return stacked(paint(roots, MOSS), paint(calmed(tones), BRICK), paint(vines, MOSS))


def grown_over(shape, tones):
    """Moss that has crept over the wall: whole in the damp joints, thinning out over the bricks,
    whose courses still show through it."""
    height, width = shape
    size = (width, height)
    patch = noise(size, (44, 26), 61) + 0.35 * noise(size, (7, 5), 62) + 0.3 * noise(size, (2, 2), 63)
    joints = tones < 1.6
    keeps = (patch > 0.95) | ((patch > 0.5) & joints)

    return paint(np.where(keeps, tones * 0.75 + 0.1 + 0.5 * noise(size, (3, 3), 64), np.nan), MOSS)


def coping_moss(seed=31):
    """Where moss holds on the long coping: a few wide cushions, small ones, bare stone between, and sprigs."""
    random = np.random.default_rng(seed)
    patches, sprigs, x = [], [], 6
    while x < SCREEN - 14:
        half = int(random.choice((3, 4, 6, 9, 13)))
        patches.append((x + half, half, int(random.integers(3, 11))))
        if random.random() < 0.55:
            sprigs.append(x + half + int(random.integers(-2, 3)))
        x += half * 2 + int(random.choice((5, 12, 22, 37)))

    return patches, sprigs


def kit():
    field = courses((SCREEN, 128), TALLS, (8, 14), 114, start=8)
    tones = calmed(shaded(field, FILL))
    fill = recoloured(paint(tones, BRICK), field, CLAY, tones, 0.2, 5)
    fill = lay(fill, grown_over((128, SCREEN), tones))
    fill = lay(fill, paint(flecks((SCREEN, 128), dict(count=50, long=(1, 4), slope=0.3, tones=(1, 2, 2)), 8), MOSS))
    tops = dict(
        run=top(64, 181, '', ((9, 7, 6), (17, 5, 9), (38, 4, 3), (55, 8, 7)), (6, 18, 53, 58)),
        left=top(CELL, 182, 'l', ((12, 3, 3),)), right=top(CELL, 183, 'r', ((12, 4, 9),), (10,)),
        one=top(CELL, 184, 'lr', ((4, 3, 4),), (5,)),
    )

    turf = top(SCREEN, 187, '', *coping_moss())

    return dict(brick_parts(FILL, BRICK, SHADE, SPEC, tops, TALLS), fill=fill, fringe=fringe(), turf=turf)
