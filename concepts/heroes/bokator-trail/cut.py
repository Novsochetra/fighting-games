# run with pixel-ai-engine/pixelize's Python: <this file> <game folder> : ChatGPT's gold sweep, its six steps, as the game's own strips
import sys
from pathlib import Path
from PIL import Image
from pixelize import Colours, Options, pixelize
from strips import STEPS, common_area, joined, keyed, save_strip

GAME = Path(sys.argv[1])
SHEET, MIDDLE = (1962, 1306), (980, 652)
WIDTHS = {'bokatorSweep': None, 'bokatorSweepSmall': 230}


def cells_of(sheet):
    wide, tall = sheet.width / 3, sheet.height / 2
    corners = [(round(index % 3 * wide), round(index // 3 * tall)) for index in range(STEPS)]

    return [sheet.crop((left, top, left + int(wide), top + int(tall))) for left, top in corners]


# the steps do not sit quite alike in their cells: the thin ones are laid on the full one
def offsets_of(boxes):
    left, top, right, bottom = boxes[2]
    rights = [right, right, right, right - 2, right - 3]

    shifts = [left - boxes[0][0], *(edge - box[2] for edge, box in zip(rights, boxes[1:]))]
    drops = [*(bottom - box[3] for box in boxes[:4]), *(top - box[1] for box in boxes[4:])]

    return list(zip(shifts, drops))


def steps_of(sheet):
    cells = cells_of(sheet)

    pages = []
    for cell, offset in zip(cells, offsets_of([cell.getbbox() for cell in cells])):
        page = Image.new('RGBA', cell.size)
        page.paste(cell, offset)
        pages.append(page)

    area = common_area(pages)

    return [page.crop(area) for page in pages]


for name, width in WIDTHS.items():
    done = pixelize(joined('sweep', SHEET, MIDDLE), Options(width=width, colours=Colours('none', 16)))
    steps = steps_of(keyed(done.image))
    save_strip(steps, GAME / f'assets/sprites/fx/{name}.png')
    print(name, steps[0].size)
