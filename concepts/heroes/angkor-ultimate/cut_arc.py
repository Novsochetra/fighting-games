# run in pixel-ai-engine/pixelize: uv run python <this file> <game folder> : ChatGPT's sweep of a gold blade, its six steps, as the game's own strips, the stones it was painted with cut away
import sys
from pathlib import Path
from PIL import Image, ImageDraw
from pixelize import Colours, Options, pixelize

HERE, GAME = Path(__file__).parent, Path(sys.argv[1])
SIDE = 620
BLUE = (0, 0, 255)
# how far left each step moves so the sweep starts in one place in all of them
SHIFTS = [0, 0, 68, 0, 0, 68]
# the outer edge of the whole sweep, step 3: all past it is stone
EDGE = [(110, 32), (210, 37), (320, 56), (392, 92), (434, 135), (464, 185), (481, 240), (485, 300), (479, 350),
        (463, 395), (433, 440), (397, 474), (350, 513), (290, 549), (200, 580), (110, 598)]
# the stones of the steps after it, each as (left, top, right, bottom)
STONES = {
    4: [(356, 54, 400, 112), (398, 122, 440, 182), (422, 188, 478, 272), (450, 276, 480, 312), (411, 328, 470, 416),
        (460, 402, 492, 434), (396, 428, 428, 460), (330, 477, 424, 550), (285, 534, 312, 558), (192, 548, 270, 586)],
    5: [(330, 94, 370, 138), (400, 194, 432, 228), (431, 279, 461, 311), (400, 356, 456, 417), (270, 401, 356, 510),
        (360, 436, 392, 470), (231, 531, 262, 556), (182, 553, 211, 582)],
    6: [(339, 66, 380, 106), (443, 212, 472, 249), (466, 279, 494, 306), (385, 336, 441, 402), (353, 442, 387, 479),
        (233, 498, 276, 534)],
}
# the great sweep of the ultimate's chop and of the wave it sends along the road, the slivers the wave
# leaves behind, and the sweep his own blows leave
STRIPS = {
    'angkorSweep': (124, [0, 1, 2, 3, 4, 5]),
    'angkorSlivers': (124, [3, 4, 5]),
    'angkorSweepSmall': (84, [0, 1, 2, 3, 4, 5]),
}


def without_stones(step, number):
    draw = ImageDraw.Draw(step)
    if number == 3:
        draw.polygon([*EDGE, (110, SIDE), (SIDE, SIDE), (SIDE, 0), (110, 0)], fill=BLUE)
    for box in STONES.get(number, []):
        draw.rectangle(box, fill=BLUE)

    return step


def joined():
    sheet = Image.new('RGB', (SIDE * 6, SIDE), BLUE)
    for index, shift in enumerate(SHIFTS):
        step = Image.open(HERE / f'arc-{index + 1}.png').convert('RGB')
        step.paste(BLUE, (608, 0, 620, SIDE))
        step.paste(BLUE, (560, 0, SIDE, 40))
        step.paste(BLUE, (560, 580, SIDE, SIDE))
        sheet.paste(without_stones(step, index + 1), (index * SIDE - shift, 0))

    return sheet


def keyed(picture):
    clear = [(0, 0, 0, 0) if blue > green + 24 and blue > red else (red, green, blue, 255)
             for red, green, blue, _ in picture.convert('RGBA').get_flattened_data()]
    picture = picture.convert('RGBA')
    picture.putdata(clear)

    return picture


def common_area(pages):
    lefts, tops, rights, bottoms = zip(*(page.getbbox() for page in pages))

    return min(lefts), min(tops), max(rights), max(bottoms)


def cut_strip(side, picked):
    small = keyed(pixelize(joined(), Options(width=side * 6, colours=Colours('none', 20))).image)
    pages = [small.crop((index * side, 0, (index + 1) * side, small.height)) for index in picked]

    area = common_area(pages)
    wide, tall = area[2] - area[0], area[3] - area[1]
    strip = Image.new('RGBA', (wide * len(pages), tall))
    for index, page in enumerate(pages):
        strip.paste(page.crop(area), (index * wide, 0))

    return strip


for name, (side, picked) in STRIPS.items():
    cut_strip(side, picked).save(GAME / f'assets/sprites/fx/{name}.png', optimize=True)
