"""The hill's dressing: covers, small things, wall pieces, fires and the fallen tree for the Laterite
Cut, the Cave, the Brick Terraces and the Tower's Court, and the raiders' camp things for every zone.

    ~/flux3-env/bin/python pd_dress_hill.py            # cuts everything into dress/ and decks/
    ~/flux3-env/bin/python pd_dress_hill.py sheet.png  # and lays it all on one sheet, 3x

A piece that moves is saved as `<name>-0.png`, `<name>-1.png` …; `phnom-da-dress-hill.js` plays them.
"""
import sys

from PIL import Image, ImageDraw

from pd_art import save
from pd_dress_hill_decks import decks
from pd_dress_hill_fire import fires
from pd_dress_hill_lift import finished, lift, mirrored, shadowed
from pd_dress_hill_made import made, swayed, trailing
from pd_dress_hill_tables import CAVE, COURT, COVERS, CUT, RAIDERS, TERRACE
from pd_dress_hill_tone import rocky
from pd_dress_hill_wall import walls

SMALL = {'cut': CUT, 'cave': CAVE, 'terrace': TERRACE, 'court': COURT, 'raid': RAIDERS}


def cut_piece(row, zone, shade):
    """A row of the tables: one picture, or the three frames a plant sways through."""
    sheet, index, width, look = row
    piece = lift(sheet, index, width, look.get('colours', 16))
    if look.get('mirror'):
        piece = mirrored(piece)

    plant = look.get('plant', False)
    done = finished(piece, zone, plant, look.get('share', 0.4), look.get('stone', False))
    if look.get('rock'):
        done = rocky(done)
    if not plant:
        return shadowed(done, zone, shade)

    return [shadowed(frame, zone, shade) for frame in swayed(done, 1 if done.height < 18 else 2)]


def dressing():
    out = {name: cut_piece(row, zone, 2) for zone, table in SMALL.items() for name, row in table.items()}
    out |= {name: cut_piece(row, zone, 3) for zone, table in COVERS.items() for name, row in table.items()}

    hung = {name: trailing(look) if '-creeper-' in name else look for name, look in walls().items()}

    return out | made() | fires() | hung


def saved(pieces):
    for name, look in pieces.items():
        if isinstance(look, Image.Image):
            save(look, f'dress/{name}.png')
            continue

        for i, frame in enumerate(look):
            save(frame, f'dress/{name}-{i}.png')


def contact(pieces, out, scale=3, width=1900):
    """Every piece at one size, its name and pixels under it, the first frame of what moves."""
    first = [(name, look if isinstance(look, Image.Image) else look[0]) for name, look in pieces.items()]
    first.sort(key=lambda item: (item[0].split('-')[0], -item[1].height))
    rows, at = [[]], 0
    for name, picture in first:
        wide = max(picture.width * scale, len(name) * 6 + 40) + 12
        if at + wide > width:
            rows.append([])
            at = 0
        rows[-1].append((name, picture, at))
        at += wide

    tall = [max(picture.height for _, picture, _ in row) * scale + 22 for row in rows]
    sheet = Image.new('RGBA', (width, sum(tall)), (96, 102, 112, 255))
    pen, top = ImageDraw.Draw(sheet), 0
    for row, height in zip(rows, tall):
        for name, picture, left in row:
            big = picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
            sheet.alpha_composite(big, (left + 6, top + height - 16 - big.height))
            pen.text((left + 6, top + height - 14), f'{name} {picture.width}x{picture.height}', fill=(255, 250, 200))
        top += height

    sheet.convert('RGB').save(out)


def main():
    pieces = dressing()
    saved(pieces)
    platforms = decks()
    for name, (picture, _) in platforms.items():
        save(picture, f'decks/{name}.png')

    print(len(pieces), 'pieces,', len(platforms), 'decks')
    for name, (picture, walk) in platforms.items():
        print(f'{name}: {picture.width} x {picture.height}, walk {walk}')

    if len(sys.argv) > 1:
        contact(pieces | {name: picture for name, (picture, _) in platforms.items()}, sys.argv[1])


if __name__ == '__main__':
    main()
