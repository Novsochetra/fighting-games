"""What the raiders' hanging lamps in the hoist's shaft hang from: a peg driven into a joint of the wall over the
ledge with their things, its sawn end to us and the rope knotted round it, and three turns of rope round the drift's
beam, their knot under it, with the shorter lamp that hangs from that.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_peg.py
"""
from PIL import Image

from bm_art import save
from bm_inks import NEW_TIMBER, ROPE, in_light
from bm_props_matter import drawn
from bm_save import BACKDROPS, home_of
from bm_scene_pass_stone import painted as inked

INKS = dict(new_timber=in_light(NEW_TIMBER, 'pass'), rope=in_light(ROPE, 'pass'))
WOOD = dict(
    k=('new_timber', 0.0), h=('new_timber', 0.9), o=('new_timber', 0.66), m=('new_timber', 0.46), d=('new_timber', 0.28),
    r=('rope', 0.86), R=('rope', 0.5), s=('rope', 0.2),
)
PEG = (
    '...kkkkkk...',
    '..khhhhook..',
    '.khoommookk.',
    '.rrrRomdork.',
    'rRsRrrrrRRrs',
    '.kRsRRrRssR.',
    '.kommmmmRdk.',
    '..kommdrRk..',
    '...kkkRrsk..',
    '......RRs...',
)
TURN = (
    '.rR.rR.rR',
    'rRsrRsrRs',
    'rRsrRsrRs',
    'RrsRrsRrs',
    'RrsRrsRrs',
    'rRsrRsrRs',
    'rRsrRsrRs',
    'RrsRrsRrs',
    'sRssRssRs',
    '..rRrRs..',
    '...sRs...',
)
# each at its left edge and its top: the rope of a lamp starts under the middle of it
HELD = ((PEG, 161, 569), (TURN, 124, 432))


def tied(image):
    for picture, left, top in HELD:
        image.alpha_composite(inked(drawn(picture, WOOD), INKS), (left, top))

    return image


# how much of its rope a lamp has lost whose rope goes round the beam, and not over it
SHORTER = 13

if __name__ == '__main__':
    for turn in range(4):
        whole = Image.open(home_of(BACKDROPS / f'dress/pass-lamp-hang-{turn}.png')).convert('RGBA')
        print(save(whole.crop((0, SHORTER, whole.width, whole.height)), f'backdrops/beng-mealea/dress/pass-lamp-short-{turn}.png'))
