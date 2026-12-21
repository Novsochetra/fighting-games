"""A picture as it was first committed, so a script that redraws part of it can run again."""
import subprocess
from io import BytesIO

from PIL import Image

from chatgpt_tiles import HERE

FOLDER = 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
FIRST = '14d2c0e8'


def first_picture(name):
    blob = subprocess.run(['git', 'show', f'{FIRST}:{FOLDER}/{name}.png'], capture_output=True, check=True, cwd=HERE).stdout

    return Image.open(BytesIO(blob)).convert('RGBA')
