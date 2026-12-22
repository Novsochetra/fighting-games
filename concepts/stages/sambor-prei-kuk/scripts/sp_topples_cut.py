"""Clean cuts of the toppling things, at the paintings' own pixels (1 px = 1 w).

Pixelize puts each painting back on the pixel grid Krea meant, one colour a pixel; the magenta goes by
hue, so nothing is ever blended.
"""
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'concepts/stages/banteay-srei-20/scripts'))

import bs_cut  # noqa: E402

GAME = ROOT / 'apps/web/games/steel-and-dust-2'
OUT = GAME / 'assets/backdrops/sambor-prei-kuk'
FX = GAME / 'assets/sprites/fx'
ROUND_1 = Path.home() / 'ComfyUI-Shared/output/sambor-prei-kuk'
ROUND_2 = Path.home() / 'ComfyUI-Shared/output/round-2/sambor-prei-kuk'
PIXELIZE = Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize/.venv/bin/pixelize'
CACHE = Path(tempfile.gettempdir()) / 'sp-topples-native'


def painted(name):
    second = ROUND_2 / f'{name}_00001_.png'

    return second if second.exists() else ROUND_1 / f'{name}_00001_.png'


def key_of(rgb):
    red, green, blue = (rgb[..., i].astype(int) for i in range(3))

    return (red - green > 60) & (blue - green > 45) & (blue > 0.4 * red)


@lru_cache(maxsize=None)
def native(name, width=None):
    """the painting on its own pixels, its magenta cleared"""
    CACHE.mkdir(exist_ok=True)
    out = CACHE / f'{name}_00001_-pixel.png'
    command = [str(PIXELIZE), str(painted(name)), '--colours', '96', '--out', str(CACHE)]
    subprocess.run(command + (['--width', str(width)] if width else []), check=True, capture_output=True)

    rgb = np.asarray(Image.open(out).convert('RGB')).copy()
    alpha = np.where(key_of(rgb), 0, 255).astype(np.uint8)
    values = np.dstack([rgb, alpha]).astype(np.float64)
    values = bs_cut.unpurpled(values)
    values[alpha == 0] = 0

    return bs_cut.picture(values)


def piece(name, box, width=None):
    """one thing of a sheet, by its box in the native picture, without the specks round it"""

    return bs_cut.trimmed(bs_cut.despeckled(native(name, width).crop(box), smallest=8))
