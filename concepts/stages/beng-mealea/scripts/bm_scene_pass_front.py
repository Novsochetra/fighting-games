"""The few dark things right before the eye: a fern, a mossy root and a clump of broad leaves at the foot of the
screen (bm_scene_pass_growth.py), roots at its top, none of them where anybody fights. At 1.3 of the road's pace.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_front.py
"""
from bm_art import save
from bm_kit_matter import ramp
from bm_props_matter import blank, lay
from bm_scene_pass_growth import clump, fern, mossy_root
from bm_scene_pass_roots import curtain
from bm_scene_pass_stone import INKS, painted

WIDE, TALL = 1420, 216
NIGH = ramp('#121c2a', '#17232f', '#1b2b3b', '#223648', '#2c4559', '#41606f', '#6f8f98', '#a9c4c2')
LEAVES = ramp('#101f29', '#142a33', '#1a363d', '#244a4c', '#36625c', '#568070', '#86a98a')
BARK = ramp('#151f2a', '#1e2c37', '#2c3c44', '#435254', '#6a726a', '#98977f')
TONES = {**INKS, 'slate': NIGH, 'leaf': LEAVES, 'root': BARK}
# (what, where, how far it is sunk under the screen's foot): nothing over the feet of whoever wades or fights,
# and nothing before the drains or the broken stair, where there is something to see
LAID = (
    ('fern', 12, 9), ('root', 128, 2), ('clump', 1344, 14),
)
HANGING = (((44, 60), ((8, 34, 4), (34, 28, 3), (20, 54, 6)), 31, 246), ((52, 66), ((10, 38, 4), (44, 32, 3), (28, 60, 7)), 39, 1010))


PIECES = dict(fern=fern, root=mossy_root, clump=clump)


def front():
    out = blank(WIDE, TALL)
    for size, strands, seed, x in HANGING:
        lay(out, curtain(*size, strands, seed, hairs=3), x, 0)

    for name, x, sunk in LAID:
        each = PIECES[name]()
        lay(out, each, x, TALL - each.height + sunk)

    return out


if __name__ == '__main__':
    print(save(painted(front(), TONES), 'backdrops/beng-mealea/pass-front.png', most=48))
