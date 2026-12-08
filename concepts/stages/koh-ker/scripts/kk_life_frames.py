"""Frames for Koh Ker's animated dressing (ripple rings at pier feet and lotus stems, a foam ring
under the spout, parakeets that burst from a crown when a Lurker leaps, dragonflies, grass bending
in the storm wind) and the pale gold rim the sun on the left lays on covers.
Writes `out/dress/<name>-<frame>.png` and rewrites the `cover-*.png` files with their rim.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT  # noqa: E402
from kk_ramps import RAMPS, in_ramps, rgb  # noqa: E402

pv_cut.keyed = kk_key.keyed
RIM = np.array(rgb(RAMPS['light'][1]), dtype=float)
PALE = (*rgb('#e8f4e8'), 255)


def ring(width, height, colour=PALE, gaps=3):
    # a ripple ring on still water: an ellipse's line, broken here and there
    out = Image.new('RGBA', (width, height))
    draw = ImageDraw.Draw(out)
    draw.ellipse((0, 0, width - 1, height - 1), outline=colour)
    for i in range(gaps):
        x = (i * 2 + 1) * width // (gaps * 2)
        draw.point((x, 0 if i % 2 else height - 1), fill=(0, 0, 0, 0))

    return out


def ripples():
    return {'mt-ripple-0': ring(8, 3), 'mt-ripple-1': ring(14, 4), 'mt-ripple-2': ring(20, 5, (*rgb('#e8f4e8'), 150)),
            'mt-foam-0': ring(12, 4, (255, 255, 255, 255), 2), 'mt-foam-1': ring(18, 5, (255, 255, 255, 200), 4)}


def flyers():
    birds = sheet_pieces('kk-life-birds', (0, 380, 620, 768), 3)[:3]
    insects = sheet_pieces('kk-life-insects', (0, 250, 800, 480), 3)[:2]
    out = {f'parakeet-{i}': in_ramps(trimmed(resized(piece, 10 / piece.height)), 0.3, 12) for i, (_, piece) in enumerate(birds)}
    out.update({f'dragonfly-{i}': trimmed(resized(piece, 7 / piece.height)) for i, (_, piece) in enumerate(insects)})

    return out


def bent(image, lean):
    # a tuft pushed over by the wind: each row shifted left, more the higher it is
    values = np.asarray(image)
    height, width = values.shape[:2]
    out = np.zeros((height, width + lean, 4), np.uint8)
    for y in range(height):
        shift = round(lean * (1 - y / max(1, height - 1)) ** 1.5)
        out[y, lean - shift:lean - shift + width] = values[y]

    return Image.fromarray(out, 'RGBA')


def wind_frames(name, leans=(0, 2, 4)):
    piece = Image.open(OUT / f'{name}.png').convert('RGBA')
    widest = max(leans)
    frames = {}
    for i, lean in enumerate(leans):
        frame = Image.new('RGBA', (piece.width + widest, piece.height))
        frame.alpha_composite(bent(piece, lean), (widest - lean, 0))
        frames[f'{name}-wind-{i}'] = frame

    return frames


def rimmed(image, share=0.6):
    # the sun is on the left: a pale gold rim on each thing's left-facing edge, thick parts only
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    thick = ndimage.binary_erosion(solid, iterations=2)
    edge = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1] & np.pad(thick, ((0, 0), (0, 2)))[:, 2:]
    paint = values[edge][:, :3].astype(float)
    values[edge, :3] = (paint + (RIM - paint) * share).astype(np.uint8)

    return Image.fromarray(values, 'RGBA')


def main():
    made = {**ripples(), **flyers()}
    for name in ('tp-grass', 'tp-tuft', 'tr-grass', 'tr-tuft'):
        made.update(wind_frames(name))
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')
    covers = sorted(OUT.glob('cover-*.png'))
    for path in covers:
        rimmed(Image.open(path)).save(path)
    for path in sorted(OUT.glob('*-buttress-*.png')):
        rimmed(Image.open(path), 0.45).save(path)
    print({name: piece.size for name, piece in made.items()}, len(covers), 'covers rimmed')


if __name__ == '__main__':
    main()
