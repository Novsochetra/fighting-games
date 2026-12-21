"""A still of the Kulen Trail at game size, to check scale and colour together.

    python3 mock_ingame.py <game folder>

writes concepts/stages/phnom-kulen/mock-ingame.png (384 x 216) and mock-ingame-x3.png: the dawn
plate, the trail's near layer, the ground, a timber deck, a jar, a barricade, the trail's front
layer and the Moss Shade standing on the road (row 184), as the game lays them.
"""
import sys
from pathlib import Path

from PIL import Image

GAME = Path(sys.argv[1]).resolve()
HERE = Path(__file__).resolve().parent.parent
ASSETS = GAME / 'assets'
ROAD = 184
GROUND_TOP = 4
FRONT_OFFSET = 12
DECK = {'x': 236, 'rise': 30, 'topY': 6}


def load(path):
    return Image.open(ASSETS / path).convert('RGBA')


def half(image):
    return image.resize((image.width // 2, image.height // 2), Image.Resampling.NEAREST)


def ground(view):
    tile = load('backdrops/phnom-kulen/ground.png')
    for x in range(0, view.width, tile.width):
        view.alpha_composite(tile, (x, ROAD - GROUND_TOP))


def timber(view):
    deck = load('sprites/platforms/oldtimber.png')
    top = ROAD - DECK['rise']
    leg_top = top + (deck.height - DECK['topY']) // 2
    for side in (0, 1):
        leg = deck.crop((side * 80, deck.height - 1, side * 80 + 80, deck.height))
        leg = leg.resize((40, ROAD - leg_top), Image.Resampling.NEAREST)
        view.alpha_composite(leg, (DECK['x'] + side * 40, leg_top))

    view.alpha_composite(half(deck), (DECK['x'], top - DECK['topY'] // 2))


def frame(path, index, width, anchor):
    sheet = load(path)

    return sheet.crop((index * width, 0, (index + 1) * width, sheet.height)), anchor


def stand(view, image, anchor, x):
    view.alpha_composite(image, (x - anchor[0], ROAD - anchor[1]))


def main():
    view = load('backdrops/phnom-kulen/back.png').crop((40, 0, 424, 216))
    view.alpha_composite(load('backdrops/phnom-kulen/trail-near.png').crop((60, 0, 444, 216)))
    ground(view)
    timber(view)

    jar, anchor = frame('sprites/lake/kulen-breakables.png', 0, 48, (24, 29))
    stand(view, jar, anchor, 120)
    basket, anchor = frame('sprites/lake/kulen-breakables.png', 4, 48, (24, 29))
    stand(view, basket, anchor, 148)
    barricade, anchor = frame('sprites/lake/kulen-fence.png', 0, 80, (20, 41))
    stand(view, half(barricade), anchor, 330)

    hero = half(load('sprites/hero/hero_idle.png').crop((0, 0, 128, 80)))
    stand(view, hero, (32, 38), 190)

    front = load('backdrops/phnom-kulen/trail-front.png').crop((0, 0, 384, 216))
    view.alpha_composite(front, (0, FRONT_OFFSET))

    view.convert('RGB').save(HERE / 'mock-ingame.png')
    view.resize((384 * 3, 216 * 3), Image.Resampling.NEAREST).convert('RGB').save(HERE / 'mock-ingame-x3.png')


if __name__ == '__main__':
    main()
