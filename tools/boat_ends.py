"""Give the boats back the ends their paintings cut off.

    python3 tools/boat_ends.py

reads each boat as it was first cut to game size, from concepts/stages/tonle-sap/game-size/, and
writes it to apps/web/games/steel-and-dust-2/assets/sprites/boats/. The paintings ran the longboat's
naga snout and stern curl, and the engine boat's bow cap, off their edges, so each ended on a
straight cut: each cut row runs on a few pixels in its own colour, shorter toward the top and bottom
of the cut so the end rounds off, and closes on the boat's dark outline. The frame grows to hold
them; growing it on the left moves `deckLeft` in src/data/boats.js by as much.
`tools/tonle_sap_sprites.py` builds the sunk engine boat from the mended one: run it after this.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CUTS = ROOT / 'concepts/stages/tonle-sap/game-size'
BOATS = ROOT / 'apps/web/games/steel-and-dust-2/assets/sprites/boats'
OUTLINE = (40, 21, 27, 255)
# each boat's padding left and right, and its cut rows with how far each runs on before its outline:
# the longboat's snout rows 7-13 (row 17 is its jaw, cut too) and its stern curl's rows 26-28, the
# engine boat's bow cap's rows 31-34
ENDS = {
    'longboat': {'pad': (3, 4), 'right': {7: 1, 8: 2, 9: 3, 10: 3, 11: 3, 12: 2, 13: 2, 17: 1},
                 'left': {26: 1, 27: 2, 28: 1}},
    'speedboat': {'pad': (0, 3), 'right': {31: 1, 32: 2, 33: 2, 34: 1}, 'left': {}},
}


def run_on(out, rows, *, edge, step):
    for y, length in rows.items():
        colour = out.getpixel((edge, y))
        for i in range(1, length + 1):
            out.putpixel((edge + step * i, y), colour)

        out.putpixel((edge + step * (length + 1), y), OUTLINE)


def mended(boat, ends):
    pad_left, pad_right = ends['pad']
    out = Image.new('RGBA', (boat.width + pad_left + pad_right, boat.height))
    out.alpha_composite(boat, (pad_left, 0))

    run_on(out, ends['right'], edge=pad_left + boat.width - 1, step=1)
    run_on(out, ends['left'], edge=pad_left, step=-1)

    return out


def build():
    for name, ends in ENDS.items():
        out = mended(Image.open(CUTS / f'{name}-cut.png').convert('RGBA'), ends)
        out.save(BOATS / f'{name}.png')
        print(f'{name}.png', out.size)


if __name__ == '__main__':
    build()
