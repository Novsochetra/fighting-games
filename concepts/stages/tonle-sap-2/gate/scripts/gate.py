"""The gatehouse the Tonle Sap's road starts at, from ChatGPT's painting onto the village's pixels: its light
brought to the village's evening, then Pixelize, then no pixel left alone. Nothing is drawn.

    SD_CACHE=~/.cache/tonle-sap-gate PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python gate.py
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parents[1]
STAGES = HERE.parents[1]
sys.path[:0] = [str(STAGES / 'ta-prohm/boss-2/scripts'), str(STAGES / 'banteay-srei-28/scripts')]
from brute_poses import without_backdrop, without_specks
from calm import calm, share_alone
from sd_art import graded, trimmed
from sd_one_sheet import pixelized

GAME = HERE.parents[3] / 'apps/web/games/steel-and-dust-2/assets/sprites/props/doors/stilt-gate-out.png'
# the village is painted one pixel to one of the world's, and a door is drawn two to one
WIDE, TWO_TO_ONE = 138, 2
COLOURS, GRAIN = 26, 0.12
EVENING = {'multiply': (0.94, 0.95, 0.92), 'saturation': 0.82}


if __name__ == '__main__':
    painted = trimmed(without_backdrop(Image.open(HERE / 'chatgpt/gate-1.png')))
    size = (WIDE, round(painted.height * WIDE / painted.width))

    gate = pixelized('tonle-sap-gate-1', [(graded(painted, **EVENING), size)], COLOURS, agent='Tonle Sap gate')[0]
    gate = without_specks(calm(gate, GRAIN))
    print(gate.size, f'lone {100 * share_alone(gate):.1f}%', 'colours', len(gate.getcolors()))

    gate.resize(tuple(side * TWO_TO_ONE for side in gate.size), Image.NEAREST).save(GAME, optimize=True)
