"""What the hero climbs in the yard: the bamboo bench, and the house's own porch, whose boards are the house's picture cut
at its floor, laid again as a deck so his feet stand on it.

    decks/sdBench64.png, decks/sdPorch172.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_climb.py
"""
from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, save
from sd_one_sheet import pixelized
from road_yard import TIMBER_TONE

SOURCE = MISSION / 'chatgpt/road/climb.png'
# the bench is painted a little from above: its flat front alone is kept, from the slats' ends down
BENCH = (50, 341, 566, 546)
BENCH_SIZE = (64, 25)
# the porch on the house's picture: from its left board end to its right one, from its walk to its beams
PORCH = (6, 104, 178, 112)

if __name__ == '__main__':
    bench = graded(cleared(Image.open(SOURCE)).crop(BENCH), **TIMBER_TONE)
    [done] = pixelized('road-bench', [(bench, BENCH_SIZE)], 12)
    save(done, 'decks/sdBench64.png')

    house = Image.open(BACKDROPS / 'dress/yard-house.png').convert('RGBA')
    save(house.crop(PORCH), 'decks/sdPorch172.png')
