"""The raiders' bamboo barricade, whole, leaning and broken (`np-barricade-break-r2b`), into
`assets/sprites/lake/np-fence.png`: old dry bamboo, the painting's yellow taken down.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_fence.py
"""
from PIL import Image

from np_art import GAME, graded, painting, pieces
from np_zone_island_kit import lay, unplummed

FRAME = (52, 62)
# the painting's columns at the size that makes the whole one 61 high
ACROSS = 146
DRY = (0.86, 0.8, 0.86)


def barricade():
    painted = painting('barricade-break-r2b', width=ACROSS, colours=24)

    return [graded(unplummed(one), DRY, 0.68) for one in pieces(painted, gap=1, smallest=60)[:3]]


def build():
    wide, tall = FRAME
    sheet = Image.new('RGBA', (wide * 3, tall))
    for i, one in enumerate(barricade()):
        print(one.size)
        lay(sheet, one, i * wide + (wide - one.width) // 2, tall)

    sheet.save(GAME / 'sprites/lake/np-fence.png', optimize=True)


if __name__ == '__main__':
    build()
