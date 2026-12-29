"""The stone trough under the end of the water wheel's channel on the Riverbank: two of the bank's own worn stones
(chatgpt/ground/shore-block-4), brimming over. Its water keeps the four moments it had; the user's Pixelize makes the
stones' pixels.

    ~/flux3-env/bin/python -B pb_river_trough.py     # writes dress/rb-trough-0 to -3.png
"""
from PIL import Image

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import GROUND

DRESS = MISSION.parents[2] / 'apps/web/games/steel-and-dust-2/assets/backdrops/phnom-banan/dress'
COLOURS, WIDE, TALL, WATER = 12, 34, 13, 2
# two stones of the block's top course, with the small ones they are bedded on
STONES = (66, 112, 326, 196)


def build():
    painted = cleared(Image.open(GROUND / 'shore-block-4.png')).crop(STONES)
    stones = pixelized('river-trough', [(painted, (WIDE, TALL - 1))], COLOURS)[0]
    for number in range(4):
        path = DRESS / f'rb-trough-{number}.png'
        water = Image.open(path).convert('RGBA').crop((0, 0, WIDE, WATER))
        out = Image.new('RGBA', (WIDE, TALL))
        out.paste(stones, (0, 1))
        # the water lies in the stones, a little in from both ends
        out.alpha_composite(water.crop((4, 0, WIDE - 4, WATER)), (4, 0))
        save(out, f'dress/{path.name}')


if __name__ == '__main__':
    build()
