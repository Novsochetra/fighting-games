"""The trunk nearest the eye where the ride starts, whose boughs hang over the first screen (raft-boughs): the great tree of
`sp-forest-near`, turned so that the sun lies along its left side, its roots gripping the bank and its foot run off the
bottom of the screen. The two the scenes change behind are trees of other shapes: sp_zone_raft_forked.py and
sp_zone_raft_strangler.py.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_trunks.py
"""
from pathlib import Path

from PIL import Image

from sp_layers_west_kit import finished
from sp_zone_raft_near import crown

# the painted tree on its own pixels, its bark (rows 38 to 77) laid twice more, up and down in turn, to stand the
# screen's height, a far root under it and the fern of `sp-tile-forest-dress-r2` on it, mended in the Pixelize editor
TREE = Path(__file__).resolve().parents[1] / 'by-hand/raft-tree.png'
HEIGHT = 216
# what the other two trees share
MOSS = [(52, 72, 48), (84, 100, 56), (122, 130, 72)]
SHADOW = (14, 26, 34)
SHADED = [(30, 48, 44), (56, 72, 48), (90, 98, 56), (132, 130, 74)]
# (x, how wide, how far down it hangs, seed)
CROWNS = [(64, 170, 44, 31), (120, 70, 40, 32)]


def raft_trunk():
    picture = Image.new('RGBA', (240, HEIGHT))
    picture.alpha_composite(Image.open(TREE).convert('RGBA'))
    for x, *leaves in CROWNS:
        picture.alpha_composite(crown(*leaves), (x, 0))

    return finished(picture, 'raft-trunk', colours=40)


if __name__ == '__main__':
    raft_trunk()
    print('raft-trunk')
