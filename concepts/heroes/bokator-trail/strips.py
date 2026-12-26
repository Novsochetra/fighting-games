from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
BLUE = (0, 0, 255)
CORNER = 40
STEPS = 6


def joined(name, size, middle):
    sheet = Image.new('RGB', size, BLUE)
    for index, at in enumerate(((0, 0), (middle[0], 0), (0, middle[1]), middle), 1):
        sheet.paste(Image.open(HERE / f'{name}-{index}.png').convert('RGB'), at)

    # the page's rounded corners show round the sheet
    wide, tall = size
    for left, top in ((0, 0), (wide - CORNER, 0), (0, tall - CORNER), (wide - CORNER, tall - CORNER)):
        sheet.paste(BLUE, (left, top, left + CORNER, top + CORNER))
    sheet.paste(BLUE, (0, 0, 4, tall))

    return sheet


def keyed(picture):
    picture = picture.convert('RGBA')
    picture.putdata([(0, 0, 0, 0) if blue > green + 4 else (red, green, blue, 255)
                     for red, green, blue, _ in picture.getdata()])

    return picture


def common_area(pages):
    lefts, tops, rights, bottoms = zip(*(page.getbbox() for page in pages))

    return min(lefts), min(tops), max(rights), max(bottoms)


def save_strip(pages, path):
    wide, tall = pages[0].size
    strip = Image.new('RGBA', (wide * STEPS, tall))
    for index, page in enumerate(pages):
        strip.paste(page, (index * wide, 0))

    strip.save(path, optimize=True)
