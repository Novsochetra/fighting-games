"""Dressing, breakables, decks and animals of the fields, the canal and the village, with the lamps and
offerings of every zone, into `assets/backdrops/phnom-da/` (`dress/`, `decks/`) and the
breakables' and the barricade's sheets into `assets/sprites/lake/`.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pd_dress_water.py            # all of it
    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pd_dress_water.py look.png   # and a labelled contact sheet at 3x

One thing is cut off its sheet by _tools, cleaned and outlined by _finish, coloured by _paint, and
stands, swings, burns or floats by _motion and _alight. The pieces, by kind: _land (fields), _lamps
(lamps, offerings), _village, _life, _props (the rick, floats, what breaks), _decks, _bamboo, _sluice,
_marks (clay faces, puddles, washing).
"""
import sys

from PIL import Image, ImageDraw

from pd_art import GAME, save
from pd_dress_water_decks import deck_pieces
from pd_dress_water_lamps import lamp_pieces, offering_pieces
from pd_dress_water_land import field_pieces
from pd_dress_water_life import life_pieces
from pd_dress_water_marks import mark_pieces
from pd_dress_water_props import prop_pieces, sprite_sheets
from pd_dress_water_sluice import built_pieces
from pd_dress_water_village import village_pieces


def dressing():
    return {**field_pieces(), **mark_pieces(), **village_pieces(), **lamp_pieces(), **offering_pieces(),
            **prop_pieces(), **built_pieces(), **life_pieces()}


def saved(pieces, folder):
    """A still piece is `<name>.png`, one that moves `<name>-0.png`, `<name>-1.png`, …"""
    sizes = {}
    for name, piece in pieces.items():
        frames = piece if isinstance(piece, list) else [piece]
        for i, frame in enumerate(frames):
            save(frame, f'{folder}/{name}-{i}.png' if isinstance(piece, list) else f'{folder}/{name}.png')
        sizes[name] = (*frames[0].size, len(frames) if isinstance(piece, list) else 0)

    return sizes


def contact_sheet(groups, out, scale=3, wide=1500, back=(92, 100, 104)):
    """Every piece under its name, first frames only, in rows as tall as their tallest."""
    places, x, y, row = [], 8, 8, 0
    for name, piece in groups.items():
        frame = piece[0] if isinstance(piece, list) else piece
        across, down = max(frame.width * scale, len(name) * 6) + 10, frame.height * scale + 18
        if x + across > wide:
            x, y, row = 8, y + row, 0
        places.append((name, frame, x, y))
        x, row = x + across, max(row, down)

    canvas = Image.new('RGBA', (wide, y + row + 8), (*back, 255))
    pen = ImageDraw.Draw(canvas)
    for name, frame, left, top in places:
        pen.text((left, top), name, fill=(236, 236, 230, 255))
        big = frame.resize((frame.width * scale, frame.height * scale), Image.NEAREST)
        canvas.alpha_composite(big, (left, top + 12))
    canvas.convert('RGB').save(out)


def main():
    dress, decks, sheets = dressing(), deck_pieces(), sprite_sheets()
    for sizes in (saved(dress, 'dress'), saved(decks, 'decks')):
        for name, (width, height, frames) in sizes.items():
            print(f'{name} {width}x{height}' + (f' x{frames}' if frames else ''))
    for name, sheet in sheets.items():
        save(sheet, GAME / f'sprites/lake/pd-{name}.png')
        print(f'pd-{name} {sheet.width}x{sheet.height}')
    if len(sys.argv) > 1:
        contact_sheet({**dress, **decks, **sheets}, sys.argv[1])


if __name__ == '__main__':
    main()
