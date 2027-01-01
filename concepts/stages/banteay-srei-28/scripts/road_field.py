"""The flooded rice field behind the Sugar-Palm Road: `road-field.png`, 768 x 216, its two painted
strips end to end, their far bank at the foot of the far trees.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_field.py
"""
import numpy as np
from PIL import Image

from sd_art import CACHE, MISSION, painting, save

SOURCE = MISSION / 'chatgpt/far/road-field.png'
ACROSS = 384
SCREEN = 216
COLOURS = 16
# the row on the screen where the far bank's earth begins, and its row in each strip as painted
BANK = 172
# the strips' own rows in the painting, and the painted row of each one's bank; the lower comes first,
# as only so no dike breaks off where the two meet
STRIPS = [(590, 976, 628), (84, 464, 116)]


def slate():
    """The water's lilac shades turn to slate, as no shade of the mission is plum."""
    rgb = np.asarray(Image.open(SOURCE).convert('RGB')).astype(float)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    magenta = (red > 180) & (blue > 180) & (green < 110)
    cool = ((blue > green + 6) & (blue >= red) & ~magenta)[..., None]
    rosy = ((blue > green - 6) & (red > blue) & ~magenta)[..., None]
    out = CACHE / 'toned-road-field.png'
    toned = np.where(cool, rgb * [0.84, 1.05, 0.98], np.where(rosy, rgb * [1.04, 1.05, 0.93], rgb))
    Image.fromarray(toned.clip(0, 255).astype(np.uint8)).save(out)

    return out


if __name__ == '__main__':
    sheet = painting(slate(), ACROSS, COLOURS)
    scale = sheet.width / 1536
    layer = Image.new('RGBA', (sheet.width * 2, SCREEN))
    for i, rows in enumerate(STRIPS):
        top, foot, bank = (round(row * scale) for row in rows)
        layer.alpha_composite(sheet.crop((0, top, sheet.width, min(foot, bank + SCREEN - BANK))),
                              (i * sheet.width, BANK - bank + top))

    save(layer, 'road-field.png')
