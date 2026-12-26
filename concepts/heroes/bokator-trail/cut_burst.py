# run with pixel-ai-engine/pixelize's Python: <this file> <game folder> : ChatGPT's gold hit burst, its six steps, as the game's own strip
import sys
from pathlib import Path
from PIL import Image
from pixelize import Colours, Options, pixelize
from strips import common_area, joined, keyed, save_strip

GAME = Path(sys.argv[1])
SHEET, MIDDLE = (1884, 1252), (942, 626)
WIDTH = 224
# where the fist strikes in each cell of the sheet, in the sheet's pixels, and on each page
STRUCK = [(95, 302), (52, 302), (51, 302), (75, 294), (72, 302), (71, 300)]
PAGE, STRUCK_X, STRUCK_Y = 90, 4, 45


def pages_of(sheet):
    wide, tall = WIDTH / 3, sheet.height / 2
    scale = WIDTH / SHEET[0]

    pages = []
    for index, (x, y) in enumerate(STRUCK):
        left, top = index % 3 * wide, index // 3 * tall
        cell = sheet.crop((round(left), round(top), round(left + wide), round(top + tall)))
        page = Image.new('RGBA', (PAGE, PAGE))
        page.paste(cell, (STRUCK_X - round(x * scale), STRUCK_Y - round(y * scale)))
        pages.append(page)

    return pages


small = pixelize(joined('burst', SHEET, MIDDLE), Options(width=WIDTH, colours=Colours('none', 14)))
pages = pages_of(keyed(small.image))
area = common_area(pages)
steps = [page.crop(area) for page in pages]
save_strip(steps, GAME / 'assets/sprites/fx/bokatorBurst.png')
print('frame', steps[0].size, 'struck at', (STRUCK_X - area[0], STRUCK_Y - area[1]))
