"""The basket of bricks that passes the last hoist (sp_ride_hoist.py): the one of `sp-tile-ravine-dress` hung in the sling
and the rope of `sp-hoist-gear`, all on their own pixels, tied together in the Pixelize editor.
"""
from pathlib import Path

from PIL import Image

import sp_art as art
from sp_ride_fall import finish

BASKET = Path(__file__).resolve().parents[1] / 'by-hand/brick-basket.png'


def basket():
    body = Image.open(BASKET).convert('RGBA')
    out = Image.new('RGBA', (30, 230))
    out.alpha_composite(body, (0, 230 - body.height))

    turn = 9
    for y in range(230 - body.height - 1, -1, -1):
        out.paste(out.crop((0, y + turn, 30, y + turn + 1)), (0, y))

    art.save(finish(out, 16), 'backdrops/sambor-prei-kuk/sp-basket.png')
