"""One picture of everything at 3x, each with its name, size and frames, beside a hero of 30 w."""
from PIL import Image, ImageDraw

from bc_art import GAME

SCALE, WIDE = 3, 2100
SKY, SEA, INK = (112, 150, 170, 255), (46, 92, 100, 255), (14, 16, 24, 255)


def hero():
    sheet = Image.open(GAME / 'sprites/hero/hero_idle.png').convert('RGBA').crop((0, 0, 128, 80))
    sheet = sheet.crop(sheet.getbbox())

    return sheet.resize((sheet.width // 2, sheet.height // 2), Image.NEAREST)


def labelled_row(items):
    """(label, picture) laid left to right on one foot line."""
    tall = max(picture.height for _, picture in items) * SCALE
    row = Image.new('RGBA', (WIDE, tall + 22), SKY)
    pen = ImageDraw.Draw(row)
    x = 6
    for label, picture in items:
        big = picture.resize((picture.width * SCALE, picture.height * SCALE), Image.NEAREST)
        row.alpha_composite(big, (x, tall - big.height + 3))
        pen.text((x, tall + 7), label, fill=INK)
        x += max(big.width, 6 * len(label)) + 12

    return row


def rows(items):
    """Split into rows that fit, tallest first so no row wastes its height."""
    out, row, used = [], [], 6
    for label, picture in sorted(items, key=lambda each: -each[1].height):
        wide = max(picture.width * SCALE, 6 * len(label)) + 12
        if row and used + wide > WIDE:
            out.append(labelled_row(row))
            row, used = [], 6

        row.append((label, picture))
        used += wide

    return out + [labelled_row(row)]


def heading(text):
    strip = Image.new('RGBA', (WIDE, 24), SEA)
    ImageDraw.Draw(strip).text((8, 6), text, fill=(240, 236, 216, 255))

    return strip


def label(name, frames):
    size = f'{frames[0].width}x{frames[0].height}'

    return f'{name} {size}' + (f' *{len(frames)}' if len(frames) > 1 else '')


def catalogue(pieces, decks, sheets, path):
    parts = []
    for title, pick in (('BARAY (br-, hide-boat, hide-cart, myna)', lambda name: not name.startswith(('cw-', 'mt-'))),
                        ('CAUSEWAY (cw-)', lambda name: name.startswith('cw-')),
                        ('MOAT (mt-): on water through flood.floats, on the shore as dressing',
                         lambda name: name.startswith('mt-'))):
        chosen = [(label(name, frames), frames[0]) for name, frames in pieces.items() if pick(name)]
        parts += [heading(title), *rows([('hero 30w', hero()), *chosen])]

    parts += [heading('DECKS (decks/)'), *rows([(label(name, frames), frames[0]) for name, frames in decks.items()])]
    parts += [heading('SHEETS (assets/sprites/lake/)'), *rows([(name, sheet) for name, sheet in sheets.items()])]

    out = Image.new('RGBA', (WIDE, sum(part.height for part in parts)), SKY)
    top = 0
    for part in parts:
        out.alpha_composite(part, (0, top))
        top += part.height

    path.parent.mkdir(parents=True, exist_ok=True)
    out.convert('RGB').save(path)
