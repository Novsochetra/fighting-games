"""The stump of the hall's last pillar, on the end of the cornice: what the longest stone of the fallen roof came to
rest on, so nothing of the heap hangs in the air at its left.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_stub.py
"""
from bm_art import save
from bm_props_matter import blank
from bm_scene_pass_cellar import stone
from bm_scene_pass_ledges import moss
from bm_scene_pass_stone import painted

WIDE, TALL = 20, 32
# from its broken head down: (left, top, right, foot, how light); one drum has slid a little on the next
DRUMS = (
    (3, 2, 17, 7, 0.5), (4, 7, 15, 15, 0.56), (2, 15, 16, 18, 0.62), (5, 18, 16, 25, 0.5), (3, 25, 18, 28, 0.58), (1, 28, 19, 32, 0.5),
)
# what has broken off its head: its columns, and how many rows of each are gone
BROKEN = {3: 4, 4: 3, 5: 2, 11: 1, 12: 2, 13: 2, 14: 1, 16: 2}


def stub():
    out = blank(WIDE, TALL)
    for i, (*box, light) in enumerate(DRUMS):
        stone(out, tuple(box), light, 90 + i)

    for column, rows in BROKEN.items():
        out.light[2:2 + rows, column], out.ink[2:2 + rows, column] = float('nan'), ''
        out.light[2 + rows, column] = 0.7

    return moss(out, 4, much=0.5)


if __name__ == '__main__':
    print(save(painted(stub()), 'backdrops/beng-mealea/dress/pass-stub.png', most=40))
