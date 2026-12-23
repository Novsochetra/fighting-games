"""The lamps' light on the roof that slid (bm_scene_pass_vault_lit.py), and the two stones that let go of it, which
the game draws over the zone's light and which have all of it on them here. Run after bm_scene_pass_fallen.py.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_underside.py

`fx/pass-lamp-under`, and `-low` for while her light keeps the lamp down, laid over the zone with the canvas's `hard-light`, `dress/pass-stone-long` and `-short`.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_scene_pass_amber import in_amber
from bm_scene_pass_loose import LOOSE
from bm_scene_pass_relit import laid_over
from bm_scene_pass_road import SLID_AT
from bm_scene_pass_things import alone
from bm_scene_pass_vault import seen, vault
from bm_scene_pass_vault_lit import FROM, amber_on, in_lamplight


def low_in(solid, deep=4):
    """The last rows of a stone, column by column."""
    over_its_foot = np.cumsum(solid[::-1], 0)[::-1]

    return solid & (over_its_foot <= deep)


def main():
    heap, names = vault()
    step = amber_on(heap, names, *SLID_AT)
    for name, less in (('under', 0), ('under-low', 2)):
        warm, lit = in_lamplight(heap, np.maximum(step - less, 0))
        under = np.zeros(warm.shape, np.uint8)
        under[lit, :3], under[lit, 3] = laid_over(seen(heap)[..., :3], warm[..., :3])[lit], 255
        print(save(Image.fromarray(under), f'backdrops/beng-mealea/fx/pass-lamp-{name}.png', soft=True))

    for name, (draw, left, top) in LOOSE.items():
        stone = draw()
        rgb = seen(stone)
        # stone still: only what they turn down to the lamps under them is warm
        solid, near = rgb[..., 3] > 0, [(x - left, y - top) for x, y, _ in FROM]
        step = np.maximum.reduce([alone(rgb[..., :3], solid, flame, 74, most=0) for flame in near]) * low_in(solid)
        rgb[..., :3] = in_amber(rgb[..., :3], step, glows=True)
        print(save(Image.fromarray(rgb.round().astype(np.uint8)), f'backdrops/beng-mealea/dress/{name}.png', most=120))


if __name__ == '__main__':
    main()
