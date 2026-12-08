# the hole the ballroom's floor leaves (fall-hole.png, drawn alone by the engine with `holeAlone`):
# the designer's ragged rim (art/r2/fall-hole-rim.png: broken paving, joist ends, laths, torn
# masonry) over a dark pit of the vault's brick falling away into shadow, its top `RISE` rows over
# the floor line
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
RIM = Path(__file__).resolve().parents[1] / 'art/r2/fall-hole-rim.png'
GAME = ROOT / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
OLD_PIT = Path(sys.argv[1]) if len(sys.argv) > 1 else GAME / 'fall-hole.png'
RISE = 8
HEIGHT = 64
DEEP = (22, 39, 46)


def pit(width, bricks):
    out = Image.new('RGBA', (width, HEIGHT), (0, 0, 0, 0))
    pixels = out.load()
    brick = bricks.load()
    for y in range(RISE, HEIGHT):
        # never to black: the shaft's courses stay faintly in the deep teal
        light = max(0.16, 0.45 - (y - RISE) / 90)
        # ragged sides, never a straight line, the broken paving reaching in on the left near the lip
        lip = 6 if y < RISE + 22 else 0
        inset = 3 + lip + ((y // 2) * 7919) % 7
        for x in range(inset, width - 3 - ((y // 2) * 104729) % 7):
            red, green, blue, _ = brick[(x + 4) % bricks.width, (y + 12) % bricks.height]
            pixels[x, y] = (
                round(DEEP[0] + (red - DEEP[0]) * light),
                round(DEEP[1] + (green - DEEP[1]) * light),
                round(DEEP[2] + (blue - DEEP[2]) * light),
                255,
            )

    return out


# the game repeats it every 16 rows down under the zone's cut edge (`holeShaft`)
def shaft(hole):
    return hole.crop((0, HEIGHT - 16, hole.width, HEIGHT))


def main():
    rim = Image.open(RIM).convert('RGBA')
    bricks = Image.open(OLD_PIT).convert('RGBA').crop((0, 16, 104, 64))
    out = pit(rim.width, bricks)
    out.alpha_composite(rim)

    out.save(GAME / 'fall-hole.png')
    shaft(pit(rim.width, bricks)).save(GAME / 'fall-hole-shaft.png')
    print('fall-hole', out.size)


if __name__ == '__main__':
    main()
