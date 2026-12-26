"""What every Phnom Da cutter shares: a painting by its name, cleared of its backdrop, put onto the
game's pixels by the user's Pixelize, and split into its pieces.

Run with `~/flux3-env/bin/python` (Pillow and numpy), or, where a script cuts painted animals too, with
`~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3` (scipy). Pixelize runs from its own folder's `.venv`.

    from pd_art import painting, pieces, save, sheet
    near = painting('fields-near', 456)       # 456 game pixels across, 32 colours, backdrop clear
    hut, palms, *rest = pieces(near)          # left to right, each cut to its own edges
    save(hut, 'dress/hut.png')                # into assets/backdrops/phnom-da/
"""
import os
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

RAW = Path.home() / 'ComfyUI-Shared/output'
PIXELIZE = Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize/.venv/bin/pixelize'
CACHE = Path(os.environ.get('PD_CACHE', Path.home() / '.cache/phnom-da-pixels'))
MISSION = Path(__file__).resolve().parents[1]
GAME = MISSION.parents[2] / 'apps/web/games/steel-and-dust-2/assets'
BACKDROPS = GAME / 'backdrops/phnom-da'
# what only another cutter reads: cut all the same, but kept beside these scripts, as the game would load it
PIECES = MISSION / 'scripts/pieces'
SPARE = re.compile(r'''(cut-front|sky-fields|sky-gold|summit-far|decks/pdStubRight|ride/hoist-head
    |dress/(boat-trestle|cat-prowling|cave-fern|cut-fig|sheaf|terrace-finial-1|hide-(blocks|loot|rick|sledge|stalagmites|tarp-wall)
        |(buffalo|calf|cave-flow|cut-niche|fish|float-bamboo|gecko)-\d|duck-[45]|fields-bank-long-\d
        |(cut-creeper-\d|terrace-frangipani-0|terrace-roots-3)(-\d)?)
    |fx/(bubbles|reed|rush|splash-[ls]|wade|wake)-\d|fx/reed-clump-[abc])\.png''', re.VERBOSE)

SCENERY_COLOURS = 32
SPRITE_COLOURS = 16


def raw_path(name):
    """`fields-near` is round 1's, `fields-near-r2` / `-r2b` round 2's; a path is taken as it is."""
    if str(name).endswith('.png'):
        return Path(name)

    folder = RAW / 'round-2/phnom-da' if '-r2' in name else RAW / 'phnom-da'

    return folder / f'pd-{name}_00001_.png'


def backdrop_colour(rgb):
    edges = [rgb[:6], rgb[-6:], rgb[:, :6], rgb[:, -6:]]
    border = np.concatenate([edge.reshape(-1, 3) for edge in edges]).astype(int)
    red, green, blue = border.T
    pink = border[(red > green + 60) & (blue > green + 30)]

    return np.median(pink if len(pink) > 400 else border, axis=0)


def cleared(picture):
    """Clear before Pixelize, or the backdrop eats colours and leaves a purple rim."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    away = np.abs(rgb - backdrop_colour(rgb)).sum(-1)
    clear = (away < 90) | ((red > green + 60) & (blue > green + 45))

    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    rim = ~clear & (red > green + 14) & (blue > green + 22)
    dark = np.minimum(np.minimum(red, green), blue)
    out[rim] = np.dstack([dark, dark, np.minimum(dark + 10, 255), np.full_like(dark, 255)])[rim]
    out[clear] = 0

    return Image.fromarray(out)


def painting(name, width=None, colours=SCENERY_COLOURS, keyed=True):
    """The painting `width` game pixels across (None: onto its own pixels), its backdrop clear unless
    `keyed` is False (skies, back walls, light on black). Kept in a cache, so a rerun is quick."""
    CACHE.mkdir(parents=True, exist_ok=True)
    stem = f'{raw_path(name).stem}-w{width or "own"}-c{colours}-{"key" if keyed else "whole"}'
    done = CACHE / f'{stem}-pixel.png'

    if not done.exists():
        source = CACHE / f'{stem}.png'
        picture = Image.open(raw_path(name))
        (cleared(picture) if keyed else picture.convert('RGB')).save(source)
        size = ['--width', str(width)] if width else []
        command = [str(PIXELIZE), str(source), '--out', str(CACHE), '--colours', str(colours), *size]
        subprocess.run(command, check=True, capture_output=True)

    return Image.open(done).convert('RGBA')


def grown(mask, by):
    out = mask.copy()
    for _ in range(by):
        spread = out.copy()
        spread[1:] |= out[:-1]
        spread[:-1] |= out[1:]
        spread[:, 1:] |= out[:, :-1]
        spread[:, :-1] |= out[:, 1:]
        out = spread

    return out


def labelled(mask):
    """Connected pieces, 8 ways, numbered from 1."""
    labels = np.zeros(mask.shape, int)
    count = 0
    for y, x in zip(*np.nonzero(mask)):
        if labels[y, x]:
            continue

        count += 1
        labels[y, x] = count
        stack = [(y, x)]
        while stack:
            row, column = stack.pop()
            top, left = max(row - 1, 0), max(column - 1, 0)
            near = (slice(top, row + 2), slice(left, column + 2))
            fresh = np.argwhere(mask[near] & (labels[near] == 0)) + (top, left)
            for spot in fresh:
                labels[tuple(spot)] = count
                stack.append(tuple(spot))

    return labels, count


def pieces(picture, gap=2, smallest=12, rows=False):
    """The picture's separate things, each cut to its edges with only its own pixels. Things nearer
    than `gap` pixels count as one. Left to right, or row by row with `rows`."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    labels, count = labelled(grown(solid, gap // 2))
    found = []

    for label in range(1, count + 1):
        mine = (labels == label) & solid
        if mine.sum() < smallest:
            continue

        ys, xs = np.nonzero(mine)
        box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        only = pixels.copy()
        only[~mine] = 0
        found.append((box, Image.fromarray(only).crop(tuple(int(edge) for edge in box))))

    middle = picture.height / 2
    found.sort(key=lambda item: (rows and (item[0][1] + item[0][3]) / 2 > middle, item[0][0]))

    return [piece for _, piece in found]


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


def home(path):
    return (PIECES if SPARE.fullmatch(str(path)) else BACKDROPS) / path


def save(picture, path):
    out = home(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    picture.save(out, optimize=True)

    return out


def sheet(pictures, out, scale=3, across=8, back=(70, 74, 84)):
    """A contact sheet to look at: every picture enlarged with whole pixels, on grey."""
    big = [picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
           for picture in pictures]
    wide = max(picture.width for picture in big) + 12
    tall = max(picture.height for picture in big) + 12
    rows = (len(big) + across - 1) // across
    canvas = Image.new('RGBA', (wide * min(across, len(big)), tall * rows), (*back, 255))
    for i, picture in enumerate(big):
        canvas.alpha_composite(picture, (i % across * wide + 6, i // across * tall + 6))

    canvas.convert('RGB').save(out)

    return out
