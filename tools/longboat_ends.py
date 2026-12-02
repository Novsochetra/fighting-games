"""Give the hero's longboat back the ends its painting cut off.

    python3 tools/longboat_ends.py

reads concepts/stages/tonle-sap/game-size/longboat-cut.png, the longboat as it was first cut to
game size, and writes apps/web/games/steel-and-dust/assets/sprites/boats/longboat.png. The painting
ran the naga's snout on the prow and the curl of the stern off its edges, so both ended on a straight
cut: each cut row runs on a few pixels in its own colour, shorter toward the top and bottom of the
cut so the end rounds off, and closes on the boat's dark outline. The frame grows to hold them, by
PAD_LEFT on the left, so `deckLeft` in src/data/boats.js grows by as much.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'concepts/stages/tonle-sap/game-size/longboat-cut.png'
OUT = ROOT / 'apps/web/games/steel-and-dust/assets/sprites/boats/longboat.png'
OUTLINE = (40, 21, 27, 255)
PAD_LEFT, PAD_RIGHT = 3, 4
# the cut rows of each end, and how far each runs on before its outline: the snout's rows 7-13
# (the rows under them are its jaw, cut too, running on less), the stern curl's rows 26-28
SNOUT = {7: 1, 8: 2, 9: 3, 10: 3, 11: 3, 12: 2, 13: 2, 17: 1}
STERN = {26: 1, 27: 2, 28: 1}


def run_on(out, rows, *, edge, step):
    for y, length in rows.items():
        colour = out.getpixel((edge, y))
        for i in range(1, length + 1):
            out.putpixel((edge + step * i, y), colour)

        out.putpixel((edge + step * (length + 1), y), OUTLINE)


def build():
    boat = Image.open(SOURCE).convert('RGBA')
    out = Image.new('RGBA', (boat.width + PAD_LEFT + PAD_RIGHT, boat.height))
    out.alpha_composite(boat, (PAD_LEFT, 0))

    run_on(out, SNOUT, edge=PAD_LEFT + boat.width - 1, step=1)
    run_on(out, STERN, edge=PAD_LEFT, step=-1)

    out.save(OUT)
    print(OUT.name, out.size)


if __name__ == '__main__':
    build()
