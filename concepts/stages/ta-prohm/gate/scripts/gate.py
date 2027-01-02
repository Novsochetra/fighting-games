"""The gate Ta Prohm's road starts at, from ChatGPT's painting onto the game's pixels: its light brought to
the yard's, then Pixelize, then no pixel left alone. Nothing is drawn.

    SD_CACHE=~/.cache/ta-prohm-gate PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python gate.py
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE.parent / 'boss-2/scripts'), str(HERE.parents[1] / 'banteay-srei-28/scripts')]
from brute_poses import without_backdrop, without_specks
from calm import calm, share_alone
from sd_art import graded, trimmed
from sd_one_sheet import pixelized

GAME = HERE.parents[3] / 'apps/web/games/steel-and-dust-2/assets/sprites/props/doors/ta-prohm-gate-out.png'
PAINTED, COLOURS, GRAIN = 4, 30, 0.12
YARD = {'multiply': (0.9, 0.96, 0.98), 'saturation': 0.78}


def on_whole_steps(gate):
    """An empty row on top and column at the right where a side is odd: the world is two of the picture's pixels to one."""
    width, height = (side + side % 2 for side in gate.size)
    even = Image.new('RGBA', (width, height))
    even.paste(gate, (0, height - gate.height))

    return even


if __name__ == '__main__':
    painted = trimmed(without_backdrop(Image.open(HERE / 'chatgpt/gate-3.png')))
    size = tuple(round(side / PAINTED) for side in painted.size)

    gate = pixelized('ta-prohm-gate-3', [(graded(painted, **YARD), size)], COLOURS, agent='Ta Prohm gate')[0]
    gate = on_whole_steps(without_specks(calm(gate, GRAIN)))
    gate.save(GAME, optimize=True)

    print(gate.size, f'lone {100 * share_alone(gate):.1f}%', 'colours', len(gate.getcolors()))
