"""Writes every light and breath of air of Beng Mealea into the game, and the sheet to look at them.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_fx.py    # fx/*.png, glow-halo.png, sheets/fx.png

`LAID_ON` are pictures of whole pixels or soft smoke, dust and mist, drawn as they are, the flames
too (added to a wall they bleach); all others, and the fireflies and motes, are light on black, drawn
added (`lighter`).

Ticks a frame stands, of 60 a second: candle 7, lamp 6, fire 5; her-light and her-wait 8, her-far 14;
ap-ribbon 7, ap-stub 6, ap-column 5, ap-ring 9 and ap-burst 4 (once); dapple 18; glints 11, ring 7,
splash 4, splash-large 5 (once); wake and bow 6; drip 5, then a rest on its first frame; smoke 9,
smoke-out 7 (once), dust 5 and dust-small 4 (once), trickle 5; moth 4, leaf 8, firefly 12, motes 16.
As `lightSprites` the four frames of a dapple go on one spot, one after another in the list, each at half
the `alpha`, with the same `pulse` and a `depth` of 0.5: each breathes a quarter of a turn behind the last.
A pool lies with its middle row on the floor's top row, a halo with its middle on the flame; under an
open sky a fire has `halo-fire-day` and `pool-fire-day`. Dust stands on the floor by its last row,
smoke by its own on the tip of the fire. An ap-ring's ninth row is the floor's top row. A shaft
starts `wide / 2` right of its picture's left edge and lands `lean` columns right for each row it falls
(`SHAFTS` in bm_fx_shafts.py). The moat's belong before a dark wall of trees or under the gate house,
never over open sky.
"""
from pathlib import Path

from PIL import Image

import bm_fx_ap
import bm_fx_ap_burst
import bm_fx_ap_mist
import bm_fx_ap_moves
import bm_fx_dapple
import bm_fx_dots
import bm_fx_dust
import bm_fx_fire
import bm_fx_her
import bm_fx_lamps
import bm_fx_mist
import bm_fx_shafts
import bm_fx_smoke
import bm_fx_wet
from bm_fx_sheet import fx_sheet
from bm_save import save

FOLDER = 'backdrops/beng-mealea'
SHEET = Path(__file__).resolve().parents[1] / 'sheets/fx.png'
LIGHTS = (bm_fx_lamps, bm_fx_her, bm_fx_ap, bm_fx_ap_moves, bm_fx_ap_burst, bm_fx_shafts, bm_fx_dapple)
LAID_ON = (bm_fx_mist, bm_fx_ap_mist, bm_fx_wet, bm_fx_fire, bm_fx_smoke, bm_fx_dust, bm_fx_dots)
SOFT = ('mist-', 'ap-mist-', 'smoke', 'dust', 'firefly', 'motes-')


def named(pictures):
    """Every frame by its file's name; a thing of one frame has no number."""
    for name, frames in pictures.items():
        if isinstance(frames, Image.Image):
            yield name, frames
        else:
            yield from ((f'{name}-{index}', frame) for index, frame in enumerate(frames))


def write():
    groups = {}
    for part in (*LIGHTS, *LAID_ON):
        groups[part.__name__.removeprefix('bm_fx_')] = pictures = dict(named(part.pictures()))
        for name, picture in pictures.items():
            save(picture, f'{FOLDER}/fx/{name}.png', 16, soft=part in LIGHTS or name.startswith(SOFT))

    save(bm_fx_lamps.glow_halo(), f'{FOLDER}/glow-halo.png', soft=True)

    return groups


if __name__ == '__main__':
    everything = write()
    fx_sheet(everything).save(SHEET, optimize=True)
    print({name: len(pictures) for name, pictures in everything.items()})
