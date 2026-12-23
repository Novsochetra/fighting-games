"""The sheet of every prop as the game has it, zone by zone on that zone's own shade, with a bar as
tall as the hero beside each row."""
from pathlib import Path

from PIL import Image, ImageDraw

from bm_inks import HAZE, SHADE

SCALE = 2
WIDTH = 1000
GAP = 10
HERO = 30
HERO_INK = (232, 232, 222, 255)
LOOPS = ('lamp-', 'candles', 'incense', 'puddle', 'pot-hot', 'gong', 'krama', 'flame', 'wick')


def says_nothing_new(name):
    """A later frame of a flame, a puddle or a cloth."""
    return name[-2:] in ('-1', '-2', '-3') and any(loop in name for loop in LOOPS)


def rows_of(pictures):
    """Rows of (picture, x), the things of about one height together."""
    rows, x = [[]], 0
    for _, picture in sorted(pictures, key=lambda each: (each[1].height // 14, each[0])):
        if rows[-1] and x + picture.width + GAP > WIDTH:
            rows.append([])
            x = 0

        rows[-1].append((picture, x + GAP))
        x += picture.width + GAP

    return rows


def band(zone, pictures):
    rows = rows_of(pictures)
    talls = [max(HERO, *(picture.height for picture, _ in row)) + 8 for row in rows]
    back = tuple(round(shade * 0.55 + haze * 0.45) for shade, haze in zip(SHADE[zone], HAZE[zone]))
    out = Image.new('RGBA', (WIDTH + GAP, sum(talls) + 4), (*back, 255))
    foot = 0
    for row, tall in zip(rows, talls):
        foot += tall
        ImageDraw.Draw(out).rectangle([3, foot - HERO, 5, foot - 1], fill=HERO_INK)
        for picture, x in row:
            out.alpha_composite(picture, (x, foot - picture.height))

    return out


def props_sheet(by_zone, out):
    """`by_zone` is {zone: [(name, picture)]}."""
    shown = {zone: [each for each in pictures if not says_nothing_new(each[0])] for zone, pictures in by_zone.items()}
    bands = [band(zone, pictures) for zone, pictures in shown.items() if pictures]
    whole = Image.new('RGBA', (WIDTH + GAP, sum(each.height + 4 for each in bands)), (24, 26, 32, 255))
    y = 0
    for each in bands:
        whole.alpha_composite(each, (0, y))
        y += each.height + 4

    Path(out).parent.mkdir(parents=True, exist_ok=True)
    whole.resize((whole.width * SCALE, whole.height * SCALE), Image.Resampling.NEAREST).convert('RGB').save(out, optimize=True)

    return whole.size
