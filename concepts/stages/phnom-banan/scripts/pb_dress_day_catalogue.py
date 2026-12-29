"""One labelled sheet of every piece at 3x, on the colour of the scene it stands in, for the scene
builders to choose from."""
from PIL import Image, ImageDraw, ImageFont

from pb_art import BACKDROPS

GROUNDS = {'river': (196, 164, 118), 'bridge': (122, 150, 140), 'stair': (172, 146, 120),
           'shrine': (168, 150, 130), 'covers': (150, 140, 120), 'decks': (112, 128, 128)}
TITLES = {'river': 'River bank', 'bridge': 'Sangker bridge', 'stair': 'Naga stair',
          'shrine': 'Cliff path', 'covers': 'Covers and their myna', 'decks': 'Picture decks'}
SCALE, WIDTH, PAPER, INK = 3, 2400, (34, 32, 36), (240, 220, 150)


def font(size):
    try:
        return ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', size)
    except OSError:
        return ImageFont.load_default()


def shelves(items):
    """Rows of (x, name, label, picture) no wider than the sheet."""
    rows, x = [[]], 8
    for name, label, picture in items:
        wide = max(picture.width * SCALE, int(font(13).getlength(label))) + 12
        if x + wide > WIDTH and rows[-1]:
            rows.append([])
            x = 8
        rows[-1].append((x, name, label, picture))
        x += wide

    return rows


def section(group, items):
    rows = shelves(items)
    heights = [max(shown.height for _, _, _, shown in row) * SCALE + 26 for row in rows]
    sheet = Image.new('RGB', (WIDTH, sum(heights) + 34), PAPER)
    draw = ImageDraw.Draw(sheet)
    draw.text((8, 6), TITLES[group], font=font(20), fill=INK)

    top = 34
    for row, height in zip(rows, heights):
        for x, _, label, picture in row:
            big = picture.resize((picture.width * SCALE, picture.height * SCALE),
                                 Image.Resampling.NEAREST)
            draw.text((x, top), label, font=font(13), fill=INK)
            ground = Image.new('RGBA', big.size, (*GROUNDS[group], 255))
            ground.alpha_composite(big)
            sheet.paste(ground.convert('RGB'), (x, top + height - 6 - big.height))
        top += height

    return sheet


def items_of(made, group):
    found = []
    for name, piece in made.items():
        if piece['group'] != group:
            continue
        frames = piece['frames']
        file = f'{name}-0.png' if frames else f'{name}.png'
        width, height = piece['size']
        label = f'{name} {width}x{height}' + (f' x{frames}' if frames else '')
        found.append((name, label, Image.open(BACKDROPS / 'dress' / file).convert('RGBA')))

    return sorted(found, key=lambda item: -item[2].height)


def decks():
    found = []
    for path in sorted((BACKDROPS / 'decks').glob('*.png')):
        picture = Image.open(path).convert('RGBA')
        if picture.getbbox():
            found.append((path.stem, f'{path.stem} {picture.width}x{picture.height}', picture))

    return found


def draw_all(made, out, names):
    parts = [section(group, items_of(made, group)) for group in TITLES if group != 'decks']
    mine = [item for item in decks() if item[0] in names]
    parts.append(section('decks', mine))
    sheet = Image.new('RGB', (WIDTH, sum(part.height for part in parts)), PAPER)
    top = 0
    for part in parts:
        sheet.paste(part, (0, top))
        top += part.height
    sheet.save(out)

    return sheet.size
