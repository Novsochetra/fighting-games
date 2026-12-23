"""The lotus beds on the near water before the road (`fx/moat-bed-<name>-0..3`): pads that rock and stems
that nod, every one on a beat of its own, their feet broken by the ripple."""
from PIL import Image

from bm_art import onto, palette_of
from bm_scene_causeway_lotus import pad, part

FRAMES = 4
# how a stem's head goes to and fro, and a pad up and down, over the four frames
NOD, ROCK = (0, 1, 0, -1), (0, 0, 1, 1)

# each: size, then (part or a pad's width, left, how far its foot is over the bed's, its beat)
BEDS = {
    'great': ((74, 42), (17, 0, 4, 0), (21, 44, 6, 2), ('tall', 8, 5, 1), ('spear', 26, 6, 3), ('cup', 36, 2, 2),
              (15, 58, 1, 1), (19, 20, 0, 3), ('open', 50, 5, 0)),
    'low': ((58, 19), (15, 0, 3, 1), (19, 34, 5, 0), ('flower', 14, 3, 2), (17, 22, 0, 3), (11, 47, 1, 2)),
    'stems': ((44, 38), (17, 2, 1, 0), ('wide', 0, 5, 1), ('seed', 20, 3, 3), ('bud', 30, 2, 0), (15, 26, 0, 2)),
    'pads': ((52, 9), (13, 0, 3, 0), (19, 12, 0, 2), (11, 34, 3, 1), (13, 39, 0, 3)),
}


def bed(name, frame):
    (width, height), *items = BEDS[name]
    out = Image.new('RGBA', (width, height))
    for what, left, over, beat in items:
        step = (frame + beat) % FRAMES
        if isinstance(what, int):
            leaf = pad(what)
            out.alpha_composite(leaf, (left, height - over - leaf.height - 1 + ROCK[step]))
        else:
            stem = nodding(part(what, 0.6), NOD[step])
            out.alpha_composite(stem, (left, height - over - stem.height))

    return onto(out, palette_of([out], 16))


def nodding(stem, by):
    """The stem with its head pushed `by` a pixel, its foot still."""
    out = Image.new('RGBA', (stem.width + 2, stem.height))
    neck = max(3, stem.height * 2 // 3)
    out.paste(stem.crop((0, 0, stem.width, neck)), (1 + by, 0))
    out.paste(stem.crop((0, neck, stem.width, stem.height)), (1, neck))

    return out
