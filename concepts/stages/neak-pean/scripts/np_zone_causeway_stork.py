"""The stork on the nest of the Drowned Causeway's dead tree (`cw-stork-0..2`: it looks out, preens, sees to the
nest), out of ../chatgpt/rework/cw-stork.png; the tree with its nest is np_zone_causeway_layers.py's.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_stork.py"""
from PIL import Image

from np_art import CACHE, MISSION, painting, save
from np_layers_water_kit import aired
from np_settle import settled
from np_zone_causeway_air import AIR
from np_zone_causeway_painted import tinted

SHEET = MISSION / 'chatgpt/rework/cw-stork.png'
# so wide the bird is as large as the painter's old one on this nest
SHEET_WIDE, WIDTH = 1536, 110
# each bird's tail in the painting, and the row over their heads; all three are laid on the same part of a game px,
# as only then their bodies come out alike, and on one where a leg fills a px
TAILS, BEFORE, OVER_HEADS, TALL = (152, 622, 1080), 15, 320, 360
# its feet are down in the nest: the rows and columns of the game that are kept
BOX = (24, 24)
# as pale and as deep in the air as the tree it stands on
MORNING = dict(multiply=(0.96, 1.0, 0.92), saturation=0.72)


def poses():
    step = SHEET_WIDE / WIDTH
    source = Image.open(SHEET).convert('RGB')
    level = Image.new('RGB', source.size, (255, 0, 255))
    lefts = [round(step * (4 + 34 * which)) for which in range(len(TAILS))]
    for left, tail in zip(lefts, TAILS):
        level.paste(source.crop((tail - BEFORE, OVER_HEADS, tail + 330, OVER_HEADS + TALL)), (left, round(step * 4)))

    level.save(CACHE / 'cw-stork-level.png')

    painted = settled(aired(tinted(painting(str(CACHE / 'cw-stork-level.png'), width=WIDTH, colours=24), **MORNING),
                            AIR, 0.14, 24), 0.02)

    return [painted.crop((4 + 34 * which, 4, 4 + 34 * which + BOX[0], 4 + BOX[1])) for which in range(len(TAILS))]


if __name__ == '__main__':
    for pose, picture in enumerate(poses()):
        print(save(picture, f'dress/cw-stork-{pose}.png').name, picture.size, picture.getbbox())
