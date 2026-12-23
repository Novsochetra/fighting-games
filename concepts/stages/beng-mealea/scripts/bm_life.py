"""Writes every animal of Beng Mealea into the game, and the sheet to look at them.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_life.py    # dress/*.png, sheets/life.png

How each one plays (its frames in order, its period, what startles it) is in the game's
`src/data/backdrops/beng-mealea-life.js`.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import bm_life_bats
import bm_life_buffalo
import bm_life_dove
import bm_life_dragonfly
import bm_life_egret
import bm_life_flyers
import bm_life_gecko
import bm_life_lizards
import bm_life_small
import bm_life_squirrel
import bm_life_swarm
from bm_save import save

FOLDER = 'backdrops/beng-mealea/dress'
SHEET = Path(__file__).resolve().parents[1] / 'sheets/life.png'
PARTS = (
    bm_life_dove, bm_life_egret, bm_life_buffalo, bm_life_flyers, bm_life_dragonfly, bm_life_squirrel, bm_life_lizards,
    bm_life_gecko, bm_life_small, bm_life_bats, bm_life_swarm,
)
SCALE, GAP, WIDE = 4, 10, 1900
# the grounds they are seen against: water in the sun, moss, the gold sky, the slate of the passages
GROUNDS = {'moat': (108, 150, 140), 'field': (92, 116, 66), 'roof': (226, 190, 118), 'pass': (62, 94, 124)}
LIVES_IN = dict(
    squirrel='field', monitor='field', frog='field', snail='field', butterfly='field', gecko='pass', bat='pass', spider='pass',
    swift='roof',
)


def ground_of(name):
    return GROUNDS[LIVES_IN.get(name.rstrip('s').split('-')[0], 'moat')]


def write():
    animals = {name: frames for part in PARTS for name, frames in part.pictures().items()}
    for name, frames in animals.items():
        for index, frame in enumerate(frames):
            save(frame, f'{FOLDER}/{name}-{index}.png', 16)

    return animals


def life_sheet(animals):
    """A row for each set, twice: its frames large, and at their own size as the game shows them."""
    font, rows, top = ImageFont.load_default(12), [], 0
    for name, frames in animals.items():
        room = lambda scale: len(frames) * (frames[0].width * (scale + 1) + GAP + 4) < WIDE
        scale = next((scale for scale in (SCALE, 3) if room(scale)), 2)
        tall = max(16, frames[0].height * scale) + GAP + 14
        rows.append((name, frames, top, tall, scale))
        top += tall

    canvas = Image.new('RGB', (WIDE, top))
    draw = ImageDraw.Draw(canvas)
    for name, frames, top, tall, scale in rows:
        ground = ground_of(name)
        draw.rectangle((0, top, WIDE, top + tall), fill=ground)
        draw.text((GAP, top + 2), f'{name}  {frames[0].width}x{frames[0].height}', fill=(20, 30, 34), font=font)
        for index, frame in enumerate(frames):
            big = frame.resize((frame.width * scale, frame.height * scale), Image.Resampling.NEAREST)
            canvas.paste(big, (GAP + index * (big.width + GAP), top + 18), big)
            if scale > 2:
                canvas.paste(frame, (WIDE - (len(frames) - index) * (frame.width + 4), top + 18), frame)

    return canvas


if __name__ == '__main__':
    everything = write()
    life_sheet(everything).save(SHEET, optimize=True)
    print({name: len(frames) for name, frames in everything.items()})
