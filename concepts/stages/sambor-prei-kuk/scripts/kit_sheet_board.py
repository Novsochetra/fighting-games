"""Puts what `kit_sheet.mjs` drew on one board a zone: the test map at the game's own size, and four places of it at
three times that. `kit_sheet_board.py <folder of the drawn maps>` writes `../sheets/kits-<zone>.png`.
"""
import sys
from pathlib import Path

from PIL import Image

SHEETS = Path(__file__).resolve().parents[1] / 'sheets'
GAP, TIMES = 8, 3
# left and top of each place on the drawn map: steps and hollow, cave and pillar, broken span and pool, a joint
PLACES = [(300, 176), (640, 176), (1190, 176), (1620, 100)]


def board(drawn):
    width = (drawn.width - GAP * 3) // 4
    high = 252
    out = Image.new('RGB', (drawn.width, drawn.height + GAP + high * TIMES // 1), (20, 26, 30))
    out.paste(drawn, (0, 0))
    for i, (left, top) in enumerate(PLACES):
        part = drawn.crop((left, top, left + width // TIMES, top + high))
        out.paste(part.resize((part.width * TIMES, high * TIMES), Image.Resampling.NEAREST), (i * (width + GAP), drawn.height + GAP))

    return out


if __name__ == '__main__':
    SHEETS.mkdir(exist_ok=True)
    for path in sorted(Path(sys.argv[1]).glob('sp-*.png')):
        zone = path.stem.removeprefix('sp-')
        board(Image.open(path).convert('RGB')).save(SHEETS / f'kits-{zone}.png', optimize=True)
        print(SHEETS / f'kits-{zone}.png')
