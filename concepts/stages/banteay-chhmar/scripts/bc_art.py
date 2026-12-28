"""What every Banteay Chhmar cutter shares: a painting by its name, cleared of its backdrop, put onto
the game's pixels by the user's Pixelize, and split into its pieces.

Run with `~/flux3-env/bin/python` (Pillow and numpy). Pixelize runs from its own folder's `.venv`.

    from bc_art import painting, pieces, put, save, sheet
    near = painting('bed-near')               # on its own painted pixels, 32 colours, backdrop clear
    tree, shelter, *rest = pieces(near)       # left to right, each cut to its own edges
    save(tree, 'dress/tree.png')              # into assets/backdrops/banteay-chhmar/
"""
import os
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

from bc_key import cleared, cleared_round_violet
from bc_pieces import boxed, grown, labelled, pieces  # noqa: F401 (the cutters import them from here)
from bc_widths import WIDTHS

RAW = Path.home() / 'ComfyUI-Shared/output'
PIXELIZE = Path('/Users/sochetranov/Documents/workspace/personal/pixel-ai-engine/pixelize/.venv/bin/pixelize')
CACHE = Path(os.environ.get('BC_CACHE', Path.home() / '.cache/banteay-chhmar-pixels'))
MISSION = Path(__file__).resolve().parents[1]
GAME = MISSION.parents[2] / 'apps/web/games/steel-and-dust-2/assets'
BACKDROPS = GAME / 'backdrops/banteay-chhmar'
# first cuts that later pictures are cut from; the game shows only the later ones
LAYERS = MISSION / 'layers'

SCENERY_COLOURS = 32
SHEET_BACK = (70, 74, 84)


def raw_path(name):
    """`bed-near` is round 1's, `yard-near-r2` / `-r2b` round 2's; a path is taken as it is."""
    if str(name).endswith('.png'):
        return Path(name)

    folder = RAW / 'round-2/banteay-chhmar' if '-r2' in name else RAW / 'banteay-chhmar'

    return folder / f'bc-{name}_00001_.png'


# how a painting loses its backdrop, by `keyed`
KEYS = {True: cleared, 'violet': cleared_round_violet, False: lambda picture: picture.convert('RGB')}


def pixelized(name, done, keyed, options):
    # made aside and moved into place, so a cutter running beside this one never reads half a file
    with tempfile.TemporaryDirectory(dir=CACHE) as folder:
        source = Path(folder) / f'{done.stem.removesuffix("-pixel")}.png'
        picture = Image.open(raw_path(name))
        KEYS[keyed](picture).save(source)
        command = [str(PIXELIZE), str(source), '--out', folder, *options]
        subprocess.run(command, check=True, capture_output=True)
        os.replace(Path(folder) / done.name, done)


def painting(name, width=None, colours=SCENERY_COLOURS, keyed=True):
    """The painting `width` game pixels across (None: onto its own pixels, or as WIDTHS says), its
    backdrop clear unless `keyed` is False (skies, back walls, light on black); 'violet' for a thing that
    is violet itself. Kept in a cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    width = width or WIDTHS.get(name)
    way = {True: 'key', False: 'whole'}.get(keyed, keyed)
    stem = f'{raw_path(name).stem}-w{width or "own"}-c{colours}-{way}'
    done = CACHE / f'{stem}-pixel.png'

    if not done.exists():
        size = ['--width', str(width)] if width else []
        pixelized(name, done, keyed, ['--colours', str(colours), *size])

    return Image.open(done).convert('RGBA')


def trimmed(picture):
    return picture.crop(picture.getchannel('A').getbbox())


def graded(picture, multiply=(1, 1, 1), saturation=1.0, lift=0):
    """Light and colour for a piece, so it sits in its zone; alpha stays as it is."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    rgb = pixels[..., :3]
    grey = rgb @ np.array([0.3, 0.59, 0.11])
    rgb = (grey[..., None] + (rgb - grey[..., None]) * saturation) * np.array(multiply) + lift
    out = np.dstack([np.clip(rgb, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def put(canvas, piece, x, foot):
    """Lays a piece with its left edge at x and its lowest row just above `foot`."""
    canvas.alpha_composite(piece, (x, foot - piece.height))

    return canvas


def save(picture, path):
    out = BACKDROPS / path if not Path(path).is_absolute() else Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    picture.save(out, optimize=True)

    return out


def sheet(pictures, out, scale=3, across=8):
    """A contact sheet to look at: every picture enlarged with whole pixels, on grey."""
    big = [picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
           for picture in pictures]
    wide = max(picture.width for picture in big) + 12
    tall = max(picture.height for picture in big) + 12
    rows = (len(big) + across - 1) // across
    canvas = Image.new('RGBA', (wide * min(across, len(big)), tall * rows), (*SHEET_BACK, 255))
    for i, picture in enumerate(big):
        canvas.alpha_composite(picture, (i % across * wide + 6, i // across * tall + 6))

    canvas.convert('RGB').save(out)

    return out
