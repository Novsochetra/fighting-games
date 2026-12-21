"""Runs the ropes of the Gallery Roof's hanging stones (hanging-stone.png) up out of the view.

The painting's ropes stopped in the air over the stone. One turn of them, whose first and last rows
meet, now repeats up from there, further than the lowest stone hangs from the top of the screen. It
reads the picture as first committed, so it can run again: `python3 hanging_ropes.py`.
"""
import subprocess
from io import BytesIO

from PIL import Image

from chatgpt_tiles import HERE, OUT

FILE = 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm/hanging-stone.png'
FIRST = '14d2c0e8'
TURN = (3, 31)
TURNS = 4


def first_picture():
    blob = subprocess.run(['git', 'show', f'{FIRST}:{FILE}'], capture_output=True, check=True, cwd=HERE).stdout

    return Image.open(BytesIO(blob)).convert('RGBA')


def main():
    stone = first_picture()
    first, last = TURN
    turn = stone.crop((0, first, stone.width, last))
    foot = stone.crop((0, first, stone.width, stone.height))

    out = Image.new('RGBA', (stone.width, turn.height * TURNS + foot.height))
    for index in range(TURNS):
        out.paste(turn, (0, index * turn.height))

    out.paste(foot, (0, turn.height * TURNS))
    out.save(OUT / 'hanging-stone.png')
    print('hanging-stone', out.size, 'its walk row is', turn.height * TURNS - first, 'lower')


if __name__ == '__main__':
    main()
