"""What breaks (`assets/sprites/lake/`), whole and then broken, each kind's two frames side by side:

    sambor-prei-kuk-breakables.png   12 frames of 48 x 34, feet at (24, 33): water jar, crate, basket of
                                     bricks, rice sacks, resin pot, gourd rack
    sambor-prei-kuk-fence.png        the raiders' palisade: shut, struck, broken down
    sambor-prei-kuk-planks.png       a loose length of the rope bridge: sound, sagging, gone

    python3 sp_breakables.py [--look]
"""
import sys
from functools import partial

from PIL import Image

import sp_art as art
from sp_basket import frames as basket_frames
from sp_dress_kit import clean, cut, folded, sized, toned, trimmed
from sp_dress_sheet import SHEETS
from sp_jars import frames as jar_frames
from sp_sacks import frames as sack_frames
from sp_zone_moat_bits import unblacked
from sp_zone_moat_palisade import frames as palisade_frames
from sp_zone_ravine_bridge import loose_length

CAMP = 'sp-breakables-camp'
FRAME = (48, 34)
KINDS = ['jar', 'crate', 'basket', 'sack', 'pot', 'gourds']
RACK = ((136, 40, 553, 393), dict(height=30)), ((40, 520, 545, 728), dict(width=38))


def rack(box, size):
    # in the Fig Ruin's green-gold it still outshone the raiders, so it is dusty; and it was black behind yellow bamboo
    image = toned(cut(CAMP, box, whole=True), sat=0.6, light=0.92, air=(164, 130, 90), share=0.3)
    picture = unblacked(trimmed(folded(clean(sized(image, **size)))))
    cell = Image.new('RGBA', FRAME)
    cell.alpha_composite(picture, ((FRAME[0] - picture.width) // 2, FRAME[1] - picture.height))

    return cell


# all but the rack are drawn, edge and shadow and all: the painted ones had no shape and went soft at this size
DRAWN = {
    'basket': basket_frames, 'sack': sack_frames, 'gourds': lambda: [rack(*one) for one in RACK],
    **{kind: partial(jar_frames, kind) for kind in ('jar', 'crate', 'pot')},
}


def breakables():
    out = Image.new('RGBA', (FRAME[0] * 2 * len(KINDS), FRAME[1]))
    for i, kind in enumerate(KINDS):
        for step, picture in enumerate(DRAWN[kind]()):
            out.alpha_composite(picture, ((2 * i + step) * FRAME[0], 0))

    return out


def fence():
    # drawn pole by pole in `sp_zone_moat_palisade.py`: the painted gate was a fortress's, of round-capped brick
    shown = palisade_frames()
    wide, tall = shown[0].size
    out = Image.new('RGBA', (wide * len(shown), tall))
    for i, one in enumerate(shown):
        out.alpha_composite(one, (i * wide, 0))

    return out


def planks():
    # the Ravine's own rope bridge, a length of it with its lashings gone
    return folded(loose_length())


if __name__ == '__main__':
    made = {'breakables': breakables(), 'fence': fence(), 'planks': planks()}
    if '--look' not in sys.argv:
        for name, image in made.items():
            image.save(art.GAME / f'sprites/lake/sambor-prei-kuk-{name}.png', optimize=True)

    look = Image.new('RGB', (600, sum(image.height + 6 for image in made.values())), (122, 116, 92))
    y = 0
    for name, image in made.items():
        look.paste(image, (0, y), image)
        y += image.height + 6
        print(name, image.size)
    SHEETS.mkdir(exist_ok=True)
    look.resize((look.width * 3, look.height * 3), Image.Resampling.NEAREST).save(SHEETS / 'breakables.png')
