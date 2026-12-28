"""The decks cut from ChatGPT's paintings in chatgpt/: each is as wide as its name says and as high as the ground under it
asks, and its walk is one level row (`walk` in src/data/backdrops/banteay-chhmar-decks.js)."""
import sys
import tempfile
from pathlib import Path

from PIL import Image

from bc_art import MISSION, SCENERY_COLOURS, graded, painting, save, sheet, trimmed

# its painting, the box it stands in there, and its size in the game (None: as high as it comes); `again` is the band of
# rows over its foot that is laid once more, as often as it takes to reach
# the ground, every other time `turned` so that no joint stands over another
DECKS = {
    'bcStackWalk112': ('fallen-beam', (0, 0, 915, 480), (112, 56)),
    'bcStackWalk96': ('fallen-beam', (915, 0, 1695, 480), (96, 48)),
    'bcRopeSlab48': ('fallen-beam', (1695, 60, 2101, 480), (48, None)),
    'bcFallenBeam112': ('yard-walks', (0, 480, 915, 749), (112, 32)),
    'bcGongPlinth32': ('fallen-beam', (1020, 500, 1470, 720), (32, 16)),
    'bcRacingHull96': ('baray-decks', (0, 0, 1536, 418), (142, 67), (15, 9, 'turned')),
    'bcBarnFloor80': ('baray-decks', (300, 420, 1260, 1024), (98, 92), (13, 7)),
    'bcGalleryVault112': ('gallery-vault', (0, 0, 1536, 768), (120, 65), (24, 14)),
    'bcQuayLanding160': ('quay-landing', (0, 30, 1536, 768), (160, 78)),
    'bcSunBlocks64': ('sun-stones', (560, 155, 1160, 512), (72, None)),
    'bcShedRoof80': ('causeway-bridge', (100, 350, 1450, 1024), (100, 51)),
}

# these were painted in full day: the haze of the moat's morning lies over one, the eclipse over the others
SHADED = {
    'bcQuayLanding160': {'multiply': (0.94, 1.02, 1.02), 'saturation': 0.85},
    'bcSunBlocks64': {'multiply': (0.98, 1.08, 1.2), 'saturation': 0.72},
    'bcGalleryVault112': {'multiply': (0.72, 0.88, 0.84), 'saturation': 0.6},
    'bcShedRoof80': {'multiply': (0.86, 0.86, 0.94), 'saturation': 0.8},
}


# its lotus is pink, near the backdrop's own colour
VIOLET = ('quay-landing',)


def cut(source, box, wide):
    with tempfile.TemporaryDirectory() as folder:
        part = Path(folder) / f"{source}-{'-'.join(map(str, box))}.png"
        whole = Image.open(MISSION / 'chatgpt' / f'{source}.png').convert('RGB').crop(box)
        whole.save(part)
        # once to learn how much of the box it fills, once so that it is as wide as asked
        keyed = 'violet' if source in VIOLET else True
        first = trimmed(painting(part, whole.width // 4, SCENERY_COLOURS, keyed))
        size = round(whole.width // 4 * wide / first.width)

        return trimmed(painting(part, size, SCENERY_COLOURS, keyed))


def fitted(picture, size, again=(5, 4)):
    """a row over is cut at its foot; to a picture too short its band `again` is given until it is high enough"""
    wide, tall = size
    left = (picture.width - wide) // 2
    picture = picture.crop((left, 0, left + wide, picture.height))
    short = (tall or picture.height) - picture.height
    if short <= 0:
        return picture.crop((0, 0, wide, tall or picture.height))

    top, foot = (picture.height - rows for rows in again[:2])
    turned = picture.transpose(Image.FLIP_LEFT_RIGHT) if len(again) > 2 else picture
    high = Image.new('RGBA', (wide, tall))
    high.paste(picture.crop((0, 0, wide, foot)), (0, 0))
    high.paste(picture.crop((0, foot, wide, picture.height)), (0, tall - (picture.height - foot)))
    for i in range(short):
        row = foot - 1 - i % (foot - top)
        source = picture if i // (foot - top) % 2 else turned
        high.paste(source.crop((0, row, wide, row + 1)), (0, foot + short - 1 - i))

    return high


if __name__ == '__main__':
    asked = [name for name in DECKS if name in sys.argv] or list(DECKS)
    made = {name: fitted(cut(source, box, size[0]), size, *again)
            for name, (source, box, size, *again) in DECKS.items() if name in asked}
    made = {name: graded(picture, **SHADED.get(name, {})) for name, picture in made.items()}
    for name, picture in made.items():
        save(picture, f'decks/{name}.png')
        print(name, picture.size)
    if sys.argv[-1].endswith('.png'):
        sheet(list(made.values()), sys.argv[-1], 6, 3)
