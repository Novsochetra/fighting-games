"""Great blocks of the heap set down by hand, each at its own angle, with nothing round them but air: what
stands up out of the bowl, what the hoist's foot is jammed between, what a lintel lies on."""
import numpy as np
from PIL import Image

from bm_art import outlined, without_specks
from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_heap_faces import planes
from bm_kit_heap_light import moss_caps, shaded
from bm_kit_heap_pack import Field
from bm_kit_heap_shapes import block
from bm_kit_matter import calmed, paint
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_marks import carved, dressed

FACE = dict(base=2.7, own=0.25, round=0.25, rough=0.12, fine=0, edge=2.4, low=0.9, gap=0, sunk=0.4)
AIR = 24


def pile(size, stones, seed, looks=None, petals=(), base=None, moss=0.3, odd=(), colours=BLUES, worn=5):
    """`stones`: (column, row, wide, tall, angle), the hindmost first. `looks` are the great ones' own marks by
    their place in that list (bm_scene_sanctuary_marks.py), `petals` the places of those that wear a carved band and
    `odd` of those of another stone. `worn`: how much of a big one's corners is gone, at most."""
    width, height = size
    looks = looks or {}
    field = Field((width + 2 * AIR, height + 2 * AIR))
    random = np.random.default_rng(seed)
    for i, (column, row, wide, tall, angle) in enumerate(stones):
        kind = 'great' if i in looks else 'petals' if i in petals else ''
        field.put(block(wide, tall, angle, random, worn if min(wide, tall) > 9 else min(worn, 2)), (row + AIR, column + AIR), kind)

    spec = {**FACE, 'base': FACE['base'] if base is None else base}
    tones = shaded(field, spec, seed + 9) + planes(field.labels, field.count, seed + 40) * 0.7
    # a line of shade where one stone lies on another
    tones = np.where((field.deep < 1.05) & (field.lit < 0.1), np.minimum(tones, 0.9), tones)
    tones = dressed(calmed(tones), field, looks, seed + 14)
    tones = carved(tones, field, {i: (stones[i][0] + AIR, stones[i][1] + AIR, stones[i][4]) for i in petals})
    tones = np.where(field.labels >= 0, tones, np.nan)
    out = coloured(field, tones, odd, colours)
    out.alpha_composite(Image.fromarray(paint(np.where(field.labels >= 0, moss_caps(field, moss, seed + 5), np.nan), MOSS['heap'])))
    out = out.crop((AIR, AIR, AIR + width, AIR + height))

    return outlined(without_specks(out, 5), OUTLINE['heap'])


def coloured(field, tones, odd, colours):
    out = paint(tones, STONE['heap'])
    if odd:
        mine = np.isin(field.labels, odd)
        out[mine] = paint(tones, colours)[mine]

    return Image.fromarray(out)
