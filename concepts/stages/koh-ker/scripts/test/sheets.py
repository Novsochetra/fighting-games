"""Block sheets drawn in code for the tests: the six pieces on magenta, as a painting lays them out."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

MAGENTA = (255, 0, 255)
RIM = (200, 140, 80)
FILL = (90, 60, 48)
OUTLINE = (40, 30, 35)
# the painter shades a frame's hole with a dark bevel the block itself never has
BEVEL = (20, 60, 70)


def rounded(draw, box, radius, hole=None):
    draw.rounded_rectangle(box, radius, fill=RIM, outline=OUTLINE, width=3)
    left, top, right, bottom = box
    draw.rounded_rectangle((left + 40, top + 40, right - 40, bottom - 40), radius // 2, fill=FILL)
    if hole:
        draw.rounded_rectangle((hole[0] - 40, hole[1] - 40, hole[2] + 40, hole[3] + 40), radius // 2, fill=RIM)
        draw.rounded_rectangle(hole, radius // 2, fill=MAGENTA, outline=BEVEL, width=12)


SHORT_BAR = (1140, 230, 1560, 370)
# far longer than the 3:1 bar asked for, as the painter often draws it
LONG_BAR = (100, 560, 1000, 620)


# a loose pebble or clod the painter leaves by a strip
PEBBLE = (1500, 980, 1530, 1010)


# the painter draws the frame's wall thinner than the third asked for, so it misses the cells' lines
THIN_WALL = 100


def block_sheet(bar=SHORT_BAR, frame_left=620, pebble=None, wall=140):
    image = Image.new('RGB', (1920, 1080), MAGENTA)
    draw = ImageDraw.Draw(image)

    rounded(draw, (100, 90, 520, 510), 40)
    hole = (frame_left + wall, 90 + wall, frame_left + 420 - wall, 510 - wall)
    rounded(draw, (frame_left, 90, frame_left + 420, 510), 40, hole=hole)
    if bar:
        draw.rounded_rectangle(bar, 30, fill=RIM, outline=OUTLINE, width=3)
    draw.rounded_rectangle((1660, 230, 1800, 370), 25, fill=RIM, outline=OUTLINE, width=3)

    draw.rounded_rectangle((100, 640, 1800, 720), 30, fill=(100, 130, 55), outline=OUTLINE, width=3)
    draw.rectangle((100, 820, 1800, 900), fill=(130, 100, 70))
    if pebble:
        draw.rectangle(pebble, fill=RIM)

    return image


# a second seed of the same prompt, painted in a darker light
def darker(sheet, amount=0.7):
    values = np.asarray(sheet).astype(float)
    ground = (values != MAGENTA).any(axis=2)
    values[ground] *= amount

    return Image.fromarray(values.astype(np.uint8), 'RGB')


# the painter stands mushrooms on a fringe's band; the tuft is one, for the cutter to crop off
def fringe_sheet(hanging=True):
    image = Image.new('RGB', (1920, 1080), MAGENTA)
    draw = ImageDraw.Draw(image)

    for top in (200, 650):
        draw.rectangle((100, top, 1800, top + 40), fill=RIM, outline=OUTLINE, width=3)
        for left in range(100, 1800, 60):
            draw.rectangle((left, top + 40, left + (30 if hanging else 60), top + 160), fill=FILL)
        draw.rectangle((400, top - 40, 420, top), fill=FILL)

    return image


def saved(image, folder):
    path = Path(folder) / 'sheet.png'
    image.save(path)

    return path
