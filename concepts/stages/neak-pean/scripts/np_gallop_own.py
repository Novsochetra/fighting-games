"""A painting of the ride onto its own pixels, by the user's Pixelize with its flexible grid: told how
large a pixel is about, it lays each cut on a real edge, where even cuts would blur a grid that drifts."""
import subprocess

import numpy as np
from PIL import Image

from np_art import CACHE, MISSION, PIXELIZE, cleared, labelled

REWORK = MISSION / 'chatgpt/rework'
CUT = '''
import sys
from PIL import Image
from pixelize.convert import limited
from pixelize.cuts import cut_along, flexible_grid, read_cells, strengths
from pixelize.grid import edge_profile
from pixelize.palettes import NO_PALETTE, Colours
source, out, size, colours, exact = sys.argv[1:]
size = float(size)
picture = Image.open(source).convert("RGBA")
if exact == "exact":
    columns, rows = (cut_along(strengths(edge_profile(picture, rows=rows)), size) for rows in (False, True))
else:
    columns, rows = flexible_grid(picture, (size, size))
limited(read_cells(picture, columns, rows), Colours(NO_PALETTE, int(colours))).save(out)
'''


def own_pixels(path, size, colours=96, exact=False):
    """`size` is about how many picture px one of its pixels is, or with `exact` how many it has to be
    on the whole, where a thing needs its length; kept until the painting changes."""
    CACHE.mkdir(parents=True, exist_ok=True)

    way = 'exact' if exact else 'found'
    stem = f'{path.stem}-{int(path.stat().st_mtime)}-{way}{size}-c{colours}'
    done = CACHE / f'{stem}.png'
    if not done.exists():
        source = CACHE / f'{stem}-clear.png'
        cleared(Image.open(path)).save(source)
        python = PIXELIZE.parent / 'python'
        command = [str(python), '-c', CUT, str(source), str(done), str(size), str(colours), way]
        subprocess.run(command, check=True, capture_output=True)

    return Image.open(done).convert('RGBA')


def without_pink(picture):
    """The clear colour of a painting shines into its greys and its thin threads: as much of it as a
    pixel shows is taken out again, and what is left is the painter's own silver."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(float)
    share = np.clip(np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1], 0, None)[..., None] / 255
    clear = np.array([255, 0, 255])
    pixels[..., :3] = np.clip((rgb - share * clear) / (1 - share), 0, 255).round()

    return Image.fromarray(pixels)


def figures_of(picture, smallest=200):
    """Each thing of a sheet left alone on the whole sheet, left to right, so they keep the rows and
    columns they were painted on; drops and crumbs round them are gone."""
    pixels = np.asarray(picture)
    labels, count = labelled(pixels[..., 3] > 0)
    masks = [labels == label for label in range(1, count + 1)]
    large = [mask for mask in masks if mask.sum() >= smallest]
    large.sort(key=lambda mask: np.nonzero(mask)[1].min())

    return [Image.fromarray(np.where(mask[..., None], pixels, 0).astype(np.uint8)) for mask in large]


def aired(picture, share, air=(178, 188, 166)):
    """`share` of the way into the lake's soft air, for what stands beyond the raft; every tone the
    painter has stays apart from the next."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(float)
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, rgb + (np.array(air) - rgb) * share, 0).round()

    return Image.fromarray(pixels)
